"""Telegram Bot API Rich Messages adapter.

This is deliberately separate from MTProto. Bot API Rich Messages cannot enter
Telegram's native scheduled-message queue, and Bot API exposes no history read.
The adapter therefore supports immediate, response-verified Rich Message posts
only. It never emulates scheduling or guesses an item during reconciliation.
"""

from __future__ import annotations

import hashlib
import json
from typing import Any

from .native import verify_assets
from .port import Capability, Hooks, Observation, Prepared, ProviderRequest, ReadPage, ReadRequest, RemoteItem
from social_operations.domain import DomainError, OutcomeUnknown, canonical, digest, timestamp
from social_operations.telegram_rich import (
    MAX_PHOTO_BYTES,
    telegram_rich_payload,
    telegram_rich_plain_text,
    telegram_rich_response_matches,
    validate_telegram_rich_content,
)


class TelegramBotAPIRichAdapter:
    """A narrow Bot API sender; MTProto remains the native-queue/read adapter."""

    def __init__(self, client, *, connection_id: str, token: str, clock):
        self.client = client
        self.connection_id = connection_id
        self.token = token
        self.clock = clock

    def _connection(self, request):
        if request.connection_id != self.connection_id:
            raise DomainError("connection_mismatch")
        if request.account_type != "telegram_bot_api":
            raise DomainError("telegram_account_type_mismatch")

    async def _api(self, method: str, *, payload=None, files=None, mutation=False):
        url = f"https://api.telegram.org/bot{self.token}/{method}"
        try:
            if files:
                response = await self.client.post(url, data=payload or {}, files=files)
            else:
                response = await self.client.post(url, json=payload or {})
            status_code = getattr(response, "status_code", 200)
            if type(status_code) is int and status_code >= 500:
                if mutation:
                    raise OutcomeUnknown("telegram_bot_api_response_unknown")
                raise DomainError("telegram_bot_api_preflight_failed",
                                  "Telegram Bot API preflight did not return a usable response",
                                  "contact_owner")
            body = response.json()
        except OutcomeUnknown:
            raise
        except Exception:
            if mutation:
                raise OutcomeUnknown("telegram_bot_api_response_unknown") from None
            raise DomainError("telegram_bot_api_preflight_failed",
                              "Telegram Bot API preflight did not return a usable response",
                              "contact_owner") from None
        if not isinstance(body, dict) or body.get("ok") is not True:
            code = body.get("error_code") if isinstance(body, dict) else None
            if type(code) is int:
                suffix = str(code)
            else:
                suffix = "unknown"
            raise DomainError("telegram_bot_api_rejected",
                              f"Telegram Bot API rejected the request ({suffix})",
                              "contact_owner")
        result = body.get("result")
        if not isinstance(result, dict):
            if mutation:
                raise OutcomeUnknown("telegram_bot_api_result_missing")
            raise DomainError("telegram_bot_api_response_invalid")
        return result

    async def _preflight(self, request):
        me = await self._api("getMe")
        bot_id = me.get("id")
        if type(bot_id) is not int or me.get("is_bot") is not True:
            raise DomainError("telegram_bot_api_identity_invalid")
        try:
            expected_chat_id = int(request.native_target)
        except (TypeError, ValueError):
            raise DomainError("telegram_bot_api_channel_id_invalid") from None
        chat = await self._api("getChat", payload={"chat_id": request.native_target})
        if chat.get("type") != "channel" or chat.get("id") != expected_chat_id:
            raise DomainError("telegram_bot_api_channel_mismatch")
        member = await self._api("getChatMember", payload={
            "chat_id": request.native_target, "user_id": bot_id,
        })
        if member.get("status") == "creator":
            return bot_id
        if (member.get("status") != "administrator"
                or member.get("can_post_messages") is not True):
            raise DomainError("telegram_bot_api_post_right_missing",
                              "The Bot API account must be a channel administrator with post rights",
                              "contact_owner")
        return bot_id

    async def inspect(self, request: ProviderRequest) -> Capability:
        try:
            self._connection(request)
            if request.surface != "post":
                raise DomainError("telegram_bot_api_surface_unsupported")
            if request.action != "publish" or request.existing is not None:
                raise DomainError("telegram_bot_api_lifecycle_unsupported")
            if request.scheduled_at is not None:
                raise DomainError("telegram_bot_api_native_scheduling_unsupported",
                                  "Telegram Bot API Rich Messages have no native schedule parameter")
            if request.source is not None or request.topic_root_id:
                raise DomainError("telegram_bot_api_source_or_topic_unsupported")
            if request.story_link_json != "{}":
                raise DomainError("telegram_bot_api_story_link_unsupported")
            content = json.loads(request.content_json)
            blocks = validate_telegram_rich_content(content, request.assets)
            verify_assets(request, allow_video=False, allow_document=False)
            await self._preflight(request)
            return Capability("supported", "Bot API channel rights and Rich Message payload preflight verified",
                              evidence="bot_api_live_preflight")
        except DomainError as exc:
            return Capability("unsupported", exc.code, evidence="bot_api_preflight_refused")

    async def prepare(self, request: ProviderRequest, hooks: Hooks) -> Prepared:
        capability = await self.inspect(request)
        if capability.status != "supported":
            raise DomainError(capability.reason, next_action="contact_owner")
        content = json.loads(request.content_json)
        blocks = validate_telegram_rich_content(content, request.assets)
        state = {
            "content_digest": digest(content),
            "asset_sha256": [asset.sha256 for asset in request.assets],
            "block_count": len(blocks),
            "bot_api": True,
        }
        return Prepared(request, capability, canonical(state))

    @staticmethod
    def _file_bytes(asset):
        from adapters.vk_photo_wire import photo_wire_bytes

        data, mime = photo_wire_bytes(asset.data, asset.mime, 1920)
        if mime not in {"image/jpeg", "image/png"}:
            raise DomainError("telegram_bot_api_photo_mime_unsupported")
        if not 0 < len(data) <= MAX_PHOTO_BYTES:
            raise DomainError("telegram_bot_api_photo_too_large")
        extension = "jpg" if mime == "image/jpeg" else "png"
        return data, mime, extension

    async def execute(self, prepared: Prepared, hooks: Hooks) -> Observation:
        request = prepared.request
        self._connection(request)
        if request.scheduled_at is not None or request.existing is not None:
            raise DomainError("telegram_bot_api_native_scheduling_unsupported")
        content = json.loads(request.content_json)
        blocks = validate_telegram_rich_content(content, request.assets)
        state = json.loads(prepared.state_json)
        if (state.get("content_digest") != digest(content)
                or state.get("asset_sha256") != [asset.sha256 for asset in request.assets]
                or state.get("block_count") != len(blocks)):
            raise DomainError("telegram_bot_api_prepared_payload_changed")
        bot_id = await self._preflight(request)
        media_names = [f"vp_rich_photo_{i}" for i in range(len(request.assets))]
        rich_message = telegram_rich_payload(blocks, media_names)
        payload = {
            "chat_id": request.native_target,
            "rich_message": json.dumps(rich_message, ensure_ascii=False, separators=(",", ":")),
        }
        files = {}
        for index, asset in enumerate(request.assets):
            data, mime, extension = self._file_bytes(asset)
            files[media_names[index]] = (
                f"vibepublish-rich-{index + 1}.{extension}", data, mime,
            )

        # All deterministic local media work is complete before the durable
        # dispatch fence. Only the subsequent Bot API call can create an effect.
        await hooks.emit_progress("submitting", "started",
                                   "Sending Telegram Bot API Rich Message")
        await hooks.before_effect(request.attempt_id, request.plan_digest)
        from social_operations.provider_diagnostics import provider_call
        try:
            with provider_call("telegram", "sendRichMessage"):
                message = await self._api(
                    "sendRichMessage", payload=payload, files=files, mutation=True,
                )
        except OutcomeUnknown:
            raise
        except DomainError:
            raise
        except Exception:
            raise OutcomeUnknown("telegram_bot_api_response_unknown") from None

        message_id = message.get("message_id")
        date = message.get("date")
        chat = message.get("chat")
        if (type(message_id) is not int or message_id <= 0 or type(date) is not int
                or not isinstance(chat, dict) or chat.get("id") != int(request.native_target)):
            raise OutcomeUnknown("telegram_bot_api_message_identity_missing")
        media_ids = telegram_rich_response_matches(message.get("rich_message"), blocks)
        if media_ids is None:
            raise OutcomeUnknown("telegram_bot_api_rich_readback_mismatch")

        plain = telegram_rich_plain_text(blocks)
        fingerprint = digest({
            "message_id": message_id,
            "rich_message": message["rich_message"],
            "date": date,
            "chat_id": chat["id"],
        })
        remote = RemoteItem(
            native_id=str(message_id),
            namespace="published",
            text=plain,
            fingerprint=fingerprint,
            observed_at=timestamp(date),
            native_target=request.native_target,
            provider_media=media_ids,
            member_ids=(str(message_id),),
            media_check="provider_identity_only" if media_ids else "not_applicable",
        )
        await hooks.checkpoint("telegram_bot_api_message_returned", canonical({
            "message_id": message_id,
            "chat_id": chat["id"],
            "bot_id": bot_id,
            "rich_block_count": len(blocks),
            "provider_media_count": len(media_ids),
        }))
        await hooks.emit_progress("verifying", "completed",
                                  "Telegram returned the exact Rich Message block structure and media identities")
        return Observation("published", (remote,))

    async def read(self, request: ReadRequest, hooks: Hooks) -> ReadPage:
        self._connection(request)
        raise DomainError("telegram_bot_api_history_unavailable",
                          "Telegram Bot API does not expose channel message history; use the MTProto read binding",
                          "contact_owner")

    async def reconcile(self, request: ProviderRequest, checkpoint: str, hooks: Hooks) -> Observation:
        self._connection(request)
        raise OutcomeUnknown("telegram_bot_api_no_history_for_reconcile")
