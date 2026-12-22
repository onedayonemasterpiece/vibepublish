# Changelog

## [Unreleased]

- VK public read/comments: align the foreign-permalink regression with the owner-approved public reader route without creating a foreign destination binding; update the production credential fixture to require distinct service-reader and user-editor tokens while preserving exact-key/no-fallback checks. No live provider access or rollout is implied.

- Production worker: align the canonical VK token selection and installer regression checks with the verified owner credential `VK_USER_TOKEN1`; preserve explicit selection without fallback. Live activation and the missed publication remain separate from source delivery.

- VK photo reads: record per-download duration, DNS/header timing and cancellation phase in existing sanitized provider diagnostics. Preserve read results, photo budget and no-retry behavior.

- Production worker: terminate on an unhandled SQLite failure before asynchronous cleanup can stall systemd recovery; preserve existing lock-contention handling, durable UNKNOWN and fencing semantics. Live verification remains separate.

- VK public community reads and comments: add a separate read-only public-wall route using the configured service reader and exact owner/post identity; add user-token `wall.createComment` with a frozen `guid`, durable dispatch checkpoint and `wall.getComment` readback. The one-operation authority does not grant a permanent foreign destination binding or publish right. Existing own/managed community publishing route remains unchanged. Production bootstrap maps `VK_SERVICE_TOKEN` to reader and `VK_USER_TOKEN1` to user editor/media; legacy reads remain user/editor. The source systemd unit names both keys. The comment checkpoint uses `comment_id` and existing same-attempt reconciliation with the same frozen `guid` after a lost acknowledgement; no duplicate effect in regression. Group-token Long Poll remains on its original role; the installer validator requires both key selectors. Offline selected regression: 175 passed, 198 subtests passed; full-suite collection remains blocked by missing local Telethon/Playwright dependencies. Live token scopes, installed service reload and provider acceptance remain unverified. [Feature contract](docs/features/social-operations/vk-public-read-comments.md).

- Story Carousel: document the exact existing point/card shape and all four modality values in ordinary author steps; distinguish editorial roles/headings from JSON fields and complete new entities from partial patches. No schema/API change.

- Story Carousel: make VK caption a useful standalone narrative that complements cards and preserves substantial source context; replace the fixed short-caption formula and mandatory CTA with readable, purpose-driven length and an appropriate ending. Route ordinary skill and export/review steps to the canonical guidance. Separate documented VK recommendation signals from unproven reach/length/timing benchmarks; preserve required attribution and avoid automatic comment-link moves or new analytics/publishing mechanisms. Live delivery and creative acceptance remain separate.

- Story Carousel (issue239, slices 2–3): return one revision-bound work_context through normal MCP text/structured replies and stored operation receipts, with exact guide digest, observed/declared/reviewed limits and one advisory get address. Reconcile typed authoring guidance, word/card-count heuristics and intentional split; preserve the generative plan after a local component failure and remove repeated applied/skipped reports. Live, cold reader evidence and owner acceptance remain open.

- Story Carousel (issue239, slice 1): preserve literal source materials, modality, narrative and stable card/point links in one nullable structured payload on immutable revisions; add typed partial edits and explicit legacy migration with unchanged CAS/request-key replay. Retain material image assets and same-owner originals through the existing dependency closure even outside SVG. Update the RKB archive provision preflight to require active schema13 without silently upgrading an old ledger; preserve its identity, ACL/topics and dry-run/apply/replay. Package additive schema13; API and worker require a coordinated upgrade, with no automatic downgrade to schema12. Work context, instruction reconciliation, live and cold creative acceptance remain separate.

- Story Carousel: preserve the source’s central event and author emphasis in the visible card narrative, review the whole retelling as well as individual phrases, and prefer sans-serif generated body paragraphs without banning serif roles.

- Story Carousel guide: remove the unconditional ±96 px seam-text failure in 30-seams and the hard-coded seven-card replay in 99-platform; reuse the existing Q31, s09/s10 and actual card count. Keep historical r9 distinct from the text-only r14/r15 coverage update; dot E2E and visual acceptance remain open.
- Story Carousel guide 85: scope the style passport and same-role samples to finished components after generated composition sketches, remove the false first-revision note in the process map, and reconcile the existing coverage audit with full transcript provenance and unresolved Slack-ID mapping; dot E2E/visual acceptance remains open.
- Story Carousel process chapter now follows existing s03: generate and compare the overall composition before transferring it into an SVG sketch, then generate finished components for their chosen positions. Remove the contradictory instruction to postpone every generation until after a manually assembled sketch; position and style-sample rules concern finished components. Model behavior remains subject to dot's E2E verification.

- Story Carousel coverage audit: record the November 9 live guide/reference/icon checks and the observed Building96 copy defect; track existing PR 230 and dot's pending behavior verification separately from source delivery and historical manual QA.
- Story Carousel editorial guidance: remove empty personification, generic praise, invented drama and redundant wording from cards and captions; retain concrete observations, grounded author meaning and useful expressive language. Apply the existing editorial rule at storyboard s02, final review s09/Q09 and caption preparation, without a real-post denylist, new gate or runtime behavior change. Source checks do not establish deployed model behavior or owner acceptance.

- Story Carousel guide per owner voice notes 08.11: every author thesis/observation reaches the cards with its meaning (s01, checked in s09); author photos are what the author wants, best chosen, internet additions with source; heroes are not cropped without intent and may span two or three cards, landscapes may be cropped; the composition sketch is a block-level layout of all elements (headline, subheadline, text, quote, wide/small image, CTA).
- Retention diagnostics: add wall and calling-thread CPU durations for five existing classification stages plus aggregate row/pair/pass counts to the existing after-release slow-maintenance warning. Preserve SQL, hold/expiry decisions, transaction boundaries and cadence; this measures residual latency without claiming a speedup or completed incident resolution.

- Story Carousel review: master includes ST7 for variety; ST3 checks a consistent manner within each role, without treating repeated size, position or block shape as an automatic defect. The s09 master pass includes ST7 and consults K19 on lettering when needed.
- Story Carousel review keeps cohesion: s09 treats media crossing into the neighbouring card as intent (no shrinking an object to its card window, no removing the crossing; only accidental touches and covered text are fixed); the chosen s03 composition sketch is imported so s08 montage and s09 review compare against it. Evidence: E2E d894 redo notes «no bird cut at C2|C3», «connector stub removed», «C3 reduced to window width».
- Story Carousel cascade keeps cohesion end to end: s02 plans media for a whole canvas with meaningful transitions between cards; s08 mounts by the chosen s03 composition and keeps shared media across both cards.
- Story Carousel: s03 compares cohesion of the whole canvas and variety of techniques; K14 flags a fragmented canvas or transitions that do not support the story or composition. Keep card meaning clear within a connected composition; shared photos or objects are one possible transition technique; show the strongest shot whole and large and use different source shots for multiple isolated objects.
- Story Carousel guide: reverted the lettering/background change and restored the s09 note «RGB preview does not prove alpha loss» — the «white plates» evidence came from an auditor render that read RGB derivatives instead of the retained alpha originals; production renders were clean.
- Story Carousel guide: #222 reverted the lettering/background prescription from #221 and withdrew its Sunny r19 white-plate claim; the auditor had read RGB derivatives instead of retained alpha originals.
- Story Carousel step s09: read visible card text before interpreting the story; flag unintended word occlusion or clipping, verify intentional seam splits separately and in pairs, and check unexpected component plates in the actual render while allowing deliberate panels. RGB previews do not establish source alpha loss. Preserve documentary context photos and use F1/F2 for isolated heroes.
- Story Carousel storytelling restored from the 06.11 research: core starts with audience and the one takeaway; HOOK must be understandable on its own (intrigue does not hide the main fact); CTX becomes orientation for a reader without context (required); GAP «knowledge limit» role removed (bred hedging); every card understandable as a screenshot; s02 now loads §1 core and §3 arcs.
- Story Carousel guide: removed every example tied to real posts (monument, bird/ship, exhibition, places, years, VK ids) from text, review bank and study images; replaced with neutral placeholders (owner 08.11: the guide may contain no examples related to real posts).
- Story Carousel guide (owner review of VK Sunny post 08.11): derive cover exposition and participant identities from the material and sources in the story brief; introduce the author thesis by card 1–2 and review the visible card sequence before comparing it with that brief, without filling gaps from the caption. State the author hypothesis as a hypothesis without «пока не / не подтверждено / не доказано» hedging. F4 cutting follows visibly distorted generation; F6 photo windows do not replace F1/F2 for a strong isolated hero, while meaningful original photos with their background remain allowed.
- Story Carousel review K15: inspect unintended pasted plates in the exact render/export; preserve intentional composition and do not infer alpha loss from RGB previews. No rendering or publication behavior changes.
- MCP guidance: map the latest provider/current read item `ref` explicitly to mutation `item_ref`; clarify that full asset inspection reads the requested stored asset, while component thumbnails flatten transparency onto white. Assess alpha-related montage defects in the exact carousel render/export. No schema, identity, rendering or publication behavior changes; live agent verification remains pending.

- Story Carousel composition: avoid an unused EXIF transpose/copy for opaque PNG/WebP originals while preserving late PNG tRNS, alpha orientation and access/integrity checks. Decoding and JPEG handling are unchanged; no render-latency cause or speedup is claimed.

- Story Carousel guide: a component sits seamlessly — a rectangle of another tone around it (white plate on beige) is a montage defect unless the plate is a deliberate composition element (seen in E2E d894 r11).
- MCP input validation: return the failing field and sanitized schema rule with `retry_safe=true` only for rejection before handler dispatch. Keep authorization/domain/unknown-outcome failures non-retryable and never fabricate an operation ID. Add a complete s01 create example with its required top-level request key; record the step note on the first revise. Regression checks cover missing keys, overlong briefs, unknown fields, no durable/dispatch effects and the valid example. Align the canonical composition stage with merged s03: 2–3 generated sketches, then one selected final direction by default; multiple finished variants remain appropriate when requested or when a substantive alternative warrants comparison.

- Story Carousel step s03: references are hints that widen composition and techniques, not a template — own composition, techniques may be combined, level must hold up; 2–3 generated composition variants with selection of the best restored (lost in #201) (owner 08.11).
- Story Carousel guide: trust photo clarified — from a series, one shot (not necessarily the cut-out one) keeps its real background; the same photo is not shown both with and without background (owner 08.11).
- Story Carousel guide: keep the required hook and interesting turn; replace the shorter-carousel fallback with source research before storyboard and a concrete owner question only as a last resort. Ground the turn in material and replace unsupported audience-ignorance examples. Clarify narrative voice versus compact photo/source credit; require research for before photos and use a before/after pair when a relevant documentary image is available and the comparison serves the story, without inventing the past or waiting on an unavailable archive. Remove the unconditional 2–3 composition-variant quota: generate a connected composition, compare it beside the opened target reference and repeat when weak; note the actual work. Add a complete card-render example using the numeric card field. Record the owner's clarification in the canonical feature; no runtime or workflow-state change.

- Story Carousel guide: wording — the strong object is never pre-cut with a tool before generation; the generator receives the whole author photo and returns the object on the card colour (F2) or on the card background fragment (F1).
- Story Carousel guide: the author photo is the source, not a sample — the background-free object is a high-fidelity reproduction of the same photo with only the background changed to the card background; the real photo with its own background is also shown so the post stays believable (owner 08.11).
- Story Carousel guide: F1 object prompt no longer speaks only of letters; F4 tool cutting is chosen directly when the object must stay documentary-exact (real damage, inscriptions, faces), without a mandatory F1 attempt.
- Story Carousel step s03: open every reference in the catalog (library pages without query), not a sample of three, before choosing the target reference (owner 08.11).
- Story Carousel guide: the strong object without background is generated on the cut-out background fragment of its future place (F1, author photo as sample) so it sits seamlessly; tool cutting (alpha / silhouette clipPath, F4, 70-montage §3) stays as a fallback for individual cases (owner, #story-carousel 08.11).
- Story Carousel step s03: references first (open at least three, choose the target reference the story will resemble), then the composition is generated by the image generator as 2–3 connected whole-story variants, compared with the reference and the best one transferred into the SVG sketch (owner, #story-carousel 08.11 08:04). The sketch was previously optional and references were consulted only after an SVG layout.
- Worker media: reuse the already verified immutable prepared request after rechecking the existing source-link grant, removing the second attachment BLOB load before execution. Preserve fresh reconciliation/finalization reads, authority, revision/dispatch CAS and native outcomes. Real Store regressions show one read per asset for successful Telegram/VK publish and VK edit and refuse revoked source grants before upload; worker rollout and OOM causality remain separate.

- Story Carousel review delivery: `render` returns every question tagged for its view instead of silently keeping the first five; tag lines are capped at seven (test-enforced) and now hold the owner's priorities — story meaning, beauty next to references, text vs image, cohesion, clean card, one manner per role, primary generated lettering. Contract `review_questions` maxItems 5 → 7. New K19 «authored text generated, not typeset» is delivered for master and card and carries the SVG `<text>` count (verified cold Sunny f123 r5 typeset narrative). The rest of the bank stays addressable by ID.
- Story Carousel cache: recheck an initially missing master after acquiring the existing raster lock, then retain that lock through cache insertion. Concurrent card/region views reuse the completed master; a hot master remains available during another cold render. Preserve source checks, cache key/LRU/byte budget, native process behavior and raster parity; a deterministic child-stub regression reproduces the duplicate work before the fix. This source change does not establish the cause of live timeouts or claim a host performance improvement.

- Story Carousel guide journal: retain the exact requested topic and section on existing carousel-linked guide reads and expose them through the ordinary journal. Keep older events compatible and pre-create, unlinked guide reads read-only; no new events, tables or revisions.

- Publication status: preserve an unknown dispatched outcome and its error in the ordinary read-only snapshot, including after false-identity withdrawal. Report confirmed delivery, unknown outcome and refusal counts separately for mixed destinations; do not turn uncertainty into a no-delivery claim or create cursors/provider effects.

- VK local receipt correction: an owner can withdraw a contradicted legacy scheduled identity using a fresh exact native reference and positive prior same-owner publication evidence. Preserve dispatched intent, original checkpoint and false observation as audit; invalidate only false private handles, leave old facts/refs intact, and block all re-admission or mutation through the withdrawn identity. No provider call or no-effect claim; live correction remains separately verified.

- Story Carousel authoring: preserve author words/intention, sourced facts/quotes, hypotheses and a complete story in the existing versioned brief before storyboard. Clarify full-brief replacement on revise; replace empty labels, visible-image paraphrases and literal swipe instructions with narrative and visual guidance. Prioritize Q01/Q07/Q04 and reference/beauty review in render hints; include an exact document-scope SVG text-node count in the existing observation, without per-card/font-size claims, new schema or an aesthetic gate. Focused regressions verify persistence and delivery, not creative acceptance.

- VK scheduled recovery: treat explicit add-post error 214 as a terminal access refusal, retain its fixed redacted diagnostic, and adopt a queued post only from unique ordered saved photo IDs plus frozen text/time. Remove newest-ID guessing; copied-photo binding still trusts a known response ID and same-guid recovery remains available. This prevents an older same-time post from becoming a false receipt for new media; existing erroneous receipts remain audit evidence pending separately reviewed correction.

- Story Carousel guide: remove the default F8 typesetting instruction for body text, captions and long copy. Component generation includes explanatory mini-paragraphs; typesetting remains a targeted alternative with exact text and readability checks. Add an MCP guide regression; no renderer, storage or publication changes.

- VK carousel publication: default the existing native `carousel` mode when a new post's complete ordered image list matches one verified export owned by the caller. Freeze the choice in the existing plan, preserve explicit values and known modes through publication edits/rescheduling, and leave ordinary, partial, reordered or mixed media unchanged. No new `wall.edit` parameter, public mode value or worker change; native UI acceptance remains separate.

- Story Carousel render guidance: include the required carousel ID and numeric revision from `get(scope:story)`, with one complete JSON example in s09 and a pointer from the short instruction. Render does not require a top-level request key; the MCP schema is unchanged.

- CI: pull requests that change only `docs/llm/**` and/or `CHANGELOG.md` run the fast `Story Carousel guide` check (guide/review-delivery/skill tests, ~1–2 min) instead of the full verification; pushes to main and any PR touching code still run the full suite.

- Story Carousel cover (owner, November 8): the first card must invite swiping — e.g. the next card's inscription or object peeking from the right edge, a word split by the seam, or another motivator.

- Story Carousel brand presence and attribution (owner, November 8): «Полюбить Калининград» is a mandatory storytelling element of every story — at least once, as a background word/inscription in the canvas or unobtrusively on the CTA (K18, s08). Each complete inscription reads on one card or two adjacent cards; purposeful repetitions remain allowed. Compact photo-author/source credits may stay on the card; full attribution and license information belongs in the post caption. No count limit, fixed font-size quota or automatic gate.

- Story Carousel public text: name the exhibition/event on the first card immediately after the hook; omit AI-design commentary from post captions and mark documentary reconstruction on the card. Replace service phrases and promises of continuation with a complete account of known facts and missing information; label hypotheses, state their author or basis and distinguish them from established facts.

- Story Carousel typography: apply the owner's November 8 clarification—keep the same lettering manner for the same roles within one story, distinguish headings, accents, narrative, quotes and other roles purposefully, and allow a new story its own character. Update the existing composition, typography, style, review and step guidance without a style quota or runtime gate.

- Story Carousel review: return the first five questions in the source-authored view order and expose every question through the existing guide section:"question:ID" read. Preserve legacy heading prefixes; keep K17 advisory, without a reference-count quota or a blanket background-effect ban.
- Story Carousel brand readability: prefer the complete «Полюбить Калининград» name in one card; a single inscription may span at most two adjacent cards, checked during sequential viewing. This does not limit purposeful repetitions or add an automatic publication gate.

- Story Carousel guide: reconcile the November 8 creative feedback across the existing steps and canonical scope. Preserve explanatory mini-paragraphs, strong varied generated lettering, meaningful image continuity and quiet backgrounds or shared scenes over 2/3/4 cards. Remove universal seam/background/brand quotas and the automatic body-font default; retain documentary originals and F1/alpha. Match every final card to an opened reference with direct source links. Record native VK/S03 evidence separately from rejected creative acceptance; O34/O36 and performance remain open.

- Carousel export diagnostics: record one bounded wall/calling-thread CPU phase summary after a newly committed export releases its writer, including cache reuse and existing aggregate byte counts. Immediate/late replays, errors, pixels, receipts and the MCP contract are unchanged; this enables diagnosis of the observed slow export without claiming a performance fix.

- Carousel raster isolation: run resvg in one child process per raster with the same interpreter, fonts, dimensions and alpha, preventing its native GIL hold from stopping the API loop. Preserve the previous one-raster-per-process concurrency, existing master/export caches and domain errors; bound the child to 300 seconds and PNG reads to the RGBA size plus encoding overhead. A native GIL regression distinguishes the old path; this does not claim faster rendering or resolve the separate host-pressure incident.

- Asset metadata lookup: add one nonunique owner/hash index for existing original-source and verified-image deduplication queries, avoiding unrelated wide BLOB-row scans without changing ownership, bytes, ordering or quota rules. A real Store VM-work regression distinguishes the old scan; the bounded payload trial preserves exact retained assets and image results. Add best-effort maintenance and saved-asset phase timings only after writer release to locate the remaining live latency; no retries, timeouts, schema-version bump or claim that the production subphase is already proven.

- Worker maintenance: deduplicate owned saved-carousel references before the original-image retention join, avoiding assets × immutable-revisions work while preserving every existing hold and the atomic cleanup transaction. Share the existing successful cleanup deadline across worker lanes on the same Store. Real Store VM-work and lane/failure regressions fail before the fix and pass after it; no new schema, index, timeout or retry. The measured live maintenance writer still requires post-rollout verification.
- Private publish previews: let an authorized cancellation of a completed, never-dispatched preview finish locally, advance its publication revision once and consume its pending approval decisions. Preserve frozen history, assets, request-key replay and ordinary native item-ref cancellation. Return «Приватный предпросмотр отменён. Публикации не было.» without claiming a native deletion; real Store regressions cover restart, approval races and current cancel rights.

- Saved carousel fragments: verify/encode the immutable PNG before taking SQLite's writer. Retain final actor/revision checks and atomic asset/journal persistence. A real Store barrier regression exposes blocked independent read admission before the fix, passes after it, and verifies that revocation during image processing leaves neither saved bytes nor a render journal.
- SQLite diagnosis: log writer holds of at least one second after connection release, with monotonic duration and safe process/thread/source location only. Preserve existing acquisition, commit/rollback and exception behavior; a failing diagnostic handler cannot turn a committed write into failure or mask the original error. No retry, timeout or schema changes; the separate historical lock owner remains unproven.

- Status: honor `wait_final` early return for already complete operations and operations that complete during the bounded wait. Initialize the completion conjunction correctly instead of waiting out the entire deadline. Real Store/API regressions preserve pending snapshots, mixed-ID reads, the single-ID wait contract, read-only publication summaries and exactly-once provider effects; no wait limits, retries or receipt schemas change.

- Worker native reads: prepare and verify downloaded images before taking SQLite's writer, so unrelated carousel renders can persist their journal during image processing. Preserve current actor/binding/grant checks, the worker fence and atomic read completion; source caches keep only prepared dimensions alongside original bytes. A real Store worker/render regression fails before the change and passes after it, with revocation during verification covered. Record safe preparation duration/count diagnostics without adding retries, timeouts or states. Historical live lock ownership remains unproven; deployment and live verification are separate.

- Asset reads: remove global cleanup's SQLite writer acquisition after observed carousel `SQLITE_BUSY` failures. Select owned bytes and expiry eligibility atomically, sharing the existing operation/carousel/export holds with physical cleanup and carousel original selection. Expired cache copies cannot shadow durable alpha sources; expired unheld bytes remain unavailable while the existing worker owns deletion. Real SQLite regressions cover writer contention, concurrent cleanup and duplicate originals. ACL, integrity and journal checks remain unchanged; no new retries or states.

- Story Carousel: preserve the November 8 owner correction across the canonical scope and coverage: use the relevant historical photo on cards, keep whole-card cleanliness and visual strength explicit, and continue already authorized postponed VK variants after the prior pause was lifted. Guidance selects media and style deliberately, without importing every search result or imposing a replacement default style. Reconcile the deployed K15/K16 review questions with Q23/Q28; avoid unnecessary repeated source brands when primary visual evidence is available, while retaining required attribution.

- Story Carousel guide: turn owner feedback on a dirty, low-contrast result into concrete palette and visual-review guidance. Compare actual reference images, cover and strip at the same display size; judge the whole card (background, composition, typography, photos, textures and visual noise), not merely clean source images. Remove interfering layers and muddy styling without suppressing documentary archive images or deliberate material choices. No runtime gate or universal style is added.

- Story Carousel: keep component pages focused on their images, placements and pagination instead of repeating the full story and journal. Align generation guidance with the author's visual intent: lettering manners follow their roles, generated dates/numbers require an exact visual check, and repeated defects call for a targeted change within the task's budget rather than an automatic reduction of the design.

- Story Carousel guide: preserve the author's intended question in the existing brief, finish and compare distinct requested variants, and reuse the final visual review for unchanged cards. Keep private export separate from authorized publication. Clarify client-declared host-file inputs and the existing programmatic byte-import fallback without fabricated file handles.

- Story Carousel components: return real MCP ImageContent and small indexed metadata, five thumbnails per page (up to eight). Affine image placements and SVG absolute/percent units resolve to canvas coordinates; unsupported geometry reports local placements and bounds_unavailable while retaining previews. Existing journal and asset access checks remain in use.
- Story Carousel: preserve original raster bytes in resvg, including scaled `use` instances and `preserveAspectRatio="none"/"slice"`; remove the lossy raster downsampling and second cache after pixel regressions exposed lost detail.
- Story Carousel: reuse the full rendered canvas per owner, SVG and layer filter (process LRU, 12 canvases / 128 MiB PNG). Card, region, half-scale master and export crop the cached render. Source availability is checked before every hit; selected-source hashes prevent stale alpha/derivative results. No new persistent state.

- Log SQLite error code/name and the known MCP tool when the existing store_unavailable handler catches a storage failure. Preserve its response and recovery semantics; never log request payloads, SQL, URLs, keys, tokens or exception text. This restores diagnostics for an observed carousel render failure without claiming its cause is fixed.

- Story Carousel C3: fallback from SVG Repo HTTP 429 to Iconify style-scoped search, raw SVG and icon-set license metadata without losing the disk cache or SVG sanitizer. Rank private visual references by Russian/English token overlap and include `matched:false` catalog alternatives instead of empty results. Mocked-network regressions; no new dependency, database or publisher.

- Story Carousel model guide `docs/llm/carousel/` (00–99): engineered process, storytelling roles/arcs/hooks, canvas numbers, 24 seam bridges, type scale and pairs, palette procedure, generation prompt templates (segment backgrounds, object on zone colour, lettering), verified SVG montage recipes (masks, cutouts, bbox stripes, scrim, grading, background word, thread), variation axes, infographics, review passes with tagged question bank. Integrates the ChatGPT research (C01–C16, Q/V/R 80 questions, 12 palettes, variation study, E01–E23 observations) that had not reached runtime. Served by `get(scope:guide)` (separate PR).
- Story Carousel: log timed render and linked reference/library reads plus first use of imported assets in the existing scoped operation ledger; expose up to 50 journal events without recording prompts or secrets. VK publish accepts `vk.primary_attachments_mode=carousel` and forwards it to native `wall.post` including frozen scheduled replay. No new tables, states, or deployment. Rendering an older revision keeps that revision in the journal.
- Story Carousel: restore the complete owner scope in the existing canonical feature and coverage audit (37 channel requirements plus five session decisions). Preserve original creative requirements, the author's intent, finished alternatives, exact publication/edit permission output and current E2E pause; distinguish source tests, deployed capability, observed results and owner acceptance. Keep the five-command architecture without reinstating unnecessary Review/Selection state.

- Story Carousel: retain same-owner PNG/WEBP source dependencies of every saved SVG revision during normal asset cleanup, so alpha cutouts and lettering do not silently revert to white derivatives. A 15-day cleanup regression re-renders and re-exports an older revision while unrelated and foreign originals are reclaimed.
- Story Carousel context fragments: refuse a filtered SVG that loses a required local reference instead of returning a silently empty image; handle root-only/root-hidden selection explicitly. Encode fully opaque exact crops as pixel-identical RGB PNG so allowed 2560×2560 fragments fit the existing save/import limit. Existing ACL and full-scene export behavior are preserved.

- Story Carousel A2: render exact 1:1 PNG regions up to 2560 px, include or omit SVG-id layers without new revisions, and optionally store the crop as a private existing asset. Record render parameters in the existing carousel journal; guide dot through the F1 background-fragment generation cycle.

- Story Carousel: log timed render and linked reference/library reads plus first use of imported assets in the existing scoped operation ledger; expose up to 50 journal events without recording prompts or secrets. VK publish accepts `vk.primary_attachments_mode=carousel` and forwards it to native `wall.post` including frozen scheduled replay. No new tables, states, or deployment.

- Story Carousel P0: render same-principal private PNG/WEBP alpha originals as EXIF-free RGBA PNG over the SVG background, including across card seams; leave the existing white-backed publication derivative unchanged.

- Story Carousel: owner-only local-first SVG Repo icon lookup through the existing MCP get tool; eight-item PNG contact sheet at 150/28 px, per-icon source/license, cleaned inline SVG and disk sidecar cache. Network-mocked MCP/security tests; no new database, gate, publishing path or browser. Deployment and visual acceptance remain separate.

- Story Carousel: replace CairoSVG with resvg for true kerning, ship eight licensed Cyrillic OFL fonts (Oswald, Unbounded, Montserrat, PT Serif), accept safe standard SVG effects/styles while banning external resources; prefer direct host-supplied file import for dot. No new state/retry/publisher. No merge/deploy or native VK test.


- Add the owner-authorized private Story Carousel MVP: five MCP commands over SVG revisions, actual image/region previews, exact-revision ordered media export and the existing operation ledger. Add an owner-bound local visual reference bank with real Slack images, original-pixel crops and optional `reference_use` notes for concrete SVG improvements; keep private images out of Git. Preserve dot-owned generation, existing import/alpha limits, private effects and the existing E2E. Focused source checks and the three-photo/seven-card private prototype pass; public rollout, the revised VK-only postponed display test and owner visual acceptance remain pending.

- Publication permission: return a complete request from frozen publish previews through normal status; prepare private edit previews without moving the publication head and return ready execute arguments bound to the existing preview operation. Reject a changed edit payload before dispatch and preserve the exact approved publish footer/entities/media/options after current access/time checks. Keep ordinary authorized execution unchanged. Distinguish technical tool unavailability from permission/content refusals in the skill; mark carousel's public icon lookup as an open-world read while keeping preparation non-publishing.

- Story Carousel: record linked single-icon reads with the chosen `icon_id` in the existing private journal; expose older events through `get(scope:journal,offset)` and `next_offset`, keeping the 50-event page limit and 10-event story summary. Link the three later owner clarifications (background-aware lettering, expressive freedom and bounded guide stages) in the existing coverage matrix and canonical feature.

- Centre MAX native Copy captions before strict hit testing so an in-viewport caption hidden by the composer can be read without changing native identity guards.

- MAX exact channel reads reuse the same correlated native history identity as feed refs, so a freshly issued ref does not require an unrelated public-handle Copy URL binding.

- MAX native album reads reveal the attachment container before checking real provider media references, so a long visible caption cannot leave the photo grid offscreen until the read deadline.

- MAX completes editor focus and the native document selectionchange event before rich keyboard actions; failed link-dialog assertions retain content-free phase and selection evidence.

- MAX keeps dispatched attempts in automatic read-only observation across the original mutation deadline, using existing worker backoff; temporary readback failures no longer require consumer reconciliation or permit another Send.

- MAX exact photo reads wait for attachment readiness through the existing native candidate reader; remove the premature Copy Link that mistook lazy image hydration for a changed row.
- Publish-scoped services may observe only their own frozen dispatched MAX publish through the existing reconcile command, preserving principal/binding guards and forbidding reference replacement or lifecycle effects.

- MAX immediate publishing removes a duplicate intermediate account/candidate confirmation pass while preserving the trusted single Send, durable native reference and final fresh native read after account validation.

- MAX native Copy takes its stable row snapshot after the existing scroll reveals lazy attachments, retaining exact native identity and content checks.

- Preserve original observation-only recovery for dispatched MAX terminal refusals after the lifecycle state change; the same attempt stays fenced against another provider effect.

- MAX cancellation retains causal removal and one fresh native absence read; removes the duplicate verification pass that exhausted a live command after its single Delete.

- Fix Prussia Online DjVu source ingestion returning HTTP 406: IIS serves `image/x.djvu` and rejects an Accept header limited to `image/vnd.djvu`. Advertise both MIME variants while retaining exact owner/topic permissions, pinned HTTPS, original SHA integrity and existing private Telegram DOCUMENT delivery. Live provider readback remains required.


- MAX rich composer refusals log only bounded lengths and the first differing entity span before teardown; preserve validation and omit text, URLs, DOM and session data.

- MAX reads expose observed attachment count/order through existing scoped item media positions, without downloads, public CDN URLs or fabricated byte evidence.

- MAX test-group native cancellation: match the observed confirmation heading with its question mark; retain the single guarded deletion and native removal receipt.

- MAX: accept existing native-only media evidence in the public receipt schema so successful photo publication/scheduling status remains readable without media downloads.

- MAX: remove profile-wide uncertain-marker blocking; preserve browser ownership and durable at-most-once dispatch. Lost receipts use existing bounded observation instead of ending early from a stale ID; independent commands keep moving without manual unlock.

- MAX: accept signed CDN URL rotation across native queue readbacks while retaining native intent and attachment-count checks.
- Support the installed ChatGPT Vibe Publish owner's cached `media_store.put` tool schema for one trusted Prussia Online PDF/DjVu DOCUMENT URL with empty caption and mandatory `origin.sha256`, through the existing owner-only, exact-topic `put_url` importer. Reject other URLs/nonowners/mixed media, preserve origin provenance and original keyed native receipt. No new tool, service, token exposure, transport or queue; verified Telegram delivery still required for acceptance.


- MAX normal feed and publication readback retain native identity and attachment references without post-dispatch downloads or transcoded-photo hash comparison.

- MAX original-attempt observation uses frozen media metadata after input expiry and the existing 90-second recovery budget; an old checkpoint ID cannot synthesize fresh native success or skip finalization.

- MAX preflight preserves precise failures and routes temporary UI failures to the existing worker retry horizon; lane errors retain bounded phase/reason diagnostics.

- Add private owner-only VibePublish `media_store.put_url` for exact PDF/DjVu originals from allowlisted public Prussia Online HTTPS paths. It stages through the existing authenticated binary asset validator and original private Telegram DOCUMENT ledger, with host/DNS pinning, 128 MiB byte limits, MIME/header checks, exact binding checks, stable keyed replay and optional SHA-256; no generated server token-reading script, no new worker/queue, no change to existing `put` URL denial. Source tests and production acceptance are separate.


- Fix private Telegram RKB PDF/DjVu archive uploads over 40 MB: derive the existing worker execution timeout from verified DOCUMENT byte sizes (90–600 seconds) instead of applying 90 seconds to a 63.9-MB source PDF, which repeatedly cancelled before dispatch. Preserve the same accepted operation/key, native verification, public publication limits and existing retry path. Distinguishing RED/GREEN test and live acceptance tracked separately.

- Street Story ordered comic batch: one existing VibePublish `tune` command with 2–8 source assets and per-position formats yields 2–8 bound candidate receipts in one Luna Codex thread/turn. Preserve singleton tune selection, native PNG/SHA receipts, dispatch idempotency and unknown-outcome reconciliation; no new queue, service, social publication effect or batch-selection claim. Code and offline tests; live quality and deployment pending Opus review.

- Add optional `size:"full"` to the existing authenticated `vibepublish_asset_preview` MCP tool for dot-owned colourization: return original ImageContent up to 2 MiB/2560 px, otherwise a metadata-free quality-92 JPEG with explicit `reencoded` metadata. Return the same bounded full bytes in `structuredContent.full_data_url` for clients missing image blocks; keep the first text block parseable JSON and put the preview size:"full" hint into a second TextContent. Preserve byte-identical default ≤768 px WebP and structured preview URL for Wonderful Lections; include original dimensions in preview metadata and exact VK item media; no new download route, storage or publisher mutation. Pending reviewer rollout and live acceptance.

- Exact VK item reads (published/postponed) hydrate photo bytes through the existing private download-to-asset pipeline, with safe bounded VK HTTPS retrieval and nonfatal media warnings. Native queue/feed reads remain metadata-only; missing postponed IDs return no item (not a neighbor) and edits refuse with `remote_item_missing`. Exact-read photos use the existing one-hour single-copy `download_cache` instead of 14-day orphan retention; preserved original attachments and CAS remain independent of downloaded pixels. Document dot-owned colourization using full-resolution MCP/HTTP assets, not VibePublish visual generation. Code/tests only; no deploy or live VK writes.

- VK hashtag editorial guidance: use the existing MCP skill/get_started for optional 0–3 contextual VK tags and dot's native-queue review; emit one nonblocking note in the existing VK publish/preview/edit receipt message when no `#` occurs. Record owner policy and resolved VK carousel rollout evidence; no tag schema, scheduler or classifier.

- PR #115 fragility: exact-ID VK readback text/schedule normalization now warns without leaving a permanent unknown effect; missing source bytes report `asset_expired` distinctly from corruption, while unfinished media-store transfers are protected from TTL cleanup. VK feeds retain opaque unsupported attachments and reject unsafe `wall.edit` before upload; dot uploads compact JPEG before the 300-second fresh read. Preserve WL exact download-cache byte/evidence SHA equality with a regression test; rollout runbook requires offline VACUUM. No live provider writes.
- VK colourization in-place: permit fresh-read published/postponed wall edits with ordered new photos plus exact original native attachments, without downloading or reuploading the originals. Text-only managed edits no longer depend on retained old asset bytes; support bound VK wall permalinks, preserve native CAS and 60-second scheduling guard. Reuse the worker's cleanup cycle for completed media and 14-day orphan retention, protecting waiting VK linked Stories, unresolved effects and media-store's one-hour download cache. Apply the owner-approved three-day terminal policy to never-dispatched public operations (including text-only retry/supersede intents) and failed/unknown effect bytes; protect unapproved preview media for up to three days; after 14 days remove expired visual candidate/origin/feedback metadata together with binaries while preserving visual jobs and emoji catalogs. Telegram/MAX native caption-only edits and reschedules reuse observed media without old bytes, explicit empty media edits are refused. Prevent PDF/DjVu media-store put from extending an existing one-hour `download_cache` TTL; preserve media-bank facts/search and Wonderful Lections preview/GET. Add read-only SQLite retention dry-run and approval-only VACUUM command. Offline checks only, pending Opus review, rollout and live acceptance.

- Telegram media captions with the automatic navigation footer: stop rejecting a Premium-eligible MTProto user post at admission's universal 1024 limit. Keep 1024 for bots/non-Premium, use live sender `get_me().premium` plus Telegram `help.getAppConfig` to validate a user-specific higher bound before media upload/send, refuse unknown capability, recheck before execute, and preserve readback after subscription changes. Add full-footer, image, boundary, preview and native queue regressions. Code only; no deployment, live Premium proof or original scheduled post.
- MAX zero-effect recovery: reject malformed/false `NoEffectProof` as a terminal nontransient refusal without clearing the durable dispatch marker, releasing quarantine or fabricating a publication. Align the existing MAX browser regressions with the fixed-horizon automatic retry contract while preserving no-duplicate-write, revoked-binding and verified-TG/VK invariants. Source and CI only; no provider writes.

- Select the owner-approved `VK_USER_TOKEN3` for the production VK worker and recovery installer after the replacement token 2 failed with a provider IP-binding error. Preserve the running server/worker code releases and other provider identities.

- Fix W5 regression in existing Telegram emoji catalog and destination discovery: requests without `surface` use the pre-existing post rights path, while explicit Story requests keep channel Story permissions. Add actual Telethon wire roundtrips for all four Story RPCs (21 total), restoring 32 emoji/SDK regression cases; focused offline test files pass without Telegram requests or deployment.

- W5 Telegram channel Stories (Done in code / Not confirmed by user): one photo or MP4 with optional caption, optional arbitrary HTTPS clickable URL via Telegram `MediaAreaUrl` (config-gated `stories_area_url_max`), and exact URL readback. Preserve the VK wall-only `story_link.item_ref` contract. Reuse existing channel rights/quota check, `random_id` recovery, Story ID/permalink, exact delete and independent worker outcome. Reject scheduling. Move Telegram requirements into canonical `stories.md`, delete duplicated page. Offline mocks only; no real Telegram send or deployment.
- VK story photos are sent as the compact JPEG wire copy: phone photos sanitized to PNG exceeded VK's 10 MB story limit and failed with `vk_story_media_invalid`.

- VK stories are now actually published: the story upload request passes `add_to_news=1`. Without it VK saved a story that never appeared in the community's stories while readback by ID still succeeded.

- Telegram photos are sent as the same compact JPEG wire copy as VK (Telegram rejects photos over 10 MB with `PhotoSaveFileInvalidError`); a file Telegram rejects is now a final `telegram_media_invalid` refusal instead of an endless automatic retry.

- W4 Telegram lost-response (D12): recover accepted publish/forward messages from the original durable `random_id` values with Telegram's native deduplication, then read their exact message IDs in history or scheduled queue. Share the base RPC diagnostics with the resilient reconnect path so FloodWait/SlowModeWait `retry_after_s` survives and the worker saves it alongside the attempt failure and respects it as minimum cooldown without scanning diagnostic events or retrying a started RPC. Add offline lost-response and cooldown regressions; no deployment or live sends.

- VK adapter W2 (§18.1, D8): remove CDN image fingerprint/proof reads and their hash gates; bind ordered exact-post photo IDs to frozen asset hashes, including community-copied photos. Save each photo receipt immediately, including scheduled posts, without access keys; reuse saved prefixes after crashes.

- VK upload/recovery (§18.1, D1/D4): five bounded photo-upload attempts on 5xx/429/transient network or malformed response, each with a fresh upload server, 1/2/3/4 s backoff; never retry 403 or rejected URLs. Scheduled lost-ID recovery uses the complete queue's text/time/count match (newest numeric post ID), otherwise repeats wall.post with the original guid; no artificial 60-minute limit.

- VK readback/queue (D7/D8): one scheduled-post parser; unrelated poll/link/article attachments do not block a target read or undermine pagination completeness; stop exact reads when the ID is found and require complete scans only for absence. Known post ID is success even when transient readback fails (one warning, no second POST); preserve exact target checks, use vk.com published permalinks and no scheduled public permalink. Replace outdated CDN-proof and photo-budget requirements with the owner-approved trust boundary.
- Align the 23 targeted W1 reliability regressions with the fixed-horizon automatic worker policy. Preserve one native send per frozen attempt and restore the localized `needs_auth` refusal in the cursor-free per-network summary; focused offline tests pass (23/23). No deployment or live publication.

- Simplify Worker W1 publishing reliability (D2–D6): remove connection-wide
  outcome quarantine, redundant VK known-effect proofs and separate VK/media-store
  retry schedulers. Keep one fixed-budget retry policy; isolate Telegram, VK and
  MAX preflight faults and start each prepared delivery without an all-target wait;
  bound lane wait and provider observation; recognize
  checkpointed native IDs without manual review or duplicate sends; trust only
  adapter-supplied native URLs and use an explicit transient-code list with fixed
  backoff rather than parsing historical event bodies. Add fake transport failure-injection tests. No live acceptance or deploy in this change.
- W3: replay keyed HTTPS-image publication before URL fetch, harmonize the 20 MiB source/derivative/native image limit (sanitized PNG if it fits, otherwise JPEG quality 92, with white alpha compositing), and give publication status a cursor-free per-network summary plus a bounded all-network wait. Shorten the normal agent recipe; preserve explicit detailed event cursors and independent provider outcomes.

- Allow 20 minutes for the complete verification CI job, including locked/offline dependency and browser setup. The 19 October full Python 3.13 suite took 13 minutes; Python 3.12 hit the previous 15-minute whole-job limit. Keep every check and all product timeouts unchanged.

- Accept explicitly pinned legacy illustration origin-v1 document evidence for exact-entry reads, retaining current origin SHA checks and actual downloaded-byte validation. Keep historical metadata, source/display/provider hash roles, and native verification distinct; no grants are implied.

- Add exact-entry read-only legacy media grants with immutable source and authority proofs, current grant fences through replay/worker/cache, and actual-byte SHA validation. List/search and publication ownership remain unchanged; schema 11 requires a separately coordinated server+worker release and compatible fail-closed rollback.

- Keep the production worker independent of API stop/restart: use soft
  Wants/After ordering instead of Requires, and reject hard coupling in the
  canonical installer. Source preparation alone does not change live units.

- Honor optional media-store `get` request keys with atomic, principal-scoped
  durable read replay across lost responses and restarts. Reject intent conflicts
  and revoked bindings; preserve original terminal/expired-asset receipts and
  unchanged fresh-read behavior for clients without a key. No ACL grants, new
  queue or provider retry policy changes.

- Add a release-lineage guard for production deploys: the candidate must be in `origin/main` and contain every running release (INC-2026-10-18).
- Authorize dedicated local non-owner media-store principals only for explicit
  per-binding Telegram topic grants, with target-scoped put/list/get/search,
  cached-document readback checks and revocation fencing. Preserve interactive
  OAuth and public-publishing authority; add no new server or gateway.

- Reuse the existing bounded observation reconciliation to recover a standalone Original renderer failure from its saved dispatched executor, without regenerating or publishing. Preserve the original failure, immutable inputs and all ownership/selection guards; allow exact-operation worker claims without unrelated maintenance.

- Allow standalone artistic visuals in original generated aspect through the existing executor/compositor, without adding a text panel or forcing a publication aspect. Keep inline surface constraints and explicit source-frame mode; require separate actual-image review.

- Add explicit standalone source-frame composition through the existing SVG renderer, preserving original aspect/pixels or requiring already cropped 4:5/9:16 input without padding, with caller/model-selected text placement and normal private-asset lineage/selection guards. Apply EXIF orientation to separate sanitized image derivatives while retaining original bytes. No generation or publication is implied.

- Shorten the automatic MAX current-channel footer label to `Max`, preserving URLs, cross-network labels, order and separators. Telegram keeps `Подписаться`; existing provider posts and frozen queued plans are not rewritten.

- Support explicit destination-scoped publication edits with immutable sibling evidence, desired/applied revision status and provider CAS; require exact revision and request key, reject uncertain selected targets, and preserve the all-target convergence path.

- Permit a fresh exact provider-read item ref to replace one image/video on a verified same-principal managed Telegram message in place. Keep the original publication and immutable operation history, project untouched target receipts/proofs without copied attempts, and retain binding/epoch checks, native CAS, exact readback and no-repeat protection. Expose each target's last verified applied revision, common desired revision and synchronization status; older successful siblings stay visibly outdated and keep the aggregate partial. Generic external media adoption remains gated.

- Extend the existing bounded provider ledger with sanitized VK upload host, wire bytes, framing, response identifiers and timing, plus direct URL-rejection reasons and fixed API error categories. Preserve secret redaction, the existing message/event caps and all effect/retry safeguards; retain the verified cargo carousel incident evidence.

- Reuse authoritative VK saved-photo receipts without the added photos.getById permission prerequisite. Retain fresh CAS and mandatory ordered post-readback fingerprints, dimensions and target-owner checks, including VK photo ID reassignment; missing or changed media cannot be reported verified.

- Resume proof-bound VK photo staging prefixes on an existing authorized retry/restart or a separately authorized later edit of the same publication. Verify exact native photos before uploading only a missing suffix, retain fresh native CAS/effect guards, and preserve terminal receipts and spent recovery keys. Complete checkpoints need no repeated uploads; invalid matching proofs fail closed.

- Resolve a strictly proven VK video allocation-only URL-validation failure through explicit reconciliation, preserving the allocated video and historical dispatch while releasing only its validated connection quarantine. Keep unknown uploads/wall effects blocked, and preserve the independent carousel edit's frozen CAS and one-time recovery.

- Give VK multi-photo post publish/edit a bounded asset-count-aware execution budget and matching admission/recovery deadline. Keep single-photo/default timing, HTTP timeouts, retry limits, fencing and native no-repeat checks unchanged.

- Reduce VK photo upload bytes with smaller-only same-dimension JPEG wire derivatives and bounded pre-save retries for explicit upload HTTP 502/503/504. Preserve immutable assets, native CAS and no-repeat guards for saves/public effects. Allow explicit fresh-read baseline refresh after a terminal never-dispatched VK HTTP upload failure, retaining the original terminal receipt.

- Add explicit owner-only local baseline refresh for a never-dispatched tracked VK edit conflict, using a fresh same-post item ref through reconcile. Preserve immutable failed intent and require a separate edit with normal native CAS; no provider effect or blind retry during refresh.

- Record bounded, correlated TG/VK/MAX provider call phases, duration, safe error/status/cooldown metadata and readback summaries in the existing durable progress ledger. Preserve original failures before unknown-outcome conversion, exclude payloads/secrets, and keep all retry/dispatch safeguards unchanged.

- Preserve sanitized VK non-200 HTTP status and static API/media-upload phase in durable failure diagnostics, without URLs, response bodies, credentials or changed retry behavior.

- Add bounded MP4 workspace ingress and native Telegram video, VK wall video and VK video Stories, with preserved rotation, exact provider identities and fail-closed uncertain upload handling.

- Add explicit durable VK wall-to-linked-Story continuation: frozen approved image, exact original parent receipt, existing community Long Poll, bounded missed-event readback, transactional deduplication, child status and no resend after uncertain save. No mobile dependency or automatic credential/event-setting changes.

- Add scoped optional wall-post links to immediate VK photo Stories through the existing publish tool. Freeze source identity/binding epoch, label and image; verify source before upload and exact Story link/photo on readback. Recover known Story identities by observation only, preserving no-repeat protection for ambiguous saves. No scheduling, callback, credential or destination-setting changes; linked-Story live acceptance remains pending.

- Separate exact observed VK effects with unresolved media checks from unknown dispatch, retaining visible review warnings and no-resend protection while releasing only validated connection quarantine. Add explicit atomic content supersession for never-dispatched failed destinations with linked replacement intent and unchanged successful siblings. Expose the existing owner-only additive edit grant through an authenticated, exact-own-alias MCP command with binding/routing CAS, idempotency and audit; no implicit rights, scope or credential changes.

- Add bounded authenticated workspace image import through the existing visual MCP tool: durable begin/chunk/finish/status/abort, source hash and offset checks, private principal/epoch-scoped staging, safe request-key replay, expiration and staging caps. Reuse existing image sanitization and asset admission without public hosting, chat relay, regeneration or publication. Keep the 512 KiB MCP body limit and add transport and restart/privacy regressions.

- Give MAX visible-account navigation, Settings and phone readiness one decreasing configured budget instead of independent 10/30-second ceilings. Preserve exact account matching, existing selectors and the original preflight/operation deadline; retain bounded subphase diagnostics. Cover delayed authenticated cold/warm readiness and fail-closed login, duplicate-control and wrong-account cases.

- Preserve bounded MAX preflight stage/reason diagnostics without raw provider state or changed dispatch behavior. Permit publish-scoped clients to retry only their own original, proven never-dispatched publication through the existing recovery command; preserve frozen intent and reject management/unknown-effect/binding-drift cases. A recovery request key now admits at most once, including after a second terminal failure.

- Resolve the observed MAX public-channel landing after its exact visible controls are ready, validating the public handle and provider-supplied Web/deep links instead of assuming subscriber text. Reject HTTP errors and unrelated prior chats; retain native destination, title, account and publish-rights checks. Add delayed-render and real-browser landing regressions.

- Begin every existing automatic network footer with a semantic «Подписаться» link to the current verified destination, followed by its established cross-links. Upgrade existing navigation in one line without duplicate URLs, preserve native VK/unlisted eventsbot footer ownership, and fail visibly when the current public URL is unavailable. Cover Telegram/MAX ordering, UTF-16, idempotency, media limits and unchanged VK behavior.

- Route owner destination-resolution operations to their explicit provider connection in split production workers. MAX resolution no longer falls through to the ordinary Telegram/VK lane before its native adapter is available; preserve existing publication/read routing and ignore injected connection fields on unrelated actions.

- Add owner-only exact public MAX channel resolution through the authenticated native worker, with visible identity/publish-authority checks, stable routing and private atomic target registration. New explicitly verified channel bindings support immediate publish without changing existing channel policies; unresolved navigation fails closed. Add least-privilege CLI scope/right selection and scoped native destination IDs for integration identity checks. Live channel acceptance remains separate from offline tests.

- Harden MAX native scheduled-post preparation: observe the context menu, permit one identity-bound pre-effect reopen when it is absent, preserve phase/exception and primary crash diagnostics, and pin Playwright 1.63 for Chrome 153. Add full preparation, named-link/photo, calendar and no-post-arm-retry regression coverage; retain native media/readback and unknown-outcome protections.

- Fix public HTTPS URL patterns for MCP clients that apply whole-string regex matching. Semantic named links now pass connector validation for existing-publication edits; preserve the canonical closed schema and in-place Telegram photo/caption behavior, with URL compatibility and native edit/replay regression tests.

- Automatically add destination-specific cross-network navigation footers to new owner posts in three Kaliningrad Telegram channels and the MAX announcements channel. Resolve VK communities from active bindings, preserve Telegram/MAX semantic entities and idempotency, reject over-limit content, and leave native forwards/other destinations unchanged. Document the four routes and cover real planning with focused regressions.

- Fix actual production `DirectTargetTelegramAdapter.prepare` to use the same safe native Telegram edit CAS as the base adapter. A provider-read photo caption can now be edited in place without falsely treating downloaded media evidence as a remote revision; the remaining native ID/content-change checks remain strict. Add a regression test for the direct-target production adapter, not only its base class.

- Add sanitized Telegram edit CAS diagnostics naming only diverging native comparison fields; no message contents, IDs or media bytes are logged or returned. This distinguishes genuine remote edits from read/prepare projection defects without retrying a provider mutation.

- Correct Telegram photo-caption edit CAS after provider read hydration: compare native media identities, text and entities without treating downloaded-photo SHA evidence absent from exact message rechecks as an external edit. Preserve rejection for changed remote text/media; add regression tests for in-place caption edits with existing photos.

- Resolve exact existing Telegram post permalinks to provider-backed item snapshots for in-place caption/link edits without republishing or expanding destination rights; add deny-by-default tests for other channels and providers. Isolate MAX's single-owner browser profile into a retryable provider lane so a busy or unavailable MAX browser does not crash Telegram/VK publishing; retain native verification and original idempotency.

- Fix MAX Web channel composer auto-link detection: a displayed bare domain linked by MAX to the exact same HTTPS URL is ordinary text, while misleading labels, wrong URL schemes and authored rich links remain verified. Preserve strict native scheduled-publisher readback. Add browser-backed regression tests.

- Fix MCP image previews for tool clients that only expose structured results: include the same bounded sanitized WebP as a read-only `preview_data_url` beside the existing standard MCP image block. Validate byte-for-byte equivalence; no new asset exposure or publication side effect.

- Fix Telegram exact destination resolution when the regular publishing connection coexists with the dedicated knowledge-base MTProto connection: select the sole ordinary account while still rejecting genuinely ambiguous account topologies. Keep provider membership and publish-rights verification, binding idempotency and no-join behavior; add regression tests for both ordinary+knowledge-base and two ordinary accounts.

- Resolve historical id-less VK scheduled-publish quarantine without a replacement write: owner-only absence resolution accepts a bound `vk_prepared` checkpoint only for the original dispatched scheduled publish, exhausts the native postponed queue plus the complete published feed, and records `scheduled_intent_absent` with `native_id: null` only when both scopes prove no matching effect. Also keep recovery eligible after the initiating RPC deadline while the frozen native schedule still satisfies provider lead time, and repair the VK photo-copy regression test syntax so CI can collect the suite again.

- Describe bounded VK completion diagnostics in the public receipt schema so `status` remains schema-valid while the original TG+VK operation is automatically recovering.

- Keep the production worker alive through bounded local SQLite write-lock contention: retry only the pre-transaction `BEGIN IMMEDIATE` boundary and return to the worker loop on a transient claim lock. No provider effect is retried by this path.

- Fix Telegram+VK fan-out completion so a recoverable VK child no longer leaves
  an otherwise successful publication partial and owner-dependent. Pre-dispatch
  VK transport/provider failures re-admit only the same durable attempt with
  bounded backoff; scheduled post-dispatch recovery reads the complete postponed
  queue and may replay only the identical frozen `wall.post` under the same VK
  native `guid`. Successful Telegram siblings remain untouched, worker restarts
  preserve the operation, and ambiguous/non-idempotent cases still fail closed.

- Add explicit same-operation visual observation recovery for a terminal unknown
  whose original dispatched executor task later completed. Recheck actor/parent
  authority, revisions, worker fence, frozen source hashes and candidate CAS;
  inspect the saved execution reference once within a separate bounded read
  window, preserving generation deadlines and immutable inputs. Never resubmit,
  create another task, select automatically or publish during recovery.

- Keep a submitted Codex image turn observation pending across bounded early
  thread/read RPC rejections until its original deadline. Distinguish malformed
  protocol from closed RPC errors; preserve exact identity, interrupt fences,
  native artifact validation and no-resubmit guarantees.

- Preserve finished artwork's aspect ratio when no structured editorial copy is
  supplied, removing added top/bottom bars while keeping the full image and fact
  labels; deterministic recomposition uses the same renderer without inference.

- Preserve complete native artwork and side annotations in portrait composites
  using centered contain-fit and versioned geometry evidence. Add explicit
  revision/hash-fenced standalone recomposition from stored original art without
  another model call, changing an old selection, or publishing.

- Validate Codex task compatibility through the native handshake and effective
  thread profile before generation, with version output as optional diagnostics.
  Record bounded protocol failure codes without exposing private payloads;
  preserve `gpt-5.6-luna`, native artifact checks and unknown-outcome receipts.

- Add explicit same-operation visual dispatch reconciliation for an original
  Codex task whose locked fsynced receipt proves no generation turn was sent.
  Seal the terminal operation with revision/fence CAS and `retry_safe=true`;
  preserve its dispatched marker and receipt without any automatic resend.

- Add exact private PDF/DjVu DOCUMENT ingress/readback and an explicit independent Knowledge Base Telegram worker lane without replacing ordinary publishing credentials.

- Share a durable rolling 20-files/60s Telegram connection budget across publication
  and private media-store work, defer before upload without changing request keys,
  use stable Regional Knowledge resource identity without blocking image-SHA checks,
  and return origin on get.

- Make concurrent SQLite startup converge on WAL with a bounded retry for the
  journal-mode transition, avoiding a transient `database is locked` failure
  when several workers open or migrate the same ledger simultaneously.

- Keep Telegram basic-group native scheduling fail-closed by default and add an
  owner-only additive `basic_group_schedule` binding right. The trusted right is
  frozen into the attempt plan and revalidated immediately before provider
  mutation; unrelated groups and lifecycle actions retain existing gates.

- Add immutable optional cross-service origin metadata to private media-store
  entries so Regional Knowledge Base and other MCP services can bind Telegram
  media to stable service-owned resource references without changing binary
  identity, granting access, or introducing provider I/O into list/search.

- Hydrate owner-resolved Telegram bindings with lifecycle rights proven by read-only provider preflight instead of persisting publish-only bindings, so tracked posts can be edited/deleted without re-adding the destination.

- Treat exact VK `wall.getById` tombstones with `is_deleted=true` as provider-confirmed absence after `wall.delete`, so native repost deletion can reconcile without repeating the destructive call.
- Generalize owner exact destination resolution from the Telegram-only overlay to a durable provider-neutral lifecycle; add fail-closed VK URL/ID resolution with provider admin/write preflight, stable persisted aliases, idempotent re-resolution and revoked-binding protection.
- Add native VK community photo Stories through `surface=story` using `stories.getPhotoUploadServer` -> upload -> `stories.save` -> exact `stories.getById` readback, plus normal lifecycle deletion with readback.
- Derive live capability status from current-binding-epoch provider readback evidence instead of permanently reporting `needs_review` after a verified canary.
- Preserve Story namespace through core verification and `item_ref` lifecycle; keep ordinary VK wall post/repost invariants unchanged.

- Implement owner-only provider-verified Telegram group/invite resolution and ordinary member posting; never join groups or grant partner access.

- Treat VK wall-upload receipts with a positive server, valid hash, and empty `photo` as a transient upload-server response. Retry at most three times with a fresh upload server before `wall.post`; all other upload failures remain non-retried.
- Bind a single VK community-wall photo copy after exact post/slot/owner readback without requiring byte-identical provider media. The narrow compatibility gate keeps MIME equal, one image edge exact, and the other edge within 80–100% of the verified pre-copy rendition; multi-image posts keep strict ordered proof.
- Require the production worker's `PYTHONPATH` to point at the same immutable release source as `ExecStart` and `WorkingDirectory`, preventing adapters from silently importing an older installed package.

- Treat Telegram provider-inferred passive span entities (including hashtags,
  bot commands, email/phone/cashtag/bank-card detection and blockquotes) as
  observation-only metadata so exact-text publication readback and queue reads
  do not become `telegram_entity_needs_review`.

- Reconcile transient Codex app-server `interrupted` image turns by saved thread/turn identity, including cached failed receipts, without replaying generation; executor-owned interrupts remain terminal.
- Canonicalize the trusted top-level Codex home before secure imagegen skill/artifact
  traversal, so the DevCoveer `/home/dev/.codex` symlink resolves to its owner-private
  real directory without relaxing no-follow checks for nested paths.

- Recover the private Telegram media index after the DevCoveer crash, preserving
  native album identities and source captions; document retained recovery evidence
  and the restored Wonderful Lections private asset bridge.
- Let the owner list a bound private media topic by its exact thread URL without
  knowing a hidden routing alias, and preserve verified hashes across metadata-only
  thread reads when the ordered Telegram attachment identities remain unchanged.

- Resolve VK shared-post IDs using the explicit approved coowner wall mapping;
  preserve target validation for unproven, conflicting and scheduled identities.

- Allow explicit production provider selection for incremental Telegram/VK/MAX
  recovery while preserving exact connection validation and session ownership.

- Wire owner-selected existing Telegram credentials through explicit production
  worker key mappings and a locked, opt-in Telegram-only recovery topology.

- Restrict DevCoveer2 Telegram recovery to existing owner-designated credentials;
  remove the unsolicited login helper and require actual provider read acceptance.

### Clean-host verification compatibility — 2026-09-19

- Make MAX async browser fixtures/tests explicit for current pytest-asyncio strict
  mode and preserve the bound target URL in the semantic row-selector fixture.
- Allow verification to use an installed Google Chrome executable, and update
  stale MCP tool-count, database migration, and Telegram entity-normalization
  expectations to the current runtime contracts.

### Model-visible private asset preview — 2026-09-14

- Add a read-only `vibepublish_asset_preview` MCP tool that turns an authorized
  `vibepublish://assets/{asset_id}` source into a metadata-free WebP image block
  bounded to 768 px and 384 KiB without changing the original transfer URI.
- Bind preview metadata to both source and derivative SHA-256 values and retain
  the existing principal/tenant/revocation checks. ChatGPT delivery remains
  `Not confirmed by user` until the deployed connector is refreshed and tested.

### Private media-store reliability — 2026-09-14

- Add the owner-only Telegram media database as a separate non-public product
  plane with topic-scoped listing, global caption search, exact provider byte
  retrieval, durable Telegram DOCUMENT delivery and no connection-wide
  quarantine coupling. Local bytes are staging/cache only, never the durable store.

### Telegram production quarantine incident — 2026-09-14

- Restore the dedicated Telegram transport after observation-only recovery of the
  original message and a verified live image-document canary in topic 5; final
  status remains `Not confirmed by user` pending user-visible confirmation.
- Treat exact Telegram text/target/thread/media as delivery evidence and retain
  provider-normalized entities as observed data rather than quarantining an
  already completed send because Telegram rewrote entity metadata.
- Record that repair probes opened direct Telethon clients from the production
  session while the worker was active; future diagnostics must use VibePublish.
- Hold an OS process lease for the complete production worker lifetime and fail
  closed when a second conforming session owner starts.

### Fixed — metadata-only Telegram thread reads — 2026-09-14

- Telegram thread/topic listings now return attachment metadata without downloading
  historical provider bytes. Explicit published item reads retain provider-byte
  downloads and media-evidence hydration.

### Fixed — owner Telegram direct-link routing — 2026-09-12

- Owner direct routing now accepts private/public chat roots and normal Telegram
  message/forum-topic links without pre-registering the chat; no concrete numeric
  Telegram peer is special or hardcoded.
- Supported copied-message forms include both `<chat>/<message>` and Telegram's
  forum `<chat>/<topic>/<message>` / `?thread=<topic>` variants. The final provider
  message is authoritative for the actual topic instead of trusting URL text.
- Public usernames are resolved through the authenticated Telegram account to the
  real numeric peer before provider effects. Crash recovery uses the numeric peer
  already committed in the Telegram checkpoint, not a mutable username.
- Invalid commands are schema-checked before hidden route materialization. Invite,
  share and discussion-comment links are not silently reinterpreted as publication
  targets; multiple-account selection and partner explicit-binding boundaries stay
  unchanged.

### Fixed — generic owner Telegram topic links — 2026-09-12

- Corrected the Telegram P0 overfit where an owner `/c/<chat>/<topic>` link still
  required that exact chat to be pre-bound. The link now derives its numeric peer
  and topic per request; no concrete `-100…` peer is special.
- With one active Telegram connection the owner link is sufficient. With multiple
  Telegram connections an existing Telegram alias selects only the account
  connection; the pasted link still selects the actual chat/topic. Partner
  principals keep explicit destination-binding boundaries.
- Newly selected peers can be hydrated from authenticated dialogs after worker
  startup; the startup binding snapshot is a warm cache, not an allowlist.

### Fixed — Telegram P0 transport and public image ingress — 2026-09-12

- Added MTProto liveness/reconnect checks before Telegram RPCs, active-binding peer
  hydration without hard-coded access hashes, sanitized runtime diagnostics and a
  runtime-unhealthy capability state without retrying mutations after RPC start.
- Added bounded public-HTTPS image ingress with public-address DNS pinning,
  redirect/body/media limits and existing private image sanitization before normal
  immutable publish admission; same-byte source/derivative selection is canonical
  so repeated request keys remain stable.
- Added exact topic `/5` document publish/confirmation/readback regressions plus
  reconnect, entity-resolution, diagnostics, HTTPS rejection and idempotency tests.
  Python 3.12/3.13 Telegram P0 source gates are green; DevCoveer rollout/live
  provider acceptance remains separate and is `Not confirmed by user`.

### Telegram P0 acceptance integration — 2026-09-12

- Semantically integrate exact source `cee52feb` / transport `25d7207`: bound
  forum-topic text/photo/image-document transport, private download assets and
  observation-only recovery; preserve acceptance OAuth/HTTPS, MAX and basic-chat
  safety policy. No source-branch correction or Imagegen work.
- Add real SQLite checkpoint/worker-restart regressions for text/photo/document;
  align the acceptance megagroup test with native permission preflight.
- Record existing 18766 drop-in, passing external MCP/private-resource checks,
  blocked host deployment, unresolved worker SQLite I/O incident and absent
  pre-existing target binding. Local tests are not live acceptance.

### Core+MAX convergence — 2026-09-10

- Merge accepted core `87be8fc` into acceptance runtime: unified finish paths,
  reconcile/reconcile_removed/retry_failed routing, engagement read budget,
  pending_release gate, VK photo copy evidence, and recovery schema v5.
- Port accepted MAX adapter package `15164cd` (13 files, ~3600 lines):
  profiles, native v6, wire protocol, palette/vision, content/video, safety.
- Fix worker crash loop: log real exceptions before wrapping as native_connection_failed;
  pass VIBEPUBLISH_MAX_PROFILE to bundles; systemd Restart=always + StartLimitBurst.
- Fix recovery_schema.sql version 4→5 to trigger migration correctly.
- Preserve effective_at for cancelled scheduled items in receipt projection.
- Test convergence: version assertions updated to v5, VK copy checkpoint includes
  core_recovery, regex+lz4 dependencies installed, browser fixtures ported.
- 344 tests pass, 0 failures; 9 pre-existing errors (FFmpeg not installed).

### ChatGPT OAuth and unattended TLS readiness — 2026-09-06

- Add opt-in MCP SDK OAuth2.1/DCR/PKCE owner consent, resource-bound expiring
  credentials, durable refresh rotation/replay revocation and current-authority
  fencing, without replacing existing scoped bearer access or publishing core.
- Wire isolated stand OAuth persistence; add real HTTP/MCP and launcher security
  regressions and dedicated connection instructions.
- Fix real-browser consent Origin/referrer and exact-callback CSP behavior; verify
  public Chromium consent/PKCE,8tools, original import, refresh, real service
  restart persistence and revocation. Actual owner ChatGPT linking is not claimed.
- Verify the already deployed shared controller reproduces the active exact-host
  nginx config; correct stale claims that domain persistence was still missing.
- Switch only VibePublish certificate renewal to HTTP-01; staging renewal and
  actual nginx-t/graceful reload hook pass without browser/cloud credential auth.


### VK copied-photo identities and explicit unknown recovery — 2026-09-05

- Bind VK user-upload IDs to community-copy IDs using ordered, exact provider
  rendition fingerprints captured before dispatch; reject missing/changed proof.
- Add bounded unauthenticated CDN reads and retain source hashes separately from
  provider bytes; existing stable-ID verification stays unchanged.
- Preserve verified attachments explicitly on VK wall.edit/reschedule; reject
  non-whole-minute VK schedules rather than silently accepting provider rounding.
- Verify live VK native post10 preview/publish/edit/reschedule/cancel, then real
  post11 SIGKILL/restart recovery with one dispatch and no duplicate; cancel both.
- Add owner-only read-only reconciliation for an externally removed uncertain
  VK schedule, with schema-v4 immutable evidence and actor/binding epoch fencing.
  Original unknown operation and attempt remain unchanged; no publication retry.


### Ordinary Codex tasks, chat files and immediate/default execution — 2026-09-05

- Honor explicit visual execute now when no time is supplied, or native scheduling
  in Kaliningrad; keep preview/standalone/human selection and VK stand restrictions.
- Add ordinary Codex app-server image tasks using owner login/quota, Luna, native
  artifact verification and read-only recovery without uncertain resubmission.
- Add native MCP file inputs/import-only publish scope; verify real HTTPS import
  and durable replay without making users upload manually to an HTTP endpoint.
- Fix numeric usage, failed initialization cleanup and protected-root traversal;
  preload trusted skill instructions without changing sandbox protections and
  bound transient read-only observation retries without generation resubmission.
- Verify actual two-source composition through MCP into Telegram native queue8473,
  and immediate generated group message35834, with visual readback, same-key
  replay and restart persistence; retain failed
  operation history and outstanding acceptance gaps rather than declaring full CI.


### Prompt-first postponed visuals and original uploads — 2026-09-05

- Add prompt-only generate/tune/compose inputs with optional references and
  backward-compatible brief/copy; permit automatic selection only for authorized
  future native queue execution, without elevating preview/standalone/immediate.
- Add authenticated idempotent binary original upload with private sanitized
  assets, no AI, route-specific20MiB limit and bounded background decoding.
- Wire owner-approved VK lovekenig postponed-only; record actual copied-photo-ID
  readback blocker and verified one-off test cleanup without resubmission.
- Record417 passing local tests and199 subtests, actual HTTPS upload/schema
  readback, and unresolved automatic executor/attachment-bridge acceptance.

### Isolated DevCoveer implementation and live checks — 2026-09-05

- Add dedicated exact-host server and approved-session Telegram worker launchers;
  develop opt-in Codex image adapter without restoring archive payloads.
- Permit narrow creator-owned basic-group immediate publication; correct null
  cancellation timestamp projection without changing native history or schemas.
- Record real Telegram album/custom emoji and native scheduled lifecycle,
  HTTPS MCP/token delivery, 375 passing local tests and199 subtests (not full CI).
- Record unresolved automatic imagegen, VK destination and shared-ingress
  regeneration durability rather than claiming complete acceptance.

### Core convergence: MAX lifecycle and recovery — 2026-09-10

- Fixed: bounded native MAX browser read budget and precise read-deadline errors; API read limits unchanged.
- Added: authenticated exact MAX own-reaction reads, distinguishing observed removal from missing metadata.
- Added: exact authorized-source download binding for native MAX media forwards without re-uploading.
- Admit bound-subject replies/reactions through the existing worker with explicit
  additive owner-granted rights and exact relationship/own-reaction verification.
- Retain authorized MAX forward source refs and check native attribution/content/media.
- Do not serialize a cancelled native snapshot as a pending schedule with null
  requested time; project old committed cancellation receipts without rewriting history.
- Bind MAX reschedule native ID replacements to original fingerprint and exact
  observed time/content/media without retrying Save or widening other providers.
- Finalization carries the committed observation separately from immutable
  pre-effect evidence, including native IDs first learned during recovery.
- Trusted, checkpoint-bound no-input proofs can cancel an original intent without
  fabricating a remote item or resetting dispatch history; existing durable
  post-commit finalization releases its exact quarantine across restart.
- Delivery receipts expose the explicit additive compensation outcome.
- Canonicalize MAX bold/italic spans around neutral raster emoji graphemes,
  preserving exact text/link evidence and unchanged Telegram/VK semantics.
- Added typed ordered downloaded-media evidence distinct from native attachment
  IDs and uploaded source hashes, with explicit immutable-intent binding.
- Added opt-in MAX semantic styles/links with exact entity verification and
  immutable edit/adoption preservation; Telegram/VK defaults remain unchanged.
- Added owner-only bounded local MP4 ingress with actual decode, metadata removal,
  source lineage, quota checks and preserved video roles; native adapters opt in
  explicitly. FFmpeg is now a CI fixture prerequisite, not a social capability.
- `retry_failed` now re-admits selected original blocked attempts only while
  durable dispatch remains zero, preserving publication revision, immutable
  native CAS and successful siblings; dispatched/unknown effects remain forbidden.
- Standard `worker --native` now lazily selects the optional MAX context factory
  only for approved `max_web` connections; CLI connection provisioning accepts
  that account type. Explicit MAX configuration remains owned by its adapter.
- Added authenticated `publication_update.change.kind=reconcile` for original
  dispatched unknown attempts, preserving operation/revision/plan identity,
  request-key replay (including observation-only re-admission after transient
  unknown evidence), scoped authority and successful sibling receipts.
- Added schema-4 durable evidence/resolution journal and optional idempotent
  provider finalization hook. Quarantine release follows durable resolution;
  pending release blocks connection effects and resumes after worker restart
  without repeating execute. Existing providers remain compatible.

### Owner correction: full Codex rollout includes real Imagegen — 2026-09-05

- Replaced the rejected Telegram/VK-only handoff with a single-link task for local
  Codex on DevCoveer: implementation, real generate/tune/compose, visible candidates,
  selection, compositor, image/emoji publication/readback and persistent deployment.
- Updated active continuation, docs routing and the imagegen runbook so historical
  ChatGPT-stage no-generation/no-deployment limits do not silently shrink the new
  owner-authorized task. Actual platform/access/budget controls remain required.
- Preserved the existing core, tests and separate MAX PR #2. This is documentation
  only: no missing source payload, model call, deployment or new test pass claimed.

### Restore Telegram rich text and VK source — 2026-09-05

- Commit `ae73b259` delivers both exact archived modules through normal GitHub
  writes; 132 of 133 archive paths are present. Only the Codex executor is absent
  after a new request-safety response; no alternate upload was attempted.
- Real core/Telethon gate now passes all 14 requests. Diagnostic execution:
  296 tests and 199 subtests pass, but one Codex import error remains (exit 1).
  Strict full CI stays mandatory; no runtime or test behavior was weakened.
- Updated current status, routing and continuation. Main/MAX and live operations
  were not changed; actual DevCoveer image-only activation remains unverified.

### Recover delivered commits and accepted documentation — 2026-09-05

- Corrected the prior response's false "no new commits" claim: five source
  commits through `18152e5d` added 30 unchanged archive files. Their source/tests
  tree was independently verified from the real CI artifact.
- Read back and attached existing accepted tree `1f36d725` as `76ad2c55`, restoring
  ten documentation changes. No denied source payload was uploaded through it.
- Preserved the remaining historical handoffs and full visual feature description;
  updated current runtime status and continuation rather than creating another plan.
- Re-ran 69 independent tests + 199 subtests in an empty hash-installed venv.
  Full collection still has ten errors; the core SDK gate still fails. Only VK,
  rich-text and Codex executor modules remain absent. No green full-runtime claim.
- No runtime byte changes, weakened tests, MAX changes, model/provider calls,
  alternate-route blocked writes, merge or deployment.

### Actual core source delivery and current access boundary — 2026-09-05

- Read the existing access retrospectives and corrected an overbroad permanent
  write-ban assumption. Standard authorized GitHub source writes succeeded.
- Saved 26 original source/configuration paths in commits `938f303d` and
  `348233a0`; independently matched the complete accepted partial tree hash.
- Later VK adapter and rich-text source requests received explicit request-safety
  evaluation blocks. Their payloads and 46 other pending paths are not delivered;
  this partial checkout is not a runnable or deployable full application.
- Preserved the mandatory full-runtime CI instead of claiming seed-only green
  checks prove delivery. Updated canonical status and concise delivery proof rule.
- No blocked payload retry via another route, agent delegation, MAX change,
  provider/model call, merge or deployment.

### Locked environment and real core SDK regression — 2026-09-05

- Pinned the independently qualified 70-package graph for Linux Python 3.12/3.13;
  normal hosted CI installs the committed lock. Added six input/include regression
  tests. Qualification CI 33953694373 succeeded on both versions.
- Full LOCAL core passed 327 tests + 199 subtests in a clean hashed-wheel environment.
  Added 19 real SDK/core tests; fixed the old >8-byte SDK gate (valid config is 8).
- Direct runtime pins unchanged; explicitly qualified transitive SVG updates:
  cssselect2 0.10.1 and webencodings 0.6.1, plus optional SDK/browser/build pins.
- Full core/source and its mandatory runtime CI remain local. No protected upload,
  MAX change, delegated task, real generation or deployment.

### Dependency and native SDK qualification — 2026-09-05
- Added an independent real Telethon 1.44 wire-roundtrip gate (14 request kinds,
  exact custom emoji IDs and UTF-16 spans), without credentials or provider RPCs.
- Added dependency graph/wheelhouse validation and 10 regression cases; extended
  the same hosted CI to empty Python 3.12/3.13 environments and exact hashed,
  offline reinstallation. Both jobs succeeded in run 33953694373; source artifact bytes were read back.
- Corrected the local pip diagnosis: DNS failure is not package nonexistence.
- No protected core payload, MAX implementation, agent or model call is included.

### Telegram custom emoji workflow and continuation — 2026-09-05

- Recorded required emoji-set links, private numbered previews, exact single or
  ordered-chain selection, personal aliases/rules, frozen semantic entities and
  pre-publication compilation; detailed workflow is Draft, runtime Not done.
- Read actual EventsBot transformer/tests and composite-ID/medallion incidents;
  reuse deterministic behavior, not hard-coded two-unit spans or delayed editing.
- Corrected imagegen execution target to local Codex on DevCoveer, not the owner's
  desktop/OpenCode candidate; generator invocation is not coding delegation.
- Verified the original transfer archive again and recorded MAX PR #2's actual
  fixture-only scope, missing-archive integration blocker and continuation.
- Added one ChatGPT continuation handoff; no runtime code, emoji/live test,
  generation, MAX task, deployment or previously blocked core write performed.

### MAX handoff and imagegen plugin identification — 2026-09-05

- Published the separate MAX Web task against the actual archived shared port,
  with independent MAX commits and explicit offline/browser/live boundaries.
- Verified official Codex imagegen sources and the separately identified
  OpenCode candidate; do not infer the owner installation or requested route.
- Added passive bounded installation inventory and 21 tests. No auth reads,
  plugin imports, agent delegation, generation or deployment.
- Extended the existing GitHub-hosted CI with inventory tests. This does not
  deliver or validate the separately archived full runtime.
- Documented actual GitHub write permissions versus the previous per-call
  OpenAI safety-check block; the new MAX document write/readback succeeded.

### Development handoff — 2026-09-04, contract 1.2.0-design

- Added canonical native Telegram/VK forwarding by exact post URL or authorized
  item reference, with attribution readback, grouped-media handling, private-source
  authorization and no rewrite/copy fallback. VK scheduled repost remains an
  unproved capability, not a local-scheduler substitute.
- Extended the existing engage command schema; no new forward synonym tool.
- Added personal primary/secondary destination profiles with purpose, audience,
  topics, exclusions, notes, explicit/agent selection policy and CAS revision.
  Profiles do not change provider identities or grants. Added routing_revision.
- Extended get_started sections with forwarding, destinations and all; retained
  the single bootstrap/skill method and resource/prompt compatibility design.
- Added narrow forward and destination.profile catalog projections without
  granting unrelated engagement or destination administration operations.
- Added automated acceptance matrix with actual versus planned test boundaries,
  core/MAX ownership, live native-queue shutdown and native-forward canaries.
- Added ready-to-use files for a new ChatGPT core implementation window and a
  separate bounded Codex MAX Web implementation task. Neither task was launched.
- Reran the existing 14 contract methods, then all 22 methods successfully after
  changes: 16 schemas, 125 golden calls and 44 negative calls. New cases are in
  tests/contracts/test_forwarding_profiles_design.py; runtime-oracle labels are
  not counted as executed runtime checks.
- Canonical skill text update was blocked by the connector and did not commit.
  The skill file remains v1.1; its v1.2 synchronization is an explicit core-batch
  prerequisite recorded in docs/README.md/routes and the latest requirement
  extension. The new schema/test and handoff files were saved successfully.

### Owner correction — 2026-09-04, contract 1.1.0-design

- Replaced the rejected local publication scheduler/default/fallback with native
  Telegram/VK/MAX queue submission, provider preview/readback and native edits,
  reschedules and cancellations. Removed backend/late fields and service-queued
  observations from the executable contract. MAX remains Web/Playwright.
- Separated the immediate command executor and persistent history from any future
  send timer. Provider execution after VibePublish shutdown is an explicit live
  acceptance gate. Revocation does not silently cancel existing native schedules.
- Added prompt accepted receipts, required progress events/cursors, per-provider
  stages, bounded first-event status waits and recovery semantics. Optional MCP
  notifications are not assumed visible to every agent/client.
- Partner read access now follows active publishing bindings and includes all
  provider-visible posts and native scheduled items in those channels, including
  other editors' posts. Unrelated channels/dialogs remain inaccessible; the owner
  retains provider-visible unrestricted discovery/reading. Cached/private-data
  boundaries and revocation are explicit.
- Added indexed publication history and exact-publication cached/refreshed
  statistics queries with observation timestamps and provenance. Queue reads
  remain live provider reads, not a local-history projection.
- Updated canonical requirements, implementation design, MCP contract, skill,
  routing, executable schemas and fixtures. Historical audit/handoff choices
  superseded by these owner corrections are explicitly identified as historical.
- Fourteen offline contract test methods passed: sixteen input/output schemas,
  105 golden calls and thirty invalid calls, including progressive mixed-child
  receipts, native-only inputs and six-tool active-partner projection.

### Earlier design checkpoint

- Independent architecture/product/security audit with twenty design findings
  and five targeted existing Google limiter findings.
- Independent social-service ownership, immutable revisions/idempotency,
  provider readback, MAX state-machine boundaries, recovery and donor cutover.
- Initial eight-tool schema design, eighty golden calls, twenty invalid calls,
  eight offline tests and a versioned skill. The earlier service-scheduler and
  separate partner-read-grant decisions were subsequently rejected as above.
- Social visuals contract preserving the required imagegen route, exact text,
  candidate selection and consent-controlled provenance.
- Video-story feature preserving Telegram editorial control, Kaggle rendering,
  geo/time filters, music, subtitles, enhancement and approval.
- Standalone scaffold, feature documentation routing, existing Google AI /
  Supabase limiter code/migrations and EventsBot donor map.

### Verification boundary

- This work changes requirements and executable design/tests, not social runtime,
  provider adapters, database migrations or deployment.
- No Codex task, live provider operation or image generation ran. Native queues,
  actual MCP incremental delivery, MAX Web, imagegen, runtime permissions,
  database concurrency and infrastructure-independence canaries remain unrun.
- Existing Google limiter findings are documented, not fixed by this batch.
- Schema-valid forbidden calls carry runtime-oracle requirements; schema tests
  do not claim that an absent runtime enforced those permission/timing rules.

- Preserve exact document ingress replay for legacy in-flight source publications
  after byte purge by reading their immutable owner-scoped ingress intent.
