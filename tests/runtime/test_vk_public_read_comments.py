from __future__ import annotations

import copy
import json

import pytest

from adapters.vk import VKAdapter
from adapters.vk_transport import VKHTTPTransport
from adapters.wiring import vk_credentials
from social_operations.domain import DomainError
from social_operations.service import Application
from social_operations.storage import Store
from social_operations.worker import Worker
from tests.providers.scripted import VKTransport

NOW = 1_800_000_000
PUBLIC_ID = 202
PUBLIC_TARGET = f"-{PUBLIC_ID}"
PUBLIC_POST_ID = 270
OWN_TARGET = "-101"


class VKReplyTransport(VKTransport):
    def __init__(self):
        super().__init__()
        self.reader_kind = "service"
        self.comments = {}
        self.comment_guids = {}
        self.next_comment_id = 500

    async def invoke(self, *, role, method, params):
        if method == "wall.createComment":
            assert role == "editor"
            self.calls.append((method, role, copy.deepcopy(params)))
            if self.before_mutation:
                self.before_mutation(method)
            guid = params["guid"]
            if guid in self.comment_guids:
                return {"comment_id": self.comment_guids[guid]}
            self.effects += 1
            self.next_comment_id += 1
            ident = self.next_comment_id
            self.comments[(params["owner_id"], ident)] = {
                "id": ident,
                "owner_id": params["owner_id"],
                "post_id": params["post_id"],
                "text": params["message"],
                "date": NOW,
            }
            self.comment_guids[guid] = ident
            if self.after_mutation:
                self.after_mutation(method)
            return {"comment_id": ident}
        if method == "wall.getComment":
            assert role == "editor"
            self.calls.append((method, role, copy.deepcopy(params)))
            if self.fail_read:
                raise OSError("fixture comment read failure")
            row = self.comments.get((params["owner_id"], params["comment_id"]))
            return {"items": [copy.deepcopy(row)] if row else []}
        return await super().invoke(role=role, method=method, params=params)


def setup(tmp_path):
    store = Store(tmp_path / "ledger.sqlite", clock=lambda: NOW)
    owner = store.authenticate(store.create_principal("tenant", "owner", owner=True))
    store.add_connection(owner, "vk-user", "vk", account_type="vk_user")
    store.bind(
        owner, "owner", "my_vk", "vk-user", OWN_TARGET,
        rights=("publish", "edit", "reschedule", "cancel", "delete"),
    )
    transport = VKReplyTransport()
    transport.groups[PUBLIC_ID] = {
        "id": PUBLIC_ID,
        "type": "page",
        "is_admin": 0,
        "admin_level": 0,
        "is_closed": 0,
        "screen_name": "eto_koenig",
        "name": "Это Кёниг, детка!",
    }
    transport.posts[(int(PUBLIC_TARGET), PUBLIC_POST_ID)] = {
        "id": PUBLIC_POST_ID,
        "owner_id": int(PUBLIC_TARGET),
        "text": "История одного места",
        "date": NOW - 60,
        "post_type": "post",
        "attachments": [],
    }

    def before_mutation(method):
        if method == "wall.createComment":
            with store.connection() as db:
                dispatched = db.execute(
                    "SELECT count(*) FROM attempts WHERE provider='vk' AND dispatched=1"
                ).fetchone()[0]
                assert dispatched > 0, "VK comment sent before the durable dispatch marker"

    transport.before_mutation = before_mutation
    app = Application(store)
    adapter = VKAdapter(
        transport, connection_id="vk-user", account_type="vk_user", clock=store.clock
    )
    worker = Worker(
        store, {"vk-user": adapter}, connection_ids=("vk-user",), include_unrouted=False
    )
    return store, owner, app, worker, transport


async def read_public_feed(store, owner, app, worker):
    accepted = await app.call(owner, "vibepublish_read", {
        "query": {"kind": "feed", "destination": "https://vk.com/eto_koenig"},
        "limit": 10,
    })
    assert accepted["state"] == "accepted", accepted
    assert await worker.run_once(operation_id=accepted["operation_id"])
    receipt = store.receipt(owner, accepted["operation_id"])
    assert receipt["state"] == "verified", receipt
    return receipt["items"]


@pytest.mark.asyncio
async def test_owner_reads_any_open_vk_community_through_service_reader(tmp_path):
    store, owner, app, worker, transport = setup(tmp_path)
    items = await read_public_feed(store, owner, app, worker)
    assert len(items) == 1
    item = items[0]
    assert item["text"] == "История одного места"
    assert item["public_source"] is True
    assert item["native_target"] == PUBLIC_TARGET
    assert item["url"] == f"https://vk.com/wall{PUBLIC_TARGET}_{PUBLIC_POST_ID}"
    read_calls = [
        (method, role) for method, role, _ in transport.calls
        if method in {"groups.getById", "wall.get", "wall.getById"}
    ]
    assert read_calls
    assert all(role == "reader" for _, role in read_calls)
    assert not any(method == "wall.post" for method, _, _ in transport.calls)
    with store.connection() as db:
        assert db.execute("SELECT count(*) FROM bindings").fetchone()[0] == 1


@pytest.mark.asyncio
async def test_owner_reads_foreign_vk_post_permalink_without_binding(tmp_path):
    store, owner, app, worker, transport = setup(tmp_path)
    accepted = await app.call(owner, "vibepublish_read", {
        "query": {
            "kind": "item",
            "item_ref": f"https://vk.com/wall{PUBLIC_TARGET}_{PUBLIC_POST_ID}",
        },
    })
    assert accepted["state"] == "accepted", accepted
    assert await worker.run_once(operation_id=accepted["operation_id"])
    receipt = store.receipt(owner, accepted["operation_id"])
    assert receipt["state"] == "verified", receipt
    item, = receipt["items"]
    assert item["native_target"] == PUBLIC_TARGET
    assert item["url"] == f"https://vk.com/wall{PUBLIC_TARGET}_{PUBLIC_POST_ID}"
    calls = [(method, role) for method, role, _ in transport.calls]
    assert ("wall.getById", "reader") in calls
    assert not any(method == "wall.post" for method, _ in calls)


@pytest.mark.asyncio
async def test_owner_comments_on_foreign_public_post_as_user_and_reads_back_exact_comment(tmp_path):
    store, owner, app, worker, transport = setup(tmp_path)
    item, = await read_public_feed(store, owner, app, worker)
    comment_text = "Добавлю важную историческую деталь."
    accepted = await app.call(owner, "vibepublish_engage", {
        "command": {
            "kind": "reply",
            "item_ref": item["ref"],
            "content": {"text": comment_text},
        },
        "request_key": "vk-public-reply-once",
    })
    assert accepted["state"] == "accepted", accepted
    assert await worker.run_once(operation_id=accepted["operation_id"])
    receipt = store.receipt(owner, accepted["operation_id"])
    assert receipt["state"] == "verified", receipt
    assert transport.effects == 1
    create_calls = [
        params for method, role, params in transport.calls if method == "wall.createComment"
    ]
    assert len(create_calls) == 1
    assert create_calls[0]["owner_id"] == int(PUBLIC_TARGET)
    assert create_calls[0]["post_id"] == PUBLIC_POST_ID
    assert create_calls[0]["message"] == comment_text
    assert create_calls[0]["guid"]
    calls = [(method, role) for method, role, _ in transport.calls]
    assert ("wall.createComment", "editor") in calls
    assert ("wall.getComment", "editor") in calls
    assert all(
        role == "reader"
        for method, role in calls
        if method in {"groups.getById", "wall.get", "wall.getById"}
    )
    assert transport.posts[(int(PUBLIC_TARGET), PUBLIC_POST_ID)]["text"] == "История одного места"
    assert not any(method == "wall.post" for method, _, _ in transport.calls)
    with store.connection() as db:
        assert db.execute("SELECT count(*) FROM bindings").fetchone()[0] == 1
        rights = json.loads(db.execute(
            "SELECT rights FROM bindings WHERE alias='my_vk'"
        ).fetchone()[0])
        assert "reply" not in rights


@pytest.mark.asyncio
async def test_private_vk_community_is_refused_before_read_or_comment(tmp_path):
    store, owner, app, worker, transport = setup(tmp_path)
    transport.groups[PUBLIC_ID]["is_closed"] = 1
    accepted = await app.call(owner, "vibepublish_read", {
        "query": {"kind": "feed", "destination": "https://vk.com/eto_koenig"},
        "limit": 10,
    })
    assert accepted["state"] == "accepted", accepted
    assert await worker.run_once(operation_id=accepted["operation_id"])
    receipt = store.receipt(owner, accepted["operation_id"])
    assert receipt["state"] == "blocked", receipt
    assert not any(
        method in {"wall.get", "wall.getById", "wall.createComment", "wall.post"}
        for method, _, _ in transport.calls
    )


def test_service_reader_token_cannot_comment_or_publish_but_user_editor_can():
    credentials = vk_credentials({
        "roles": {
            "reader": {"token": "fixture-service-token", "kind": "service"},
            "editor": {"token": "fixture-user-token", "kind": "user"},
        }
    })
    transport = VKHTTPTransport(tokens=credentials)
    assert transport.reader_kind == "service"
    assert transport.permits("reader", "wall.get", group_id=PUBLIC_ID)
    assert transport.permits("reader", "wall.getById", group_id=PUBLIC_ID)
    assert not transport.permits("reader", "wall.createComment", group_id=PUBLIC_ID)
    assert not transport.permits("reader", "wall.post", group_id=PUBLIC_ID)
    assert transport.permits("editor", "wall.createComment", group_id=PUBLIC_ID)
    assert transport.permits("editor", "wall.post", group_id=101)

    group_reader = VKHTTPTransport(tokens=vk_credentials({
        "roles": {
            "reader": {
                "token": "fixture-group-token",
                "kind": "group",
                "group_id": PUBLIC_ID,
            },
            "editor": {"token": "fixture-user-token", "kind": "user"},
        }
    }))
    assert group_reader.permits("reader", "groups.getLongPollSettings", group_id=PUBLIC_ID)
    assert group_reader.permits("reader", "groups.getLongPollServer", group_id=PUBLIC_ID)
    assert not group_reader.permits("reader", "wall.createComment", group_id=PUBLIC_ID)


def test_service_token_is_accepted_only_for_reader_credential_role():
    with pytest.raises(DomainError):
        vk_credentials({
            "roles": {
                "reader": {"token": "fixture-reader", "kind": "user"},
                "editor": {"token": "fixture-service", "kind": "service"},
            }
        })
    with pytest.raises(DomainError):
        vk_credentials({
            "roles": {
                "reader": {"token": "fixture-service", "kind": "service", "group_id": 202},
                "editor": {"token": "fixture-user", "kind": "user"},
            }
        })


@pytest.mark.asyncio
async def test_existing_owned_feed_continues_using_user_editor_not_service_reader(tmp_path):
    store, owner, app, worker, transport = setup(tmp_path)
    accepted = await app.call(owner, "vibepublish_read", {
        "query": {"kind": "feed", "destination": "my_vk"},
        "limit": 10,
    })
    assert accepted["state"] == "accepted", accepted
    assert await worker.run_once(operation_id=accepted["operation_id"])
    receipt = store.receipt(owner, accepted["operation_id"])
    assert receipt["state"] == "verified", receipt
    feed_calls = [
        (method, role) for method, role, _ in transport.calls
        if method in {"wall.get", "wall.getById", "groups.getById"}
    ]
    assert feed_calls
    assert all(role == "editor" for _, role in feed_calls)


@pytest.mark.asyncio
async def test_vk_comment_lost_ack_recovers_same_guid_without_duplicate(tmp_path):
    store, owner, app, worker, transport = setup(tmp_path)
    item, = await read_public_feed(store, owner, app, worker)
    comment_text = "Повторная отправка с тем же ключом не создаёт дубль."
    accepted = await app.call(owner, "vibepublish_engage", {
        "command": {
            "kind": "reply",
            "item_ref": item["ref"],
            "content": {"text": comment_text},
        },
        "request_key": "vk-public-reply-lost-ack",
    })
    assert accepted["state"] == "accepted", accepted

    def lose_first_ack(method):
        if method == "wall.createComment":
            transport.after_mutation = None
            raise OSError("fixture lost comment acknowledgement")

    transport.after_mutation = lose_first_ack
    assert await worker.run_once(operation_id=accepted["operation_id"])
    pending = store.receipt(owner, accepted["operation_id"])
    assert pending["state"] == "running", pending
    assert transport.effects == 1

    store.clock = lambda: NOW + 6
    assert await worker.run_once(operation_id=accepted["operation_id"])
    verified = store.receipt(owner, accepted["operation_id"])
    assert verified["state"] == "verified", verified
    assert transport.effects == 1
    create_calls = [
        params for method, role, params in transport.calls if method == "wall.createComment"
    ]
    assert len(create_calls) == 2
    assert create_calls[0]["guid"] == create_calls[1]["guid"]
