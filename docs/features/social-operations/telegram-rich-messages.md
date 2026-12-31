# Telegram Rich Messages

Status: source implementation in this branch; deployment, a dedicated Bot API
connection and live channel acceptance are not established.

## Why this is a separate transport

Telegram Rich Messages are a Bot API feature. The current native Telegram
publication binding is MTProto and owns provider-native scheduled queues. A
Bot API token is a different credential and cannot be inferred from, or
substituted for, the MTProto `api_id` / `api_hash` / session bundle.

The Bot API Rich Message method has no native scheduled-delivery field and
Bot API does not expose a channel-history read method. Therefore this adapter
is deliberately restricted to **immediate new channel posts**. It does not
introduce a local scheduler, edit or replace an MTProto queued message, move a
queued post to an immediate send, or claim a readback/reconciliation capability
that the Bot API does not provide.

## Typed content

A publication can use:

```json
{
  "format": "telegram_rich",
  "blocks": [
    {"type": "paragraph", "text": "Opening paragraph"},
    {"type": "photo", "media_index": 0},
    {"type": "heading", "text": "A later section", "size": 2},
    {"type": "paragraph", "text": "The next paragraph"}
  ]
}
```

The `media` array remains the normal VibePublish ordered asset input.
Every photo block references one array element by `media_index`. Validation
requires each image to be referenced exactly once, in range, as an image asset;
video, documents, arbitrary Bot API request objects, model-supplied file IDs
and media URLs are not accepted. The initial typed subset is paragraph,
heading, divider and photo, with bounded blocks, UTF-16 text and photo count.

For a Telegram destination, `telegram_rich` is accepted only when its
connection account type is `telegram_bot_api`. That connection's owner-held
secret reference resolves to an environment bundle containing exactly
`{"token":"<Bot API token>"}`. The bot must be a channel administrator with
`can_post_messages`. The adapter calls `getMe`, `getChat` and
`getChatMember` before dispatch, sends multipart media references using
`attach://`, and validates the returned message ID, channel ID, block order,
text and photo file identities before reporting success.

The MTProto account and its native queue are left unchanged. Ordinary
MTProto content continues to use the existing path.

## Lifecycle and failure policy

- `publish` + surface `post` + delivery `now`: supported after Bot API
  identity, channel and posting-rights preflight.
- Native scheduling, edits, forwarding, stories, forum-topic targeting and
  other lifecycle operations: explicitly unsupported.
- A lost `sendRichMessage` response or a mismatched returned rich structure
  becomes `outcome_unknown`; the adapter never sends a second message.
- Bot API channel history is unavailable to this adapter. Reconciliation of
  an ambiguous send remains unknown rather than guessing by message text/time.
- The API response is the only success evidence available in this slice. It
  is not a substitute for subsequent history-readback support or live acceptance.

## Source and verification

Implementation: `social_operations/telegram_rich.py`,
`adapters/telegram_bot_api.py`, `adapters/wiring.py`,
`social_operations/service.py` and `contracts/social_mcp_v1.py`.

Focused source regression: `tests/providers/test_telegram_bot_api_rich.py`.
The tests and CI do not configure a production Bot API token, grant channel
admin rights, deploy the adapter or change an existing scheduled post.
