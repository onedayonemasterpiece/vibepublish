"""Opt-in trusted native wiring; never called at MCP/HTTP command admission.

Only VIBEPUBLISH_* environment bundles explicitly named in the owner's database
are resolved. There are no EventsBot, file-path, URL or other-session fallbacks.
"""
from __future__ import annotations

import json
import logging
import os
import re
from contextlib import AsyncExitStack, asynccontextmanager
from .telegram import TelethonTypes
from .telegram_bot_api import TelegramBotAPIRichAdapter
from .telegram_direct import DirectTargetTelegramAdapter
from .vk import VKAdapter
from .vk_transport import VKHTTPTransport, VKToken
from social_operations.domain import DomainError


def _bundle(name, env):
    if not isinstance(name, str) or not re.fullmatch(r'VIBEPUBLISH_[A-Z0-9_]+', name):
        raise DomainError('native_secret_reference_invalid', next_action='contact_owner')
    value = env.get(name)
    if not isinstance(value, str) or not 1 <= len(value) <= 65536:
        raise DomainError('native_credentials_missing', next_action='reauthorize')
    try:
        result = json.loads(value)
        if not isinstance(result, dict):
            raise ValueError()
    except (ValueError, TypeError):
        raise DomainError('native_credentials_invalid', next_action='reauthorize') from None
    return result


def telegram_credentials(bundle):
    if (set(bundle) != {'api_id', 'api_hash', 'session'} or type(bundle['api_id']) is not int or bundle['api_id'] <= 0
            or not isinstance(bundle['api_hash'], str) or not re.fullmatch(r'[a-fA-F0-9]{32}', bundle['api_hash'])
            or not isinstance(bundle['session'], str) or not 1 <= len(bundle['session']) <= 8192):
        raise DomainError('native_credentials_invalid', next_action='reauthorize')
    return bundle


def telegram_bot_api_credentials(bundle):
    if (set(bundle) != {'token'} or not isinstance(bundle['token'], str)
            or not re.fullmatch(r'[0-9]{6,}:[A-Za-z0-9_-]{20,}', bundle['token'])):
        raise DomainError('native_credentials_invalid', next_action='reauthorize')
    return bundle


def vk_credentials(bundle):
    if set(bundle) != {'roles'} or not isinstance(bundle['roles'], dict) or set(bundle['roles']) - {'reader', 'editor', 'media'}:
        raise DomainError('native_credentials_invalid', next_action='reauthorize')
    result = {}
    for role, value in bundle['roles'].items():
        if (not isinstance(value, dict) or set(value) - {'token', 'kind', 'group_id'}
                or not {'token', 'kind'} <= set(value) or value['kind'] not in {'user', 'group'}
                or not isinstance(value['token'], str) or not 1 <= len(value['token']) <= 8192):
            raise DomainError('native_credentials_invalid', next_action='reauthorize')
        if value['kind'] == 'group' and (type(value.get('group_id')) is not int or value['group_id'] <= 0):
            raise DomainError('native_credentials_invalid', next_action='reauthorize')
        if value['kind'] == 'user' and value.get('group_id') is not None:
            raise DomainError('native_credentials_invalid', next_action='reauthorize')
        result[role] = VKToken(value['token'], value['kind'], value.get('group_id'))
    if 'editor' not in result:
        raise DomainError('vk_editor_token_missing', next_action='reauthorize')
    return result


@asynccontextmanager
async def native_adapters(store, *, env=None, telegram_factory=None, telegram_bot_api_factory=None, tl=None, vk_factory=VKHTTPTransport, max_factory=None, exclude_providers=()):
    """A worker-only lifetime; caller must explicitly enable native connections.

    max_factory is an async context manager callable accepting keyword-only
    connection_id and env. The optional MAX package owns explicit profile config
    validation and browser/profile lifetime; core owns the connection allowlist.
    """
    env = os.environ if env is None else env
    clients, adapters = [], {}
    with store.connection() as db:
        connections = [dict(row) for row in db.execute('SELECT * FROM connections WHERE active=1')]
        telegram_targets = {
            connection['id']: tuple(row['native_id'] for row in db.execute(
                'SELECT DISTINCT d.native_id FROM bindings b '
                'JOIN destinations d ON d.id=b.destination_id '
                'WHERE b.active=1 AND d.connection_id=? ORDER BY d.native_id',
                (connection['id'],),
            ))
            for connection in connections if connection['provider'] == 'telegram'
        }
    try:
        async with AsyncExitStack() as resources:
            for connection in connections:
                # Production owns MAX in a separate retryable provider lane.
                # Exclusion never alters the durable connection/binding registry.
                if connection['provider'] in exclude_providers:
                    continue
                account = connection['account_type']
                if account in {'unconfigured', 'fake'}:
                    continue
                if connection['provider'] == 'max':
                    if account != 'max_web':
                        raise DomainError('native_account_type_needs_review', next_action='contact_owner')
                    if connection['secret_ref'] != 'VIBEPUBLISH_MAX_PROFILE':
                        raise DomainError('native_secret_reference_invalid', next_action='contact_owner')
                    factory = max_factory
                    if factory is None:
                        try:
                            from adapters.max.live_session import configured_adapter
                        except ModuleNotFoundError as exc:
                            if exc.name in {'adapters.max', 'adapters.max.live_session'}:
                                raise DomainError('max_adapter_not_installed', next_action='contact_owner') from None
                            raise
                        factory = configured_adapter
                    adapters[connection['id']] = await resources.enter_async_context(
                        factory(connection_id=connection['id'], env=env))
                    continue
                bundle = _bundle(connection['secret_ref'], env)
                if connection['provider'] == 'telegram' and account == 'telegram_bot_api':
                    credentials = telegram_bot_api_credentials(bundle)
                    if telegram_bot_api_factory is None:
                        import httpx
                        client_factory = httpx.AsyncClient
                    else:
                        client_factory = telegram_bot_api_factory
                    client = client_factory(
                        timeout=20.0, trust_env=False,
                        follow_redirects=False,
                    )
                    client = await resources.enter_async_context(client)
                    adapters[connection['id']] = TelegramBotAPIRichAdapter(
                        client, connection_id=connection['id'],
                        token=credentials['token'], clock=store.clock,
                    )
                elif connection['provider'] == 'telegram' and account in {'mtproto_user', 'mtproto_bot'}:
                    credentials = telegram_credentials(bundle)
                    compiler = tl or TelethonTypes()  # Version check before any connection.
                    if telegram_factory is None:
                        from telethon import TelegramClient
                        from telethon.sessions import StringSession
                        client = TelegramClient(StringSession(credentials['session']), credentials['api_id'], credentials['api_hash'],
                            request_retries=0, connection_retries=0, flood_sleep_threshold=0,
                            auto_reconnect=False, receive_updates=False, raise_last_call_error=True)
                    else:
                        client = telegram_factory(credentials, request_retries=0, connection_retries=0,
                            flood_sleep_threshold=0, auto_reconnect=False, receive_updates=False, raise_last_call_error=True)
                    clients.append(client)
                    await client.connect()
                    if not await client.is_user_authorized():
                        # Do not call start(), send_code_request(), bot login or interactive auth.
                        raise DomainError('telegram_session_needs_auth', next_action='reauthorize')
                    adapters[connection['id']] = DirectTargetTelegramAdapter(
                        client, connection_id=connection['id'], account_type=account,
                        tl=compiler, clock=store.clock,
                        bound_targets=telegram_targets.get(connection['id'], ()))
                elif connection['provider'] == 'vk' and account in {'vk_user', 'vk_group'}:
                    tokens = vk_credentials(bundle)
                    if 'vk_' + tokens['editor'].kind != account:
                        raise DomainError('vk_account_type_mismatch')
                    adapters[connection['id']] = VKAdapter(vk_factory(tokens=tokens), connection_id=connection['id'], account_type=account, clock=store.clock)
                else:
                    raise DomainError('native_account_type_needs_review', next_action='contact_owner')
            yield adapters
    except DomainError:
        raise
    except Exception as exc:
        logging.getLogger(__name__).warning('native_adapter_setup_failed: %s: %s', type(exc).__name__, exc, exc_info=True)
        raise DomainError('native_connection_failed', next_action='reauthorize') from exc
    finally:
        for client in reversed(clients):
            try:
                await client.disconnect()
            except Exception:
                pass  # Never disclose a session/error payload during cleanup.
