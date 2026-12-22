"""Role-bound VK HTTPS transport. Fixed methods, no redirects/proxies or retries.

Network addresses are checked and pinned while retaining TLS hostname validation.
No token, upload URL, provider body, cookies or access keys enter core checkpoints.
"""
from __future__ import annotations

import asyncio
import hashlib
import ipaddress
import json
import socket
import time
import zlib
from dataclasses import dataclass, field
from urllib.parse import urlsplit

from social_operations.domain import DomainError
from social_operations.provider_diagnostics import provider_call, provider_error_metadata
from adapters.vk_upload_diagnostics import upload_endpoint, upload_payload, upload_response, rejected_url

API_VERSION = '5.199'  # Donor-tested contract, not an assertion of latest API.
# Values are (role, required fields, allowed fields). There is no MCP passthrough.
POLICIES = {
    'groups.getLongPollSettings': ('reader', {'group_id'}, {'group_id'}),
    'groups.getLongPollServer': ('reader', {'group_id'}, {'group_id'}),
    'groups.getById': ('editor', {'group_ids'}, {'group_ids', 'fields'}),
    'wall.getById': ('editor', {'posts'}, {'posts', 'extended'}),
    'wall.get': ('editor', {'owner_id', 'filter', 'count', 'offset'}, {'owner_id', 'filter', 'count', 'offset'}),
    'wall.search': ('editor', {'owner_id', 'query', 'count', 'offset'}, {'owner_id', 'query', 'count', 'offset'}),
    'photos.getWallUploadServer': ('media', {'group_id'}, {'group_id'}),
    'photos.saveWallPhoto': ('media', {'group_id', 'server', 'photo', 'hash'}, {'group_id', 'server', 'photo', 'hash'}),
    'wall.post': ('editor', {'owner_id', 'message', 'from_group', 'signed', 'guid'}, {'owner_id', 'message', 'from_group', 'signed', 'guid', 'attachments', 'publish_date', 'primary_attachments_mode'}),
    'wall.createComment': ('editor', {'owner_id', 'post_id', 'message', 'guid'}, {'owner_id', 'post_id', 'message', 'guid'}),
    'wall.getComment': ('editor', {'owner_id', 'comment_id'}, {'owner_id', 'comment_id', 'extended'}),
    'wall.edit': ('editor', {'owner_id', 'post_id'}, {'owner_id', 'post_id', 'message', 'attachments', 'publish_date'}),
    'wall.delete': ('editor', {'owner_id', 'post_id'}, {'owner_id', 'post_id'}),
    'wall.repost': ('editor', {'object', 'group_id'}, {'object', 'group_id'}),
    'video.save': ('media', {'group_id', 'name', 'wallpost'}, {'group_id', 'name', 'wallpost'}),
    'video.get': ('editor', {'videos'}, {'videos'}),
    'stories.getVideoUploadServer': ('media', {'group_id'}, {'group_id', 'add_to_news', 'link_url', 'link_text'}),
    'stories.getPhotoUploadServer': ('media', {'group_id'}, {'group_id', 'add_to_news', 'link_url', 'link_text'}),
    'stories.save': ('media', {'upload_results'}, {'upload_results', 'extended'}),
    'stories.getById': ('editor', {'stories'}, {'stories', 'extended'}),
    'stories.delete': ('editor', {'owner_id', 'story_id'}, {'owner_id', 'story_id'}),
}


READ_ROLES = {'groups.getById', 'wall.getById', 'wall.get', 'wall.search', 'stories.getById', 'video.get'}


def role_allowed(role: str, method: str) -> bool:
    return role == POLICIES[method][0] or (method in READ_ROLES and role in {'reader', 'editor'})


@dataclass(frozen=True, slots=True)
class VKToken:
    value: str = field(repr=False)
    kind: str = 'user'
    group_id: int | None = None


def validated_url(url: str, *, api=False) -> str:
    def reject(reason):
        rejected_url(url, reason, api=api)
        raise DomainError('vk_upload_url_invalid') from None

    if not isinstance(url, str):
        reject('invalid_type')
    if not 1 <= len(url) <= 4096:
        reject('invalid_length')
    if '\\' in url or any(c.isspace() or ord(c) < 32 for c in url):
        reject('invalid_characters')
    try:
        parts = urlsplit(url)
        host = (parts.hostname or '').lower()
    except ValueError:
        reject('malformed_url')
    if parts.scheme != 'https':
        reject('scheme_not_https')
    if parts.username is not None or parts.password is not None:
        reject('credentials_present')
    if parts.fragment:
        reject('fragment_present')
    try:
        port = parts.port
    except ValueError:
        reject('port_not_allowed')
    if port not in {None, 443}:
        reject('port_not_allowed')
    if api:
        if host != 'api.vk.com':
            reject('api_host_not_allowed')
        if parts.path not in {'/method/' + name for name in POLICIES}:
            reject('api_path_not_allowed')
        if parts.query:
            reject('api_query_present')
    elif not any(host == root or host.endswith('.' + root) for root in ('vk.com', 'userapi.com', 'vkuser.net', 'vk.me', 'mycdn.me')):  # mycdn.me: VK video upload
        reject('host_not_allowed')
    return host


async def public_addresses(host: str) -> tuple[str, ...]:
    records = await asyncio.get_running_loop().getaddrinfo(host, 443, type=socket.SOCK_STREAM)
    addresses = []
    for record in records:
        address = ipaddress.ip_address(record[4][0])
        if not address.is_global or address.is_multicast:
            raise DomainError('vk_nonpublic_address')
        if str(address) not in addresses:
            addresses.append(str(address))
    if not addresses or len(addresses) > 16:
        raise DomainError('vk_dns_invalid')
    return tuple(addresses)


class PinnedResolver:
    def __init__(self, host: str, addresses: tuple[str, ...]):
        self.host, self.addresses = host, addresses

    async def resolve(self, host, port=0, family=socket.AF_UNSPEC):
        if host != self.host or port != 443:
            raise OSError('unexpected resolver target')
        return [{'hostname': host, 'host': a, 'port': port,
                 'family': socket.AF_INET6 if ':' in a else socket.AF_INET,
                 'proto': 0, 'flags': socket.AI_NUMERICHOST} for a in self.addresses]

    async def close(self):
        pass


def decoded_json(wire: bytes, encoding: str) -> object:
    limit = 1024 * 1024
    if len(wire) > limit:
        raise DomainError('vk_response_too_large')
    if encoding in {'gzip', 'deflate'}:
        decoder = zlib.decompressobj(31 if encoding == 'gzip' else zlib.MAX_WBITS)
        try:
            wire = decoder.decompress(wire, limit + 1)
            if len(wire) > limit or decoder.unconsumed_tail or decoder.unused_data or not decoder.eof:
                raise ValueError()
        except (ValueError, zlib.error):
            raise DomainError('vk_response_invalid') from None
    elif encoding not in {'', 'identity'}:
        raise DomainError('vk_response_encoding_unsupported')
    try:
        return json.loads(wire)
    except (ValueError, UnicodeError):
        raise DomainError('vk_response_invalid') from None


class VKHTTPTransport:
    def __init__(self, *, tokens: dict[str, VKToken]):
        if set(tokens) - {'reader', 'editor', 'media'}:
            raise ValueError('unknown VK token role')
        self._tokens = dict(tokens)
        self.account_type = 'vk_' + tokens['editor'].kind if 'editor' in tokens else None
        self.reader_kind = tokens['reader'].kind if 'reader' in tokens else None

    def permits(self, role: str, method: str, *, group_id: int, scheduled=False) -> bool:
        token = self._tokens.get(role)
        if token is None or not role_allowed(role, method):
            return False
        if token.kind == 'service':
            return role == 'reader' and method in READ_ROLES
        if token.kind not in {'user', 'group'}:
            return False
        if token.kind == 'user':
            return True
        # No user-token fallback. Group token path stays narrowly text-now/read.
        return (token.group_id == group_id and not scheduled and
                method in {'wall.post', 'wall.getById', 'groups.getById',
                           'groups.getLongPollSettings', 'groups.getLongPollServer'})

    async def _post(self, url, data, *, api=False):
        with provider_call('vk', 'api_http' if api else 'media_upload') as diagnostic:
            return await self._post_observed(url, data, api=api, diagnostic=diagnostic)

    async def _post_observed(self, url, data, *, api=False, diagnostic):
        import aiohttp  # Optional production extra; no SDK/network needed by scripted tests.
        if not api:
            upload_endpoint(diagnostic, url)
        host = validated_url(url, api=api)
        dns_started = time.monotonic()
        addresses = await public_addresses(host)
        if not api:
            diagnostic['dns_ms'] = (time.monotonic() - dns_started) * 1000
        connector = aiohttp.TCPConnector(resolver=PinnedResolver(host, addresses), use_dns_cache=False, limit=1)
        async with aiohttp.ClientSession(connector=connector, trust_env=False,
                cookie_jar=aiohttp.DummyCookieJar(), auto_decompress=False,
                timeout=aiohttp.ClientTimeout(total=25), headers={'Accept-Encoding': 'identity'}) as session:
            headers_started = time.monotonic()
            async with session.post(url, data=data, allow_redirects=False) as response:
                diagnostic['http_status'] = response.status
                if not api:
                    # Combined connect/TLS/upload/response-header wait, not TTFB.
                    diagnostic['headers_wait_ms'] = (time.monotonic() - headers_started) * 1000
                    upload_response(diagnostic, response)
                try:
                    diagnostic['retry_after_s'] = float(response.headers.get('Retry-After', ''))
                except (ValueError, TypeError, AttributeError):
                    pass
                if response.status != 200:
                    phase = 'api' if api else 'media_upload'
                    # Only bounded status and a static phase are safe to persist.
                    error = DomainError('vk_http_failed',
                        message=f'VK {phase} HTTP status {int(response.status)}')
                    error.http_status = int(response.status)
                    error.http_phase = phase
                    raise error
                chunks, length = [], 0
                async for chunk in response.content.iter_chunked(65536):
                    length += len(chunk)
                    if length > 1024 * 1024:
                        raise DomainError('vk_response_too_large')
                    chunks.append(chunk)
                return decoded_json(b''.join(chunks), response.headers.get('Content-Encoding', '').lower())

    async def download_photo(self, url: str) -> bytes:
        """Read a VK photo rendition without auth, cookies, redirects or URL logging."""
        with provider_call('vk', 'photo_download') as diagnostic:
            return await self._download_photo_observed(url, diagnostic)

    async def _download_photo_observed(self, url, diagnostic):
        import aiohttp
        host = validated_url(url)
        if not any(host == root or host.endswith('.' + root)
                   for root in ('userapi.com', 'vk.com')):
            raise DomainError('vk_photo_host_invalid')
        diagnostic['phase'] = 'dns'
        started = time.monotonic()
        addresses = await public_addresses(host)
        diagnostic['dns_ms'] = (time.monotonic() - started) * 1000
        connector = aiohttp.TCPConnector(
            resolver=PinnedResolver(host, addresses),
            use_dns_cache=False, limit=1)
        async with aiohttp.ClientSession(
                connector=connector, trust_env=False, cookie_jar=aiohttp.DummyCookieJar(),
                auto_decompress=False, timeout=aiohttp.ClientTimeout(total=25),
                headers={'Accept-Encoding': 'identity'}) as session:
            diagnostic['phase'] = 'headers'
            started = time.monotonic()
            async with session.get(url, allow_redirects=False) as response:
                diagnostic['headers_wait_ms'] = (time.monotonic() - started) * 1000
                diagnostic['http_status'] = response.status
                diagnostic['phase'] = 'body'
                if response.status != 200:
                    raise DomainError('vk_photo_http_failed')
                if response.headers.get('Content-Encoding', '').lower() not in {'', 'identity'}:
                    raise DomainError('vk_photo_encoding_unsupported')
                chunks, size = [], 0
                async for chunk in response.content.iter_chunked(65536):
                    size += len(chunk)
                    if size > 20 * 1024 * 1024:
                        raise DomainError('vk_photo_too_large')
                    chunks.append(chunk)
                return b''.join(chunks)

    async def invoke(self, *, role: str, method: str, params: dict):
        with provider_call('vk', method if method in POLICIES else 'unsupported') as diagnostic:
            return await self._invoke_observed(role=role, method=method, params=params, diagnostic=diagnostic)

    async def _invoke_observed(self, *, role, method, params, diagnostic):
        policy = POLICIES.get(method)
        if not policy or not role_allowed(role, method) or not policy[1] <= set(params) or set(params) - policy[2]:
            raise DomainError('vk_call_not_allowed')
        token = self._tokens.get(role)
        if token is None:
            raise DomainError('vk_token_role_missing')
        # Recheck token constraints in the transport, not only adapter preflight.
        group_id = int(params.get('group_id') or abs(int(params.get('owner_id', 0))))
        if method == 'groups.getById':
            selector = str(params['group_ids'])
            group_id = int(selector) if selector.isdecimal() else (token.group_id or 0)
        if method == 'wall.getById':
            group_id = abs(int(str(params['posts']).split('_')[0]))
        if method == 'stories.getById':
            stories = params['stories']
            first = stories[0] if isinstance(stories, (list, tuple)) else str(stories).split(',')[0]
            group_id = abs(int(str(first).split('_')[0]))
        if method == 'stories.save':
            group_id = token.group_id or 0
        if not self.permits(role, method, group_id=group_id, scheduled='publish_date' in params):
            raise DomainError('vk_token_role_not_permitted')
        try:
            wire_params = {
                key: ','.join(str(item) for item in value) if isinstance(value, (list, tuple))
                else int(value) if isinstance(value, bool) else value
                for key, value in params.items()
            }
            response = await self._post('https://api.vk.com/method/' + method,
                {**wire_params, 'access_token': token.value, 'v': API_VERSION}, api=True)
        except DomainError:
            raise
        except Exception:
            raise DomainError('vk_transport_failed') from None
        if not isinstance(response, dict) or 'response' not in response or 'error' in response:
            code = response.get('error', {}).get('error_code') if isinstance(response, dict) and isinstance(response.get('error'), dict) else None
            diagnostic['provider_code'] = code
            if isinstance(response, dict) and isinstance(response.get('error'), dict):
                diagnostic.update(provider_error_metadata(response['error'].get('error_msg')))
            if code == 214:
                raise DomainError('provider_access_denied', next_action='contact_owner')
            raise DomainError('vk_captcha_needs_human' if code == 14 else 'vk_cooldown' if code in {6, 9, 29} else 'vk_api_failed', next_action='contact_owner')
        return response['response']

    async def poll_wall_events(self, native_target: str, cursor: str | None):
        import re
        if not re.fullmatch(r'-[1-9][0-9]*', native_target):
            raise DomainError('vk_event_target_invalid')
        group = -int(native_target)
        token = self._tokens.get('reader')
        if token is None or token.kind != 'group' or token.group_id != group:
            return {'status': 'unavailable_existing_group_token_required'}
        settings = await self.invoke(role='reader', method='groups.getLongPollSettings',
                                     params={'group_id': group})
        if (not isinstance(settings, dict) or settings.get('is_enabled') != 1
                or not isinstance(settings.get('events'), dict)
                or settings['events'].get('wall_post_new') != 1):
            return {'status': 'unavailable_existing_event_settings_required'}
        server = await self.invoke(role='reader', method='groups.getLongPollServer',
                                   params={'group_id': group})
        if (not isinstance(server, dict) or not isinstance(server.get('key'), str)
                or not 1 <= len(server['key']) <= 1024
                or not re.fullmatch(r'[0-9]{1,32}', str(server.get('ts', '')))):
            raise DomainError('vk_event_response_invalid')
        # Provider-supplied key/URL are transient and never logged or persisted.
        url = server.get('server')
        validated_url(url)
        if urlsplit(url).query:
            raise DomainError('vk_event_response_invalid')
        ts = cursor or str(server['ts'])
        if not re.fullmatch(r'[0-9]{1,32}', ts):
            raise DomainError('vk_event_cursor_invalid')
        response = await self._post(url, {'act': 'a_check', 'key': server['key'],
                                          'ts': ts, 'wait': 1})
        if not isinstance(response, dict):
            raise DomainError('vk_event_response_invalid')
        failed = response.get('failed')
        if failed in (1, 2, 3):
            reset = str(response.get('ts', server['ts'])) if failed == 1 else str(server['ts'])
            if not re.fullmatch(r'[0-9]{1,32}', reset):
                raise DomainError('vk_event_response_invalid')
            return {'status': 'cursor_reset', 'cursor': reset, 'updates': []}
        if (failed is not None or not isinstance(response.get('updates'), list)
                or len(response['updates']) > 1000
                or not re.fullmatch(r'[0-9]{1,32}', str(response.get('ts', '')))):
            raise DomainError('vk_event_response_invalid')
        return {'status': 'ready', 'cursor': str(response['ts']), 'updates': response['updates']}

    async def upload_photo(self, url: str, data: bytes, mime: str) -> dict:
        import aiohttp
        from adapters.vk_photo_wire import photo_wire_bytes
        asset_sha256 = hashlib.sha256(data).hexdigest()
        data, mime = photo_wire_bytes(data, mime)
        upload_payload(data, mime, 'photo', asset_sha256=asset_sha256)
        form = aiohttp.FormData()
        form.add_field('photo', data, filename='verified.' + {'image/png': 'png', 'image/jpeg': 'jpg', 'image/webp': 'webp'}[mime], content_type=mime)
        try:
            response = await self._post(url, form)
        except DomainError:
            raise
        except Exception:
            raise DomainError('vk_upload_failed') from None
        # Some upload servers return the receipt in a response envelope.
        if isinstance(response, dict) and isinstance(response.get('response'), dict):
            response = response['response']
        if (isinstance(response, dict) and 'error' not in response
                and type(response.get('server')) is int and response['server'] > 0
                and response.get('photo') == ''
                and isinstance(response.get('hash'), str) and 1 <= len(response['hash']) <= 512):
            raise DomainError('vk_upload_transient_empty_photo')
        if (not isinstance(response, dict) or type(response.get('server')) is not int or response['server'] <= 0
                or not isinstance(response.get('photo'), str) or not 1 <= len(response['photo']) <= 65536
                or not isinstance(response.get('hash'), str) or not 1 <= len(response['hash']) <= 512 or 'error' in response):
            detail = 'response=' + type(response).__name__
            if isinstance(response, dict):
                server = response.get('server')
                photo = response.get('photo')
                digest_value = response.get('hash')
                detail += (
                    ',error=' + ('present' if 'error' in response else 'absent')
                    + ',server_type=' + type(server).__name__
                    + ',server_positive=' + str(type(server) is int and server > 0).lower()
                    + ',photo_type=' + type(photo).__name__
                    + ',photo_len=' + str(len(photo) if isinstance(photo, str) else -1)
                    + ',hash_type=' + type(digest_value).__name__
                    + ',hash_len=' + str(len(digest_value) if isinstance(digest_value, str) else -1)
                )
            raise DomainError('vk_upload_response_invalid', 'vk upload response invalid (' + detail + ')')
        return {k: response[k] for k in ('server', 'photo', 'hash')}

    async def upload_story_photo(self, url: str, data: bytes, mime: str) -> str:
        """Upload one verified image to a VK story upload server and return its opaque result."""
        import aiohttp
        from adapters.vk_photo_wire import photo_wire_bytes
        # Stories display at 1080x1920: send a JPEG no larger than 1920 px (phone PNGs exceed 10 MB).
        data, mime = photo_wire_bytes(data, mime, max_edge=1920)
        if mime not in {'image/png', 'image/jpeg', 'image/webp'} or not data or len(data) > 10 * 1024 * 1024:
            raise DomainError('vk_story_media_invalid')
        upload_payload(data, mime, 'story_photo')
        form = aiohttp.FormData()
        form.add_field('file', data, filename='story.' + {'image/png': 'png', 'image/jpeg': 'jpg', 'image/webp': 'webp'}[mime], content_type=mime)
        try:
            response = await self._post(url, form)
        except DomainError:
            raise
        except Exception:
            raise DomainError('vk_story_upload_failed') from None
        if isinstance(response, dict) and isinstance(response.get('response'), dict):
            response = response['response']
        upload_result = response.get('upload_result') if isinstance(response, dict) else None
        if (not isinstance(upload_result, str) or not 1 <= len(upload_result) <= 65536
                or (isinstance(response, dict) and 'error' in response)):
            raise DomainError('vk_story_upload_response_invalid')
        return upload_result

    async def upload_video(self, url: str, data: bytes, mime: str) -> dict:
        import aiohttp
        if mime != 'video/mp4' or not data or len(data) > 20 * 1024 * 1024:
            raise DomainError('vk_video_media_invalid')
        upload_payload(data, mime, 'video')
        form = aiohttp.FormData()
        form.add_field('video_file', data, filename='verified.mp4', content_type=mime)
        response = await self._post(url, form)
        if isinstance(response, dict) and isinstance(response.get('response'), dict):
            response = response['response']
        if (not isinstance(response, dict) or 'error' in response
                or type(response.get('video_id')) is not int or response['video_id'] <= 0):
            raise DomainError('vk_video_upload_response_invalid')
        return response

    async def upload_story_video(self, url: str, data: bytes, mime: str) -> str:
        import aiohttp
        if mime != 'video/mp4' or not data or len(data) > 20 * 1024 * 1024:
            raise DomainError('vk_story_media_invalid')
        upload_payload(data, mime, 'story_video')
        form = aiohttp.FormData()
        form.add_field('video_file', data, filename='story.mp4', content_type=mime)
        response = await self._post(url, form)
        if isinstance(response, dict) and isinstance(response.get('response'), dict):
            response = response['response']
        result = response.get('upload_result') if isinstance(response, dict) else None
        if (not isinstance(result, str) or not 1 <= len(result) <= 65536
                or 'error' in response):
            raise DomainError('vk_story_upload_response_invalid')
        return result
