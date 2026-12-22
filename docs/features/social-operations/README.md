# VibePublish Social Operations

## Публичные паблики VK: чтение и комментарии — 2026-12-22

Локальная реализация на ветке `chatgpt/vk-public-read-comments`: публичные feed/item читаются через VK service/reader, комментарии — через VK user/editor, публикация самостоятельных постов остаётся только в прежнем маршруте собственных назначений. Все прежние read/admin маршруты продолжают использовать user/editor, group-token Long Poll оставлен отдельным существующим путём. Production bootstrap связывает `VK_SERVICE_TOKEN` с reader и `VK_USER_TOKEN3` с editor/media; source systemd unit и installer validator обновлены, но unit ещё не установлен. Выбранный offline regression-набор — 175 passed, 198 subtests passed; полный `pytest -q` не собрал 17 модулей из-за отсутствующих в локальном окружении Telethon/Playwright. Merge, deployment и live VK acceptance ещё не выполнены. Подробный контракт и границы: [VK public reads and comments](vk-public-read-comments.md).

## Исходящие предложения каруселей в чужие паблики VK — 2026-11-10

**Требования: Fixed. Код и offline-проверки: реализованы в отдельной ветке. Развёртывание и живой тест: Not done / Not confirmed by user.** Новый владелец-only MCP-путь `vibepublish_vk_proposals` создаёт *предложение на модерацию*, а не публикует пост от имени другого сообщества. Сведения о собственных отправках показываются командой `list`; административный inbox чужого сообщества не читается. Описание сценария, прав доступа, `wall.post` и отказов, нативных вложений, антидублей и приёмки: [VK community proposals](vk-community-proposals.md). Реальная карусель для проверки — [VK270](https://vk.com/wall-241261191_270), шесть фотографий подтверждены свежим read 10.11; отправка в чужую предложку ещё не подтверждена.


## MAX reliability repair — 2026-11-03

Live release readback found the same scheduled native ID, text/entities, clock, correlation and attachment count across independent loads, with only signed CDN URLs rotating. Status: **Not done** until follow-up live verification. Cross-load queue comparison uses attachment count; native receipts bind the fresh references with the existing source attribution, without comparing stale CDN URLs. In-page pre-dispatch media guards are preserved.

The November 3 original recovery reproduced an expired-input failure followed by a local saved-ID success shortcut. For MAX Web, an old checkpoint ID is not a new native observation and cannot finish recovery or bypass finalize. The existing reconcile admission gives the same dispatched attempt its bounded 90-second observation window; the immutable plan supplies media metadata after input bytes expire. This permits observation only and never prepare/Send. The MAX profile-wide quarantine is removed under the owner lifecycle decision; live acceptance remains **Not done**.

Normal MAX feed, publish, edit and schedule readback observes native text, attachment count and provider references without downloading provider media or comparing transcoded hashes. Existing stored original checkpoints remain immutable. Status: **Not confirmed by user** until live acceptance.

Status: **Not done**. Owner-reported daily digest and ordinary MAX publishing are not accepted. The existing worker must retry temporary pre-dispatch UI failures within its fixed horizon; permanent failures retain a precise code. Send/Save remains single-dispatch. Native post identity, text and attachment count establish delivery without downloading photos for hash comparison. Test sends are restricted to the owner-confirmed test group. Live deployment, daily issue reconciliation and dot acceptance remain required.

**VK native-photo edits and transient asset retention (2026-10-31):** [native photo binding](vk-media-binding.md), status **Not confirmed by user** until live acceptance.

## W1 automatic outcomes and status regression — 2026-10-28

Status: **Not confirmed by user** until live acceptance. Temporary provider failures stay within the command's original fixed retry horizon; a prior uncertain child cannot repeat a native effect or block independent networks. The short per-network status maps the saved `needs_auth` code to «Нет действующей авторизации сети», rather than exposing an adapter's raw English error message. The 23 scoped source regressions passed offline; no deployment or live publication is implied.

**Cross-channel navigation:** [fixed owner footer routes and safe semantic compilation](network-footers.md); status: Not confirmed by user after rollout.

## MAX native scheduling preparation (2026-10-10)

Status: **Not confirmed by user**. The reported scheduled-publish/reschedule failures occurred before durable dispatch; live final native write/readback acceptance is still required. Preparation must observe the actual menu after a right click. One additional right click is allowed only while the same connected control, route, text and media remain unchanged and no menu exists; menu selection and final Save/Send are never retried. Named links, native identity, attachment count and calendar guards remain mandatory. The November 3 owner correction supersedes downloaded-photo hash comparison. Record safe action/phase/exception-class diagnostics and preserve a primary browser failure if cleanup also fails. Bind authored caption/composer semantics and the native scheduled clock, excluding unrelated row UI metadata. Qualify a pinned browser/Playwright 1.63 pair separately; version alignment alone did not eliminate the reproduced native browser crash. Do not claim that a successful preparation proves a provider mutation. [Incident and evidence](../../reports/incidents/INC-2026-10-10-max-native-preparation.md).

## Exact existing Telegram post edits and MAX startup isolation (2026-10-09)

Status: **Not confirmed by user** until live provider acceptance. A published Telegram post's scheduled-queue reference can expire after the provider moves it into the feed. The read `query.kind=item` now accepts an exact `https://t.me/<bound-handle>/<message-id>` or `https://t.me/c/<bound-id>/<message-id>` permalink **only within an already granted Telegram destination**; it obtains a fresh provider-backed snapshot whose item ref can be used for an in-place edit. A permalink must never implicitly grant or create another destination. The original photo and publication identity are preserved; no replacement publication. Both the base Telegram adapter and the production `DirectTargetTelegramAdapter` must use the same read-hydration-safe CAS when editing an existing post; the direct-link wrapper cannot bypass that check. Telegram's in-place edit CAS compares stable native content, entities and ordered provider media identities; read-only downloaded photo SHA evidence is excluded because the exact `get_messages` recheck does not download photo bytes. Changed native media IDs or text still block the edit before dispatch. On a rejected Telegram native CAS, only the changed comparison-field names are reported, without native IDs, URLs, text, credentials or downloaded media bytes, to diagnose stale or mismatched projections safely.

A MAX browser lease held by Browser Bridge must not crash the shared Telegram/VK worker. MAX now has a separate, retrying provider lane while existing connections, rights, native receipt requirements and idempotency remain unchanged. The separate lane cannot claim MAX work without an owned adapter and must not treat a pending/failed MAX read as an absent post. This isolation alone does not prove MAX scheduling or feed readback; the MAX account/UI preflight still needs live acceptance.

Current destination lifecycle correction: [VK/Telegram durable destination lifecycle and VK Stories](destination-lifecycle-vk-v1.md).
Telegram-specific discovery history remains in [Telegram destination discovery](telegram-destination-discovery.md).
Stories (VK and Telegram, image/video, links): [stories](stories.md).

> Current remote delivery: **partial, not a runnable release**. The implemented
> behavior and historical test counts below describe the complete archived source.
> Three production modules remain undelivered; current evidence and exact boundaries
> are in [runtime status](../../operations/social-runtime.md).

Current bounded runtime contract/skill: **1.7.0-runtime**, eight tools unchanged.
[Telegram custom emoji](telegram-custom-emoji-v1.md) now has private catalogs,
numbered visual selection, frozen aliases/rules and semantic native entities.
This is offline implementation, **Not confirmed by user**, not a live Telegram
capability claim. Historical design versions below remain requirements context.

> Offline core and native adapter snapshot: [runtime runbook](../../operations/social-runtime.md).
> This is not complete provider implementation or deployment; canonical goals
> below remain binding, including all retained capability and live-verification gates.

Owner requirements: `Fixed`, including the follow-up correction of 2026-09-04.
Engineering realization: selected design `1.1.0-design`, `Not confirmed by user`.
Runtime implementation: core, native Telegram/VK subset and offline VisualService **Not confirmed by user**; remaining capabilities **Not done**.

Contract 1.3 adds mutually exclusive native `item_ref` lifecycle commands (scoped
remote-snapshot CAS) and read-ref forwarding; see the runtime runbook and
[native provenance](../../reference/native-adapter-provenance.md). Native item
management never grants access to another author's private draft or assets.

Contract 1.4 implements the existing visual method and inline branch through one
VisualService, selected-asset hashes, scoped binary resources and single parent
continuation. It does not add a ninth method. Real executor, initial-preset human
acceptance and live capabilities remain unverified; see [visuals](../social-visuals/README.md).

## TG+VK fan-out completion reliability - 2026-10-07

Status: **Not confirmed by user**. Source/runtime regressions are green; the
production rollout and live TG+VK acceptance below are still required.

`Fixed` One execute publication that explicitly targets Telegram and VK is one
business operation. If one child succeeds and the other has a provably safe
continuation path, VibePublish must continue the same immutable operation
automatically instead of ending at partial delivery and requiring a new owner
command. A successful sibling must never be repeated.

Before provider dispatch, only the same frozen VK attempt may be re-admitted.
After dispatch, scheduled `wall.post` may continue only through its frozen
provider-native `guid`, complete postponed-queue observation and bounded exact
readback. No generic post-effect retry is introduced. Ambiguity, changed
authority or payload, non-idempotent lifecycle actions, and exhausted evidence
remain fail-closed.

Restart recovery must continue the same durable operation and attempt. The model
must not work around an unresolved attempt by issuing a second publication with
a new request key.


## Telegram P0 source hardening — 2026-09-12

Status: `Not confirmed by user`. The source fix is internally verified but has not
been rolled out or accepted against the live DevCoveer Telegram session yet.

A user-reported live failure established that a disconnected MTProto transport could
leave the worker alive while later jobs continued to reach an unhealthy Telegram
client. The P0 runtime therefore must health-check/reconnect **before** each Telegram
RPC, must never retry a mutation after an RPC has started, and must resolve numeric
Telegram peers generically from the account's active authorized bindings rather than
from a hard-coded target/access hash. Runtime failures expose only sanitized
`exception_type`, `stage` and `correlation_id`; provider/session exception text is not
part of the receipt. A runtime-health failure must not be represented as supported.

The P0 publish ingress accepts a bounded public `https://` image URL only after
schema/scope validation, public-address DNS validation with pinned resolution,
bounded redirects/body and existing image sanitization. The result becomes a private
VibePublish asset before admission. Telegram `thread_ref`, `role=document` and exact
media readback remain the existing contract: for `https://t.me/c/4379835477/5` the
immutable plan must retain native target `-1004379835477` and topic root `5`, publish
as a document, verify the provider item, read the same topic and expose downloaded
image bytes only through the caller's private asset resource.

Source regressions cover reconnect, active-binding entity hydration, exact topic 5,
document provider confirmation/readback, HTTPS ingress rejection boundaries,
sanitized diagnostics and same-request idempotency. Passing source CI is not live
provider evidence; rollout and live acceptance remain a separate gate.

`Not confirmed by user` Telegram thread/topic listings return attachment metadata
without downloading historical provider bytes. Explicit published item reads retain
the existing provider-byte download and media-evidence hydration path.

## Current source of truth

Read [implementation design](implementation-design-v1.md), [MCP contract](mcp-contract-v1.md), the executable `contracts/social_mcp_v1.py` and the [agent skill](../../llm/vibepublish-social-skill.md).

The [original audit](../../reports/vibepublish-audit-20260904.md) and [handoff](analysis-handoff-20260904.md) are historical evidence, not competing current instructions. In particular, the audit's service-scheduler decision and separate default-deny read-grant decision were rejected by the owner and are superseded here. Imagegen and MAX Web requirements remain binding.

## Owner correction: real provider queues, no local publication scheduler

`Fixed` A scheduled publication is submitted immediately to the native queue of Telegram, VK or MAX. The provider owns execution at the requested time. VibePublish must not maintain a timer, cron job, delayed-send worker or fallback that publishes at that time. This is not merely a change of default backend: local scheduled delivery is excluded.

`Fixed` The person scheduling can inspect the actual queued post at the provider, including its content, media and scheduled time. Success requires readback from that queue, not a local database row, composer screenshot or acceptance toast. The receipt contains an authorized queue/item reference and an actual provider link when available; otherwise it provides exact navigation instructions and protected observed preview evidence. Do not invent a permalink or promise provider-UI login access to a partner who only has VibePublish access.

`Fixed` Cancel, edit and reschedule operate on the existing provider item and verify the change there. A local flag alone is not cancellation. Native queue reads include all items visible in the authorized destination, including those created outside VibePublish.

A connection/surface whose native scheduling has not been proved is reported unsupported, needs authentication or needs review. Never substitute immediate sending or a local queue. MAX continues through its Web UI, not an API. Proving MAX native scheduling/readback/edit/cancel is an implementation gate, not an availability claim made by this design.

The worker may process accepted commands, imports, uploads and observations now. Its short-lived execution backlog is not a publication calendar. On-time provider submission, expired requests and uncertainty are explicit; no accepted command may later become a hidden local scheduled send.

## Owner correction: progressive visibility

`Fixed` The agent must receive accepted state and successive atomic stages without waiting for all providers to finish. Every meaningful operation transition and per-destination result is durably recorded and exposed immediately through incremental status results. Telegram completion must be observable while VK is uploading and MAX is still checking the channel.

The image ingress contract preserves common phone JPEGs: store sanitized PNG when at most 20 MiB, otherwise sanitize the same white-composited pixels as JPEG quality 92, with the derivative's actual MIME carried into publication. Both source and derivative respect the native 20 MiB limit; no additional upload or provider verification stage is introduced. See [asset ingress](../../operations/asset-ingress.md).

The normal publication path is an initial accepted receipt followed by the current per-network `vibepublish_status` summary without a cursor. `wait_final=true` waits at most 40 seconds for all destinations, yet a pending network never hides another's native post/queue reference. A summary read is a read-only SQLite query, not a cursor insert or publication retry. Detailed event consumers retain resumable cursors; MCP progress notifications remain optional. A partial network outcome is a normal finite result, with no agent-side recovery or manual investigation.

An operation that successfully placed all requested items in provider queues is complete as a scheduling command. It does not remain running until publication time. Actual later publication is a separate provider observation.

## Owner correction: reading follows publishing destinations

`Fixed` A partner with active publication access to a bound channel can read all provider-visible content in that channel, including its entire scheduled queue, regardless of which editor or client created the posts. A separate social-read grant is not required for that channel.

The partner can read/search only such destinations, not arbitrary public channels, the operator's unrelated chats, dialogs or account-wide search. Exact links, IDs, cross-post links, media handles, cache entries and pagination cursors cannot expand this boundary. Comments/replies tied to an authorized post can be read where supported; this does not grant the whole linked discussion chat. Provider limitations still apply and are shown honestly.
`Fixed` The system owner may request any chat, channel, dialog or item actually visible to the connected provider account, without a predeclared publishing shortlist. This is bounded by real provider access, not an invented ability to read inaccessible resources.

Read access to shared channel content does not expose another tenant's private drafts, source assets, prompts, credentials, operation logs or generation candidates. The channel-visible projection is distinct from those private records. Revoking a binding invalidates access to cached channel content too.

## Owner correction: searchable publication history

`Fixed` Keep durable facts and references for operations and publications in the database: authorship/provenance, destination, provider item/queue identities, content/media fingerprints, requested and observed time, state and observations. This is an index/history and audit trail, not an execution scheduler.

The agent can find its earlier publications quickly using local history, then request cached statistics or refresh statistics for those exact provider items. Return observation time, provenance and freshness. A native queue read always contacts the provider; local history must not masquerade as its current contents. Missing remote items and queue-to-published ID changes are reconciled rather than guessed.

## Product and provider ownership

VibePublish is one independent service on DevCoveer with MCP and HTTP interfaces over the same application services. It owns adapters, connection references, tenant/principal bindings, aliases/sets, semantic rendering, assets, immediate command execution, native queue management, observations, history and audit.

`Not confirmed by user` after the 2026-09-14 production recovery: Telegram uses independent
VibePublish sessions, including the canonical `VIBEPUBLISH_TELEGRAM_AUTH_BUNDLE`;
never fall back to EventsBot/E2E sessions. The production session must have one
process owner for its full connected lifetime. Diagnostics and acceptance must go
through VibePublish; they must not construct another Telethon client from the
production session while the worker is connected. The runtime must fail closed if
a second conforming worker tries to claim that session. Bot API/business
connections remain separate capability families. VK uses independent role-scoped
VibePublish credentials and reusable donor transport/upload/readback behavior. MAX
uses an isolated persistent profile and specialized Playwright driver; no
general-purpose model agent selects targets or clicks submit.

Tenant-owned credentials and operator-shared credentials are both supported. Operator-shared access requires an owner-created exact destination binding and actual provider publishing rights. Supplying a URL never creates a binding. Multi-tenant isolation, secure onboarding, quotas and revocation belong to the first core batch; the initial administration surface may be owner-only CLI.

EventsBot is a source/test donor and later an API client, never a required runtime dependency or parallel evolving social writer. Domain/editorial event rules remain there. The [donor map](../../reference/events-bot-social-donor-map.md) is inventory, not proof of live VibePublish capabilities.

## Content and full capability baseline

Preserve plain/semantic/rich content, ordered image/video/audio/animation/document media, explicit provider renderings, mentions/emoji, captions and alt text. No silent loss, splitting or lowest-common-denominator downgrade. Optional model adaptation creates a reviewable revision before dispatch; facts, targets and time are never rewritten during execution.

Preserve all verified donor-compatible capabilities: destination/item discovery, feeds/history/search, comments/reactions, stories/statistics, scheduled queues, notifications, audience/community analytics, editorial sampling, recommendations, direct/Saved Messages, posts, albums/video/stories, edits/media replacement/deletes and forwards/reposts. Expose native-specific options through typed fields and tests, never a raw SDK escape hatch. Capabilities are per connection/destination/surface with evidence and observation time.

## MCP surface

The eight task methods remain:

```text
vibepublish_get_started
vibepublish_publish
vibepublish_publication_update
vibepublish_visual
vibepublish_status
vibepublish_read
vibepublish_engage
vibepublish_destinations
```

An active partner publisher normally receives six core methods, including `read` restricted to publishing destinations. Owner-only discovery is not exposed in that partner projection. No separate story/schedule synonym and no model-visible prepare/commit choreography. One publication mutation creates one operation; progress reads do not create extra publications.

## Reliability and related features

SQLite writer diagnostics emit `sqlite_writer_slow_hold` at WARNING only when a transaction actually holds the writer for at least 1000 ms. Monotonic timing starts after successful `BEGIN IMMEDIATE` and ends after commit/rollback; logging occurs after the connection closes. Fields are limited to duration, PID, thread ID and source basename/function/line. No SQL, arguments, payloads, URLs, native IDs or exception text are recorded. Diagnostic failures cannot change the committed result or replace the original transaction exception. Existing acquisition/retry semantics are unchanged; a slow-hold event identifies a source boundary, not historical lock ownership by inference.

Keep request identity separate from the immutable execution plan; freeze concrete set members, content, selected assets and schedule. The common deterministic admission checks intent and authority before publishing; each Telegram, VK or MAX delivery starts immediately after its own prepare, without waiting for other provider preflights. A slow or failed provider prepare never delays or cancels successful siblings. The original command has a fixed horizon: 15 minutes from acceptance for immediate posts, or provider native scheduling time minus lead for delayed posts. Lane wait, preflight, submission and observation share that horizon; retries never extend it. Record the dispatch marker before the effect. Before dispatch retry only the explicitly classified transient provider codes with a fixed 5/15/30/60-second backoff derived from the command age; every other failure (including input/auth/scheduling) ends in a clear refusal. After dispatch observe/reconcile the same attempt only. MAX Web requires a fresh native receipt: its saved ID is only an observation locator, never success, and does not stop bounded automatic observation early. Its historical profile marker does not block independent commands; the existing DB dispatch fence and browser flock remain authoritative. For other providers, a saved post ID becomes a success with a post/queue reference (and the adapter-provided URL, if any) even if readback remains unavailable at deadline. Without a confirmed ID, the exhausted attempt ends in a clear refusal without prompting manual review. Historical [recovery contracts](unknown-resolution.md) remain documented separately; they are not a prerequisite for new publications.

[Social visuals](../social-visuals/README.md) preserves `$imagegen` through the requested `gpt-5.6-luna` route, candidate choice, deterministic exact typography and separate training consent. A pending visual is not yet a queued provider post; approval/selection after the native lead-time window blocks submission instead of sending immediately.

[Video stories](../video-stories/README.md) preserves Telegram editorial control, Kaggle rendering, voice comments, geography/time filters, music, subtitles, safe enhancement and approval. Its output enters this same publishing service; it never adds a local social scheduler.

## Delivery status

This is a design/contract correction, not provider implementation or deployment. New schemas, fixtures and tests describe the corrected contract. Native scheduling, MAX UI, progressive behavior in actual MCP clients, scoped runtime reads, database/history/statistics and imagegen still require the implementation/live gates in the design. No Codex task or live provider operation is authorized or performed by this correction batch.

## VK copied-photo recovery delta

See [ordered photo-ID binding](vk-media-binding.md) for VK-owned media and
[automatic original-attempt recovery](unknown-resolution.md). No VK media warning
places unrelated publications in connection quarantine. Live verification
remains separate in [DevCoveer acceptance](../../operations/devcoveer-acceptance-20260905.md).

## Telegram P0 acceptance integration — 2026-09-12

Status: `Not confirmed by user` for local implementation/tests; deployment and
live target acceptance `Not done`. Source is exactly
`cee52feb875ca0e7d6a64c00056bd3e9abb8974e` on
`work/vibepublish-core-20260904`; its no-file verification commit follows
`25d720712b8301163262f91cbbd6d2d48cebf8b1`, the eleven-file Telegram transport delta.
The common ancestor with the acceptance checkout is
`87be8fcfca1229c419a5e0e47a8d68dacff5ea1f`.

- Exact forum-topic reads and writes require an already active peer binding;
  `thread_ref` selects a topic but never grants a destination. Acceptance basic
  Chat creator-only restrictions remain separate from megagroup native rights.
- Text, PHOTO and DOCUMENT have native send/readback implementations. DOCUMENT
  here means an image sent as a file (PNG/JPEG/WebP), not arbitrary PDF/binary
  transport. Non-image documents remain metadata-only on read.
- `Not confirmed by user`: Telegram delivery confirmation requires exact native
  identity, destination/topic, text and media binding. Telegram-normalized entity
  metadata is retained as observed provider data but is not an equality gate and
  cannot by itself quarantine an already completed publication.
- Authorized photo/image-document reads download provider bytes into private
  verified assets, exposed through `vibepublish://assets/<id>` and the existing
  `vibepublish://assets/{asset_id}` MCP template. Provider-byte evidence hashes
  need not equal the sanitized PNG derivative hash returned by the resource.
- Durable native-response checkpoints support observation-only recovery after
  worker restart when message IDs were saved. For lost Telegram publish/forward
  responses without native IDs, W4 reuses checkpointed `random_id` values in
  the same MTProto request: Telegram deduplicates and returns the original
  message IDs; no text/time matching or new publication identity. Offline
  restart regressions cover text, photo and document with one provider effect.
- Acceptance OAuth/HTTPS/server/worker glue, MAX integration and prompt-first
  visual semantics are preserved. No historical Imagegen repair is included.

Existing configuration's `street-story-runtime.conf` server drop-in specifies
18766, overriding the base unit's 18765. No port edit is required. Deployment
must still follow worker-stop, server-stop, server-start, verified loopback
listen, worker-start; no live acceptance claim follows from local tests.
Worker SQLite startup remains `Not done`; see
[the bounded incident record](../../reports/incidents/INC-2026-09-12-acceptance-sqlite-io.md).
Current bounded execution evidence is in
[the runtime record](../../operations/social-runtime.md#telegram-p0-stage-b-g-local-integration--2026-09-12).

## Local M2M archive connector (2026-10-18)

**Fixed requirement / Not done implementation.** Governed by
[canonical DevCoveer on-host policy](https://github.com/onedayonemasterpiece/codex-devcoveer-mcp/blob/main/docs/operations/local-service-connections.md).
Existing Street Story→VibePublish HTTP bearer integration is the reference.
A local producer must authenticate with a dedicated revocable technical service
principal, not with an owner or browser OAuth token. For RKB permit only
`media_store` archive commands bound to its existing KB Telegram destination
and exact source/illustration topics (2/4). A plain `publish` binding to a
Telegram chat is **not** sufficient topic authorization; the receiver must enforce
topic rights on put/list/get/search and receipt/asset access. RKB must verify
native document readback with original SHA-256 before `archive_status=verified`.
Keep the user-facing OAuth server unchanged. No new reverse proxy, central broker,
database service or global owner access is justified. Do not report this as
deployed until live provider evidence exists.
