from __future__ import annotations

import io
import tempfile
import unittest
from pathlib import Path

from PIL import Image

from social_operations.assets import import_image
from social_operations.service import Application
from social_operations.storage import Store


class TelegramRichAdmissionTests(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.store = Store(Path(self.temp.name) / "ledger.sqlite")
        self.actor = self.store.authenticate(
            self.store.create_principal("tenant", "owner", owner=True)
        )
        self.app = Application(self.store)

        self.store.add_connection(
            self.actor, "mtproto", "telegram", account_type="mtproto_user",
            secret_ref="VIBEPUBLISH_TG_MTPROTO", shared=True,
        )
        self.store.bind(
            self.actor, "owner", "existing_mtproto", "mtproto",
            "-1002079710441",
        )

        self.store.add_connection(
            self.actor, "bot-api", "telegram", account_type="telegram_bot_api",
            secret_ref="VIBEPUBLISH_TG_BOT_API", shared=True,
        )
        self.store.bind(
            self.actor, "owner", "rich_channel", "bot-api",
            "-1002079710441",
        )

        image = io.BytesIO()
        Image.new("RGB", (24, 16), (90, 120, 160)).save(image, format="JPEG")
        self.asset_ref = import_image(
            self.store, self.actor, image.getvalue(), "image/jpeg",
        )

    def args(self, destination="rich_channel", *, delivery=None, content=None):
        value = {
            "to": [destination],
            "content": content or {
                "format": "telegram_rich",
                "blocks": [
                    {"type": "paragraph", "text": "Opening text"},
                    {"type": "photo", "media_index": 0},
                    {"type": "heading", "text": "Next section", "size": 2},
                ],
            },
            "media": [{"source": {"kind": "asset", "id": self.asset_ref}}],
        }
        if delivery is not None:
            value["delivery"] = delivery
        return value

    async def test_immediate_rich_post_is_admitted_for_explicit_bot_api_binding(self):
        receipt = await self.app.call(
            self.actor, "vibepublish_publish", self.args(),
        )
        self.assertNotIn("error", receipt, receipt)
        self.assertEqual(receipt["state"], "accepted")
        with self.store.connection() as db:
            plan, = db.execute(
                "SELECT plan FROM attempts WHERE operation_id=?",
                (receipt["operation_id"],),
            ).fetchall()
            self.assertEqual(
                __import__("json").loads(plan["plan"])["account_type"],
                "telegram_bot_api",
            )

    async def test_scheduled_rich_post_is_rejected_at_admission_before_operation(self):
        receipt = await self.app.call(
            self.actor, "vibepublish_publish",
            self.args(delivery={"kind": "at", "at": "2030-07-04T14:30:00Z"}),
        )
        self.assertEqual(receipt["error"]["code"], "telegram_bot_api_rich_lifecycle_unsupported")
        with self.store.connection() as db:
            self.assertEqual(
                db.execute("SELECT count(*) FROM operations").fetchone()[0], 0,
            )
            self.assertEqual(
                db.execute("SELECT count(*) FROM attempts").fetchone()[0], 0,
            )

    async def test_mtproto_binding_cannot_receive_bot_api_rich_content(self):
        receipt = await self.app.call(
            self.actor, "vibepublish_publish", self.args("existing_mtproto"),
        )
        self.assertEqual(receipt["error"]["code"], "telegram_rich_requires_bot_api")
        with self.store.connection() as db:
            self.assertEqual(
                db.execute("SELECT count(*) FROM operations").fetchone()[0], 0,
            )

    async def test_bot_api_binding_requires_typed_rich_content(self):
        receipt = await self.app.call(
            self.actor, "vibepublish_publish",
            self.args(content={"text": "Plain content"}),
        )
        self.assertEqual(receipt["error"]["code"], "telegram_bot_api_rich_content_required")
        with self.store.connection() as db:
            self.assertEqual(
                db.execute("SELECT count(*) FROM operations").fetchone()[0], 0,
            )

    async def test_rich_media_must_be_referenced_once_in_block_order(self):
        receipt = await self.app.call(
            self.actor, "vibepublish_publish",
            self.args(content={
                "format": "telegram_rich",
                "blocks": [
                    {"type": "paragraph", "text": "Opening text"},
                    {"type": "photo", "media_index": 0},
                    {"type": "photo", "media_index": 0},
                ],
            }),
        )
        self.assertEqual(receipt["error"]["code"], "telegram_rich_media_order_invalid")
        with self.store.connection() as db:
            self.assertEqual(
                db.execute("SELECT count(*) FROM operations").fetchone()[0], 0,
            )
