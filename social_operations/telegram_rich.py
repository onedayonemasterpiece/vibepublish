"""Small, closed Telegram Rich Message model shared by admission and Bot API."""

from __future__ import annotations

from typing import Any

from .domain import DomainError

MAX_BLOCKS = 100
MAX_TEXT_UNITS = 4096
MAX_PHOTOS = 10
MAX_PHOTO_BYTES = 10 * 1024 * 1024


def _text_units(value: str) -> int:
    return len(value.encode("utf-16-le")) // 2


def validate_telegram_rich_content(content: Any, assets) -> tuple[dict, ...]:
    """Validate the narrow, lossless subset VibePublish compiles to Bot API blocks.

    Photos refer to the normal ordered publication media array via media_index.
    No caller-controlled Bot API objects, method names, file IDs or URLs pass through.
    """
    if (not isinstance(content, dict) or set(content) != {"format", "blocks"}
            or content.get("format") != "telegram_rich"
            or not isinstance(content.get("blocks"), list)
            or not 1 <= len(content["blocks"]) <= MAX_BLOCKS):
        raise DomainError("telegram_rich_content_invalid")

    if len(assets) > MAX_PHOTOS:
        raise DomainError("telegram_rich_media_limit")

    blocks = []
    photo_indices = []
    total_text = 0
    for raw in content["blocks"]:
        if not isinstance(raw, dict):
            raise DomainError("telegram_rich_block_invalid")
        kind = raw.get("type")
        if kind == "paragraph":
            if set(raw) != {"type", "text"} or not isinstance(raw["text"], str) or not raw["text"].strip():
                raise DomainError("telegram_rich_paragraph_invalid")
            total_text += _text_units(raw["text"])
            blocks.append({"type": "paragraph", "text": raw["text"]})
        elif kind == "heading":
            if (set(raw) != {"type", "text", "size"} or not isinstance(raw["text"], str)
                    or not raw["text"].strip() or type(raw["size"]) is not int or not 1 <= raw["size"] <= 6):
                raise DomainError("telegram_rich_heading_invalid")
            total_text += _text_units(raw["text"])
            blocks.append({"type": "heading", "text": raw["text"], "size": raw["size"]})
        elif kind == "divider":
            if set(raw) != {"type"}:
                raise DomainError("telegram_rich_divider_invalid")
            blocks.append({"type": "divider"})
        elif kind == "photo":
            if set(raw) != {"type", "media_index"} or type(raw["media_index"]) is not int:
                raise DomainError("telegram_rich_photo_invalid")
            index = raw["media_index"]
            if not 0 <= index < len(assets):
                raise DomainError("telegram_rich_media_reference_invalid")
            photo_indices.append(index)
            blocks.append({"type": "photo", "media_index": index})
        else:
            raise DomainError("telegram_rich_block_type_unsupported")

    if total_text > MAX_TEXT_UNITS:
        raise DomainError("telegram_rich_text_limit")
    if len(photo_indices) != len(assets) or sorted(photo_indices) != list(range(len(assets))):
        raise DomainError("telegram_rich_media_order_invalid")
    for asset in assets:
        role = asset.get("role") if isinstance(asset, dict) else getattr(asset, "role", None)
        mime = asset.get("mime") if isinstance(asset, dict) else getattr(asset, "mime", None)
        if role != "image" or mime not in {"image/jpeg", "image/png", "image/webp"}:
            raise DomainError("telegram_rich_photo_asset_invalid")
    if not any(block["type"] in {"paragraph", "heading"} for block in blocks):
        raise DomainError("telegram_rich_text_required")
    return tuple(blocks)


def telegram_rich_plain_text(blocks) -> str:
    """Plain-text projection for searchable local facts; photos/dividers add no text."""
    return "\n\n".join(block["text"] for block in blocks if block["type"] in {"paragraph", "heading"})


def telegram_rich_payload(blocks, media_names) -> dict:
    """Compile the accepted subset into Bot API InputRichMessage objects."""
    compiled = []
    for block in blocks:
        if block["type"] == "paragraph":
            compiled.append({"type": "paragraph", "text": block["text"]})
        elif block["type"] == "heading":
            compiled.append({"type": "heading", "text": block["text"], "size": block["size"]})
        elif block["type"] == "divider":
            compiled.append({"type": "divider"})
        elif block["type"] == "photo":
            compiled.append({"type": "photo", "photo": {
                "type": "photo", "media": "attach://" + media_names[block["media_index"]],
            }})
        else:
            raise DomainError("telegram_rich_block_type_unsupported")
    return {"blocks": compiled}


def telegram_rich_response_matches(actual, expected) -> tuple[str, ...] | None:
    """Check returned Message.rich_message block structure and uploaded photo identities."""
    if not isinstance(actual, dict) or not isinstance(actual.get("blocks"), list):
        return None
    got = actual["blocks"]
    if len(got) != len(expected):
        return None

    def text_leaves(node):
        result = []
        if isinstance(node, str):
            result.append(node)
        elif isinstance(node, list):
            for value in node:
                result.extend(text_leaves(value))
        elif isinstance(node, dict):
            if isinstance(node.get("text"), str):
                result.append(node["text"])
            else:
                for value in node.values():
                    result.extend(text_leaves(value))
        return result

    def file_ids(node):
        result = []
        if isinstance(node, dict):
            value = node.get("file_unique_id")
            if isinstance(value, str) and value:
                result.append(value)
            for child in node.values():
                result.extend(file_ids(child))
        elif isinstance(node, list):
            for child in node:
                result.extend(file_ids(child))
        return result

    media_ids = []
    for wanted, observed in zip(expected, got):
        if not isinstance(observed, dict) or observed.get("type") != wanted["type"]:
            return None
        if wanted["type"] in {"paragraph", "heading"}:
            observed_text = "".join(text_leaves(observed.get("text")))
            if observed_text != wanted["text"]:
                return None
        elif wanted["type"] == "photo":
            ids = file_ids(observed.get("photo"))
            if not ids:
                return None
            media_ids.append("photo:" + ids[-1])
    if len(media_ids) != sum(block["type"] == "photo" for block in expected):
        return None
    return tuple(media_ids)
