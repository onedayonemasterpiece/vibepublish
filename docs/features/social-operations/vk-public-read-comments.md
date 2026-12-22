# VK public community reads and comments

**Owner intent: Fixed (22.12.2026).** **Implementation: Not done** — local worktree/branch only; not merged. **Live acceptance: Not confirmed by user.**

## Owner intent

Public VK communities are not restricted by whether the current VK user is an administrator or owner of the community:
- reading a public community feed or exact public wall post must not require target-community administration or publishing rights;
- writing a comment must not require target-community administration;
- creating standalone wall posts remains restricted to the existing owned/managed destination flow.

Preferred token separation:
- configured VK `reader` role: service token for public wall/group reads;
- configured VK `editor` role: current user token for writing comments and the existing post publication flow;
- the service token must not perform mutations.

## Public read path

The owner-only provider-visible read surface accepts:
- a public community URL in a `feed` query, such as `https://vk.com/<screen_name>`;
- an exact public wall permalink in an `item` query, such as `https://vk.com/wall-<community_id>_<post_id>`.

The service reader resolves the community through `groups.getById`, checks that the returned group identity matches the requested selector and that `is_closed == 0`, then reads the feed/post through reader-role `wall.get` / `wall.getById`. The item ref retains the exact native wall owner and post identity.

This path uses one existing VK user connection as the VibePublish connection carrier, because provider operations are routed through existing connections. It does not create a destination binding for the foreign community and does not add publishing rights to it. A public source is not an allowed publication destination merely because it was read.

Existing non-URL aliases and existing item refs preserve their current scoped behavior. The public route explicitly selects the `reader` role for `groups.getById`, `wall.get`, and `wall.getById`; ordinary bound reads and destination/admin discovery continue to use the current user/editor role. The service token is not substituted globally for the old reader defaults. Arbitrary external feed reads retain the current VibePublish owner-only authorization policy.

## Comment path

A comment is an explicit `engage.reply` action on an exact, freshly read VK item ref:
1. the request must come from the owner principal and a VK user account;
2. the post must be a published post, not a nested comment, scheduled object, or unverified link;
3. the adapter re-resolves the public group through the service reader and re-reads the exact source post immediately before commenting;
4. `wall.createComment` uses the user/editor token, with the frozen VK `guid` derived from the operation and attempt;
5. the operation records the existing durable pre-effect marker/checkpoint;
6. `wall.getComment` uses the same user/editor token and verifies the returned comment ID, owner ID, post ID, and exact text before the worker reports a verified result.

The foreign community's publication permissions are not added to the user's permanent binding. A narrowly scoped operation marker is checked against the unchanged carrier binding, owner principal, user account, exact source, and target during execution/recovery.

A closed/private community, inaccessible comments, missing permissions, or changed source must fail closed. VK documents `wall.createComment` as returning `response.comment_id`; `wall.getComment` returns `response.items`. The adapter verifies the one returned row against the requested comment ID, wall owner, source post ID and exact text.

The comment ID is saved under a dedicated `comment_id` checkpoint field, not the generic post `id`. This prevents the worker's existing post-ID recovery shortcut from treating a comment as a published wall post. When the create response is lost after VK has applied the comment, the existing worker re-enters the same attempt; the adapter reuses the frozen `guid` and observes the comment by its saved ID. There is no second local retry loop, new queue, or new recovery service. The regression test simulates a lost acknowledgement and verifies one actual comment effect with two identical GUID calls.

An uncertain comment is never retried under a new GUID.

## Publication boundary

The existing VK destination resolver, target-admin checks, publish/edit rights and ordinary `wall.post` route are unchanged. A foreign community URL is accepted only by the public read route. It does not register a VK destination or grant a way to publish wall posts there.

## Configuration and live acceptance

The credential loader accepts `kind: service` only for VK `reader`; `editor` and `media` use the current user token. The production worker uses the existing `/home/dev/.env` source with these key names:
- `--vk-service-token-key VK_SERVICE_TOKEN` → `roles.reader.kind = service`;
- `--vk-token-key VK_USER_TOKEN1` → `roles.editor.kind = user` and `roles.media.kind = user`.

The existing `deploy/devcoveer/vibepublish-worker.service` unit now declares both key selectors. The production bootstrap fails closed when either token is missing, the key selectors collide, or both resolved token values are identical. Token values were not read or copied into source, Git, logs, receipts, or this document. Only the environment variable names were checked.

The source unit has not been installed/reloaded and actual token scopes have not been verified by a provider call. The installer validator now requires the service-token selector as well as the existing user-token selector. Before runtime release, use the existing secure configuration path to prove that the configured service token can read one open foreign group and an exact post; test a comment only with a specifically approved test post. Do not publish a standalone post to a foreign community.

## Simplicity and scope review

| Kept change | Observed failure it addresses | Existing mechanism reused | Not added |
|---|---|---|---|
| Explicit public-source reader role | Existing destination resolver requires admin/publish rights and cannot read an unrelated public community | Existing VK adapter, fixed method allowlist and `ReadRequest` | No new service, binding type, DB or queue |
| VK `engage.reply` adapter path | The service previously enabled `reply` only for MAX and VK transport lacked comment methods | Existing engagement command, operation/attempt ledger, progress events and readback receipt | No separate comment worker or endpoint |
| Narrow operation-only authority marker | Worker rechecks permanent binding rights before dispatch/recovery | Existing carrier binding epoch, exact subject ref, durable `before_effect` and recovery authority | No permanent foreign binding or `reply` right |
| Existing production credential source gets a second key selector | Bootstrap used one user token for both reader and editor | Existing `/home/dev/.env`, environment-key selectors and systemd installer | No new secret store or environment file |

## Evidence boundary

The final selected regression suite passed **175 tests and 198 subtests**. It covered VK public feed/item read, comment creation/readback, closed-wall refusal, lost-ack same-GUID recovery, production reader/editor credential split, preservation of own-alias reads, VK destination/proposal flows, engagement, URL contract and worker-unit validation.

A full `pytest -q` run was also attempted but collection stopped with 17 environment errors because the active test Python lacks existing project dependencies `telethon` and `playwright`. No dependency was installed or changed to bypass this environment limitation. The selected relevant suites completed successfully.

These are offline test results; they do not prove that the configured production credentials have the expected token scopes or that live provider access is available. The source systemd unit has not been installed/reloaded, and no live VK post or comment was created during this implementation session. Merge, deployment and owner acceptance remain separate.

Official method references: [VK wall methods and token types](https://github.com/VKCOM/vk-api-schema/blob/master/wall/methods.json), [VK wall response schemas](https://github.com/VKCOM/vk-api-schema/blob/master/wall/responses.json).
