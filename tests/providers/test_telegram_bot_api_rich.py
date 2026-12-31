from __future__ import annotations

import hashlib
import json
from dataclasses import replace

import pytest

from adapters.port import Asset, Hooks, ProviderRequest
from adapters.telegram_bot_api import TelegramBotAPIRichAdapter
from social_operations.domain import DomainError, OutcomeUnknown, canonical
from social_operations.telegram_rich import validate_telegram_rich_content
from adapters.wiring import telegram_bot_api_credentials


TARGET = "-1002079710441"
TOKEN = "123456:AAAAAAAAAAAAAAAAAAAA"


class Response:
    status_code = 200

    def __init__(self, value):
        self.value = value

    def json(self):
        return self.value


class FakeBotAPI:
    def __init__(self):
        self.calls = []
        self.fail_send = False
        self.bad_readback = False

    async def post(self, url, *, json=None, data=None, files=None):
        method = url.rsplit("/", 1)[-1]
        self.calls.append({"method": method, "json": json, "data": data, "files": files})
        if method == "getMe":
            return Response({"ok": True, "result": {"id": 123456, "is_bot": True}})
        if method == "getChat":
            return Response({"ok": True, "result": {"id": int(TARGET), "type": "channel"}})
        if method == "getChatMember":
            return Response({"ok": True, "result": {
                "status": "administrator", "can_post_messages": True,
            }})
        if method == "sendRichMessage":
            if self.fail_send:
                raise TimeoutError("fixture timeout")
            submitted = __import__("json").loads(data["rich_message"])
            output_blocks = []
            for block in submitted["blocks"]:
                if block["type"] in {"paragraph", "heading"}:
                    output_blocks.append({"type": block["type"], "text": block["text"]})
                elif block["type"] == "divider":
                    output_blocks.append({"type": "divider"})
                elif block["type"] == "photo":
                    output_blocks.append({"type": "photo", "photo": {
                        "photo": [{
                            "file_id": "file-id",
                            "file_unique_id": f"unique-{block['photo']['media']}",
                        }],
                    }})
            if self.bad_readback:
                output_blocks.reverse()
            return Response({"ok": True, "result": {
                "message_id": 321,
                "date": 1798790400,
                "chat": {"id": int(TARGET), "type": "channel"},
                "rich_message": {"blocks": output_blocks},
            }})
        raise AssertionError(f"Unexpected Bot API method: {method}")


class Journal:
    def __init__(self):
        self.markers = []
        self.checkpoints = []
        self.events = []
        self.hooks = Hooks(self.emit, self.checkpoint, self.before)

    async def emit(self, *args):
        self.events.append(args)

    async def checkpoint(self, transition, state):
        self.checkpoints.append((transition, json.loads(state)))

    async def before(self, attempt_id, plan_digest):
        self.markers.append((attempt_id, plan_digest))


def make_asset(index=1):
    from io import BytesIO
    from PIL import Image

    output = BytesIO()
    Image.new("RGB", (16, 10), (40 * index, 80, 120)).save(output, format="JPEG", quality=90)
    data = output.getvalue()
    return Asset(
        ref=f"asset_{index}",
        sha256=hashlib.sha256(data).hexdigest(),
        mime="image/jpeg",
        size=len(data),
        role="image",
        data=data,
    )


def make_request(*, scheduled_at=None, content=None, assets=None, existing=None):
    if content is None:
        content = {
            "format": "telegram_rich",
            "blocks": [
                {"type": "paragraph", "text": "1 января — история янтарного промысла."},
                {"type": "photo", "media_index": 0},
                {"type": "heading", "text": "Приморское месторождение", "size": 2},
            ],
        }
    if assets is None:
        assets = (make_asset(),)
    return ProviderRequest(
        operation_id="op_rich",
        attempt_id="attempt_rich",
        plan_digest="a" * 64,
        connection_id="connection",
        account_type="telegram_bot_api",
        secret_ref="VIBEPUBLISH_TG_BOT_API",
        destination_id="destination",
        native_target=TARGET,
        action="publish",
        surface="post",
        content_json=canonical(content),
        assets=tuple(assets),
        scheduled_at=scheduled_at,
        deadline=1800000000,
        existing=existing,
    )


def make_adapter(client):
    return TelegramBotAPIRichAdapter(
        client, connection_id="connection", token=TOKEN, clock=lambda: 1798700000,
    )


@pytest.mark.asyncio
async def test_bot_api_rich_message_posts_interleaved_media_and_checks_native_response():
    client = FakeBotAPI()
    adapter = make_adapter(client)
    journal = Journal()
    request = make_request()

    prepared = await adapter.prepare(request, journal.hooks)
    assert prepared.capability.status == "supported"
    assert not any(call["method"] == "sendRichMessage" for call in client.calls)

    result = await adapter.execute(prepared, journal.hooks)
    assert result.observed == "published"
    assert result.items[0].native_id == "321"
    assert result.items[0].namespace == "published"
    assert result.items[0].text == "1 января — история янтарного промысла.\n\nПриморское месторождение"
    assert result.items[0].media_check == "provider_identity_only"
    assert result.items[0].provider_media == ("photo:unique-attach://vp_rich_photo_0",)
    assert journal.markers == [("attempt_rich", "a" * 64)]
    send = next(call for call in client.calls if call["method"] == "sendRichMessage")
    blocks = json.loads(send["data"]["rich_message"])["blocks"]
    assert [block["type"] for block in blocks] == ["paragraph", "photo", "heading"]
    assert blocks[1]["photo"]["media"] == "attach://vp_rich_photo_0"
    assert set(send["files"]) == {"vp_rich_photo_0"}


@pytest.mark.asyncio
async def test_bot_api_rich_message_rejects_native_schedule_before_any_mutation():
    client = FakeBotAPI()
    adapter = make_adapter(client)
    journal = Journal()
    request = make_request(scheduled_at="2027-01-01T06:00:00Z")

    capability = await adapter.inspect(request)
    assert capability.status == "unsupported"
    assert capability.reason == "telegram_bot_api_native_scheduling_unsupported"
    assert not client.calls
    with pytest.raises(DomainError) as error:
        await adapter.prepare(request, journal.hooks)
    assert error.value.code == "telegram_bot_api_native_scheduling_unsupported"
    assert not journal.markers


@pytest.mark.asyncio
async def test_bot_api_rich_message_rejects_existing_item_and_never_uses_edit_endpoint():
    from adapters.port import RemoteItem

    client = FakeBotAPI()
    adapter = make_adapter(client)
    journal = Journal()
    existing = RemoteItem(
        native_id="20", namespace="scheduled", text="text", fingerprint="b" * 64,
        observed_at="2026-12-31T10:00:00Z", scheduled_at="2027-01-01T06:00:00Z",
        native_target=TARGET,
    )
    capability = await adapter.inspect(make_request(existing=existing))
    assert capability.status == "unsupported"
    assert capability.reason == "telegram_bot_api_lifecycle_unsupported"
    assert not client.calls


@pytest.mark.asyncio
async def test_bot_api_rich_message_lost_response_is_unknown_and_never_retried():
    client = FakeBotAPI()
    client.fail_send = True
    adapter = make_adapter(client)
    journal = Journal()
    request = make_request()
    prepared = await adapter.prepare(request, journal.hooks)

    with pytest.raises(OutcomeUnknown) as error:
        await adapter.execute(prepared, journal.hooks)
    assert error.value.code == "telegram_bot_api_response_unknown"
    assert len([call for call in client.calls if call["method"] == "sendRichMessage"]) == 1
    assert journal.markers == [("attempt_rich", "a" * 64)]


@pytest.mark.asyncio
async def test_bot_api_rich_message_readback_mismatch_is_unknown_not_success():
    client = FakeBotAPI()
    client.bad_readback = True
    adapter = make_adapter(client)
    journal = Journal()
    prepared = await adapter.prepare(make_request(), journal.hooks)
    with pytest.raises(OutcomeUnknown) as error:
        await adapter.execute(prepared, journal.hooks)
    assert error.value.code == "telegram_bot_api_rich_readback_mismatch"


@pytest.mark.asyncio
async def test_bot_api_rich_message_requires_exact_one_to_one_media_references():
    client = FakeBotAPI()
    adapter = make_adapter(client)
    journal = Journal()
    request = make_request(content={
        "format": "telegram_rich",
        "blocks": [
            {"type": "paragraph", "text": "A story"},
            {"type": "photo", "media_index": 2},
        ],
    })
    capability = await adapter.inspect(request)
    assert capability.status == "unsupported"
    assert capability.reason == "telegram_rich_media_reference_invalid"
    assert not client.calls


@pytest.mark.asyncio
async def test_bot_api_adapter_does_not_expose_token_in_transport_failure():
    client = FakeBotAPI()
    client.fail_send = True
    adapter = make_adapter(client)
    journal = Journal()
    prepared = await adapter.prepare(make_request(), journal.hooks)
    with pytest.raises(OutcomeUnknown) as error:
        await adapter.execute(prepared, journal.hooks)
    assert TOKEN not in error.value.message


def test_bot_api_credentials_are_strict_and_secret_safe():
    assert telegram_bot_api_credentials({"token": TOKEN}) == {"token": TOKEN}
    for invalid in (
        {},
        {"token": ""},
        {"token": TOKEN, "api_hash": "x"},
        {"token": "not-a-token"},
    ):
        with pytest.raises(DomainError):
            telegram_bot_api_credentials(invalid)


@pytest.mark.asyncio
async def test_bot_api_five_hundred_response_is_unknown_and_never_retried():
    class ServerErrorBotAPI(FakeBotAPI):
        async def post(self, url, *, json=None, data=None, files=None):
            method = url.rsplit("/", 1)[-1]
            if method == "sendRichMessage":
                self.calls.append({"method": method, "json": json, "data": data, "files": files})
                response = Response({"ok": False, "error_code": 500, "description": "Internal Server Error"})
                response.status_code = 500
                return response
            return await super().post(url, json=json, data=data, files=files)

    client = ServerErrorBotAPI()
    adapter = make_adapter(client)
    journal = Journal()
    prepared = await adapter.prepare(make_request(), journal.hooks)
    with pytest.raises(OutcomeUnknown) as error:
        await adapter.execute(prepared, journal.hooks)
    assert error.value.code == "telegram_bot_api_response_unknown"
    assert len([call for call in client.calls if call["method"] == "sendRichMessage"]) == 1
    assert journal.markers == [("attempt_rich", "a" * 64)]


@pytest.mark.asyncio
async def test_native_wiring_registers_bot_api_account_without_mtproto_fallback(tmp_path):
    import json
    from adapters.wiring import native_adapters
    from social_operations.storage import Store

    store = Store(tmp_path / "bot-api.sqlite")
    owner = store.authenticate(store.create_principal("tenant", "owner", owner=True))
    store.add_connection(
        owner, "bot-api", "telegram", account_type="telegram_bot_api",
        secret_ref="VIBEPUBLISH_TG_BOT_API",
    )
    store.bind(owner, "owner", "rich_channel", "bot-api", TARGET)

    class Client:
        def __init__(self):
            self.closed = False

        async def __aenter__(self):
            return self

        async def __aexit__(self, *exc):
            self.closed = True

    client = Client()
    options = {}

    def factory(**kwargs):
        options.update(kwargs)
        return client

    env = {"VIBEPUBLISH_TG_BOT_API": json.dumps({"token": TOKEN})}
    async with native_adapters(
        store, env=env, telegram_bot_api_factory=factory,
    ) as adapters:
        adapter = adapters["bot-api"]
        assert isinstance(adapter, TelegramBotAPIRichAdapter)
        assert adapter.token == TOKEN
    assert client.closed is True
    assert options == {"timeout": 20.0, "trust_env": False, "follow_redirects": False}


def test_rich_content_contract_model_accepts_only_the_closed_block_types():
    from contracts.social_mcp_v1 import catalog

    publish = next(item for item in catalog()["tools"] if item["name"] == "vibepublish_publish")
    schema = publish["inputSchema"]
    from jsonschema import Draft202012Validator, FormatChecker
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    validator.validate({
        "to": ["lovekenig_tg"],
        "content": {
            "format": "telegram_rich",
            "blocks": [
                {"type": "paragraph", "text": "Paragraph"},
                {"type": "photo", "media_index": 0},
            ],
        },
        "media": [{"source": {"kind": "asset", "id": "asset_1"}}],
    })
    invalid = {
        "to": ["lovekenig_tg"],
        "content": {
            "format": "telegram_rich",
            "blocks": [{"type": "photo", "media_index": 20}],
        },
        "media": [{"source": {"kind": "asset", "id": "asset_1"}}],
    }
    assert list(validator.iter_errors(invalid))
