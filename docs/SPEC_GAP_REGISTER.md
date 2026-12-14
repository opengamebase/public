# Specification Gap Register — proposed v6.2 work items

> **This register is not a specification amendment.**
>
> It records gaps identified by an external ecosystem review on 2026-11-29
> ([`ECOSYSTEM_TAXONOMY.md`](ECOSYSTEM_TAXONOMY.md), source `CATEGORY-SOURCES.md`) and by
> the earlier third-party product review
> ([`EXTERNAL_REVIEW_2026-11-29.md`](EXTERNAL_REVIEW_2026-11-29.md)). Specification
> [`../OpenGameBase技术规格书_v6.4_公开版.md`](../OpenGameBase技术规格书_v6.4_公开版.md)
> is now the single source of truth (adopted 2026-12-13).
>
> Changing any contract item requires a **public, dated, versioned erratum**: specification
> edit → validator update → regression tests → published decision record. The project rule
> is that a specification gap is fixed in the specification and in the checkers separately;
> **never** by relaxing a checker to hide a diff.

> **Adoption status note (2026-12-05).** The v6.2 specification was adopted as the operative
> source of truth. Among the gaps below, **G-01 (addon first-class type), G-02 (licence
> facets) and G-07 (licence whitelist) are now `ADOPTED in v6.2`**, together with the C-1…C-4
> publication-boundary wording. The individual rows for those items below still carry their
> historical `PROPOSED / NOT APPLIED` labels from before adoption; this note records the
> adoption date so the historical text is not silently rewritten. All other gaps remain
> `PROPOSED / NOT APPLIED` or `BLOCKED` as stated per row.

> **Draft text (2026-11-29, R12).** Proposed wording for G-07, G-02 and G-01 (together with
> C-1…C-4) lived in [`SPEC_V6.2_DRAFT.md`](SPEC_V6.2_DRAFT.md); that file is now the adoption
> record, and the operative text is [`SPEC_V6.2_DRAFT.md`](SPEC_V6.2_DRAFT.md) → v6.2 body.


---

## 0. Status legend

| Status | Meaning |
|---|---|
| `PROPOSED` | Registered, no contract file touched |
| `NOT APPLIED` | Explicitly not implemented; runtime and validators still describe v6.1 |
| `BLOCKED` | Needs an external input (owner decision, counsel, real contact channel) |
| `DONE` | Applied in a dated batch with validators and tests updated |
| `REGISTERED_IMPLEMENTED_PENDING_V62` | Present in the private reference implementation and formally registered here; **not** in the v6.1 body; v6.2 has not been adopted. Checkers may treat it as an explained extra; they must not pretend the specification already lists it. |

Proposed contract items below remain `PROPOSED / NOT APPLIED`. G-20 is the exception: it is implemented in the reference tree and registered pending v6.2 recognition.

---

## 1. Data-model gaps

| ID | Gap | v6.1 today | Proposed change | Affected contracts | Priority |
|---|---|---|---|---|---|
| G-01 | Engine add-ons have no first-class type | Only `games`, `assets`, `skills`; add-ons are forced into a Skill or a game | Add an `addon` item type (or fourth `item_type` value) bound to `engine` and an SPDX identifier; metadata and provenance only, link out to official stores | `schema` (PG table set, currently 40), `endpoints` (currently 59), `mcp` tool schemas, enums, RV list | **P0 for v6.2** |
| G-01-e1 | v6.1 三类型束缚致引擎/库/源端口归 game | 2026-12-06 宪法 v1.1 逐条回测 trust-list 7311 条：46 条 `type=game` 实为 `runtime-*-library`/`source-port`/`rpg-engine`（bullet3/three/ioquake3/glfw/wgpu 等），因无 engine/addon 一等类型被迫归 game；已带 honest_engine_category 等诚实标注 | 待 v6.2 增 `engine`/`addon` 一等类型时重分类；现在不硬降，摘要不得写成「已上架完整游戏」 | 处置清单见 `internal/qc-catalog/audit-constitution-disposition.json` §g01_reclassification | 随 G-01 一并解决 |
| G-02 | Code / media / font / data / name are not split | Single `license_spdx` (§2.4) | Split into `license_code`, `license_media`, `license_font`, `data_freedom` (`commercial/free/open/swappable`), `name_risk_note`; make all of them mandatory facets on L1 items | `schema`, content policy §11.1, attribution export §19, compatibility API §16 | **P0 for v6.2** |
| G-03 | Distribution destinations are not structured | Platform array and a download URL | `distribution.flathub`, `distribution.f_droid`, `distribution.itch`, `play_in_browser`; no mirroring (§29.5) | `schema`, OpenAPI, item detail page contract | P1 |
| G-04 | `engine_type` enum is incomplete and unannotated | Enum includes Unity / Unreal / RPG Maker / Defold with no notes | Add Fyrox, raylib, MonoGame, libGDX, Stride, Armory 3D; annotate Unity/Unreal/RPG Maker as import targets; label Defold "source-available / custom licence" | `orm_enum` (8/8), `enums` (23/23/23), appendix K import presets | P1 |
| G-05 | Templates are indistinguishable in browse views | `game_kind=template` exists | Display templates separately from playable games in list and search contracts | `endpoints`, UI contract (no implementation yet) | P2 |
| G-06 | Production tools and middleware have no location | Not covered | Curated reference objects with outbound links and a mandatory licence field; no hosted binaries in v1 | `schema` (only if first-class), otherwise documentation-only | P2 |

### G-02 is the highest-risk item

A single licence field will display "GPL engine + commercial original assets" as one
open-source game. This is the failure mode the whole provenance story exists to prevent.
Two external references should both be expressible and user-filterable, not merged into
one worldview: osgameclones `content` and Libregamewiki's stricter "media must also be
free" policy.


### G-20 — `source_probes` (implemented L2 table, pending v6.2)

| ID | Status | Gap | What is in the tree today | What this is not |
|---|---|---|---|---|
| G-20 | `REGISTERED_IMPLEMENTED_PENDING_V62` | v6.1 lists 40 PG tables; migration `0004_directory_layer` adds `source_probes` for outbound source-liveness probes on games/assets/skills | The table exists in the private reference implementation. `machine/registered-gaps.json` is the machine-readable ledger. Alignment checkers treat it as a registered L2 extension (spec count stays 40; migrations 41; unregistered extras 0) | Not a v6.1 contract table. Not an adoption of v6.2. The v6.1 body is unchanged. The table is not deleted. |

This registration follows AGENTS.md: a behaviour/schema change is registered here before it is described as aligned. It does **not** relax a checker to hide an unregistered diff.

---

## 2. Licence-contract gaps

| ID | Gap | Detail | Required action | Priority |
|---|---|---|---|---|
| G-07 | Whitelist excludes real sources | OpenGameArt and Game-icons.net are largely CC BY / BY-SA **3.0**; F-Droid / OGA-BY variants and GPL `only` vs `or-later` are not consistently handled | Decide, in the specification, whether CC-BY-3.0, CC-BY-SA-3.0, OGA-BY-4.0 and both GPL variants are admitted; then update `licenses` (§16.2), §11.1 admission policy and the compatibility table together | **P0 — must precede any catalogue work** |
| G-07-e1 | §16.2 精确白名单 vs 宽松 §11.1 口径未对齐 | 2026-12-06 宪法 v1.1 逐条回测 trust-list 7311 条，1,335 条 `license_not_admitted_16_2`（有 SPDX token 但不在 §16.2 精确集合，多为 legacy SPDX / in_11_1_not_exact_16_2）。不当事故，但属已知口径差异，不应留到下次回测再暴露 | 按 G-07 决定统一 `licenses`(§16.2) 与 §11.1 admission policy；回测脚本 `audit_constitution_full.py` 已用 review_item 的 extracted_tokens 权威解析，不再对原文正则 | 随 G-07 一并排期 | P0 |
| G-08 | §11.1 ↔ §16.2 appear inconsistent | The earlier review called this a "table conflict"; measurement showed it is a policy summary versus the `licenses` table structure, plus a wrong cross-reference | Cross-reference was corrected to `16.2 licenses` in batch R10. A real policy/table parity test still needs to be added so the two cannot drift | P1 |
| G-09 | NC material has no default exclusion | Freesound offers CC-BY-NC 4.0 among its options; a default filter must be able to exclude NC | Add an explicit NC exclusion rule to the admission filter contract, with a test | P1 |
| G-10 | Shader licence class | Shaders are code, not CC art | State in the content policy that shaders are reviewed under a code licence | P2 |

---

## 3. Comparison set and ecosystem references (§29)

| ID | Gap | Required action | Priority |
|---|---|---|---|
| G-11 | §29 comparison set is out of date | Add OSGL, osgameclones, Libregamewiki, itch Open Source tag, Flathub, F-Droid, Godot Wild Jam, LibreGaming, FreeGameDev; replace "Asset Library" as the primary engine entry with Godot Asset Store (announced 2026-05-22, fully in 4.7) and note the deprecated/read-only status of the old library and the store's future trade features | P1 |
| G-12 | Comparison conclusions must not leak into marketing | Keep the comparison in the specification only; do not put competitor names in site copy (§17.6, V3-21) | P1 |
| G-13 | No structured ecosystem source register existed | Added as non-normative `ECOSYSTEM_TAXONOMY.md` + `machine/ecosystem-sources.json` in this batch. **Not** a contract | DONE (documentation only) |

---

## 4. Product & trust gaps carried over from the earlier review

| ID | Gap | Status |
|---|---|---|
| G-14 | 30–100 authorised, licence-verified real catalogue entries | `PROPOSED` — requires author outreach; no fabricated records will ever be inserted |
| G-15 | A publicly usable licence compatibility query | `PROPOSED` — independent batch after G-07 |
| G-16 | A genuinely offline-verifiable sample pack (not a format example) | `PROPOSED` |
| G-17 | Full Next.js backend, 7 MCP tools, sandbox and self-host toolchain | `PROPOSED` — specification chapter 15 places these after a minimal usable catalogue |
| G-18 | 18 L2 analytics routes on the read-only store (batch 7) and item-by-item acceptance of 214 RV checks (batch 11) | `PROPOSED` — engineering backlog, unchanged |
| G-19 | Monitored legal / infringement contact and registered copyright agent | `BLOCKED` — needs a real, deliverable address supplied by the owner. No address will be invented |

---

## 4.1 Specification-text drift registered on 2026-11-30 (not applied)

These items were confirmed by the 2026-11-30 launch-readiness audit. They are
registered here and in `machine/registered-gaps.json` (`specTextGaps`). They do
**not** amend the v6.1 body. Suggested wording lives only in
[`SPEC_V6.2_DRAFT.md`](SPEC_V6.2_DRAFT.md), which remains **RELEASE CANDIDATE — NOT IN FORCE**.

| ID | Status | Gap | v6.1 today | What this registration is not |
|---|---|---|---|---|
| G-21 | `PROPOSED / NOT APPLIED` | §1.2 locked stack vs the private reference implementation | §1.2 still locks Next.js **14.2.x**, Pydantic **2.9.x**, Meilisearch **1.10** (and FastAPI 0.115.x / TypeScript 5.5+). The implementation currently uses Next.js **15.1.x**, React **19**, TypeScript **5.7**, Pydantic **2.14.x** (lockfile 2.14.4), FastAPI **0.165.x**, and Meilisearch image **v1.12** | Not a silent edit of §1.2. Not an adoption of v6.2. Not a reason to downgrade the implementation to the older pins. |
| G-22 | `PROPOSED / NOT APPLIED` | `RV-6.1…6.5` are cited but not defined | Chapter 6 has the error-code table and logging/runbook material, but no `RV-6.x` definition list. Chapter 15 Phase 0 item P0-4 uses `RV-6.1…6.5` as acceptance criteria. `tools/verify_report.json` reports `RV-6.1` as referenced without a definition line. (The 2026-11-30 audit described this as an appendix F citation; the range appears in chapter 15.) | Not a backfill of those RVs into the in-force v6.1 chapter 6. Proposed definitions belong in the v6.2 draft until an adopting batch updates the specification and checkers together. |
| G-23 | `DONE` | Normative `docs/mirror-blocklist.md` was referenced but absent | Applied 2026-12-07. The file exists with an ownership statement and an integer list version; `scripts/mirror_blocklist.py` parses it and exports `machine/mirror-blocklist.json`; `scripts/check_mirror_blocklist.py` is a Makefile gate that verifies the export, scans 7306 candidate urls and proves a missing file fails closed; `scripts/import_qc_candidates.py` refuses a blocklisted source at admission; `tests/unit/test_mirror_blocklist.py` covers the matcher, the export, fail-closed behaviour and the admission refusal. The list is empty because no aggregator has been verified as refusing mirroring. | Not a claim that the list is populated or that any aggregator has been verified. RV-28.13 is **not** covered: its `project_url` admission path belongs to the chapter 28 usage-claim surface, which has no implementation, so the literal RV cannot be exercised. |
| G-40 | `DONE` | Automated verification reads of upstream licence files were neither permitted nor forbidden explicitly | §11.1 admits content only from author submissions and the reading notes state 「不爬取」 without qualification, so re-reading an upstream public licence file for an existing candidate sat in an undefined zone. Adopted in the **v6.3 body** on 2026-12-07 as the §11.1 「核验读取」 narrow exception with RV-11.8: single licence file, read-only, rate cap with multi-token rotation forbidden, `observed_commit` and `observed_at` recorded, no mirroring, no discovery of new entries, `docs/mirror-blocklist.md` takes precedence, `authorization` unchanged. No implementation of this exception exists in the tracked repository; untracked internal audit helpers that read upstream repository trees and fetch multiple raw files are outside this exception and must not be presented as its implementation. | Not permission for tree or asset reads, not permission to discover new entries, not a change to any `authorization` status, not a `data_freedom` determination, and not a claim that any fetcher is implemented. The v6.3 erratum is adopted; validator and regression-test synchronisation stays a separate later batch. |
| G-24 | `PROPOSED / NOT APPLIED` | Licence expressions and evidence are not structured beyond single strings | `bevy-inspector-egui` needs `MIT OR Apache-2.0`; More Blocks and Nether need per-file exceptions, derivation and attribution maps; Font Awesome needs code/icon/font/trademark facets. Current `license_spdx` / one evidence URL cannot preserve these semantics. | Not permission to treat every extracted token as an admitted expression. Propose an expression tree (`AND` / `OR` / choice), facet/file scopes, evidence revision + hash, source/derivation links and attribution obligations before contract adoption. |
| G-25 | `PROPOSED / NOT APPLIED` | External runtime dependencies and engine compatibility lack first-class metadata | GodotSteam shows open plugin code alongside a Valve-distributed Steamworks SDK and Steam developer-account requirement; LimboAI publishes a Godot/plugin compatibility matrix. Current facets do not describe dependency freedom or supported engine versions. | Not a claim that an open plugin makes its external SDK or service open. Propose required/optional dependency scope, redistribution constraints, account/service requirement and an engine-version compatibility matrix. |
| G-26 | `PROPOSED / NOT APPLIED` | Distribution unit and required/optional/excluded component scopes are undefined | `hello-bevy` has non-open icons in the default template; Dreambuilder aggregates submodules with missing licence files; Angband has a restricted optional tileset. A record-level `data_freedom` label cannot safely erase a component hard reject. | Not a blanket exception for `excluded` or `engine-only`. Define the default redistributable unit, component paths, required/optional/excluded scope, clean-subset evidence and rejection behaviour before implementation. |
| G-27 | `PROPOSED / NOT APPLIED` | Agent-adoption capability and verification facets are absent | The fifth internal batch needs a real `resource_role`, five permission dimensions (network, filesystem, process execution, secrets and external accounts), dependency freedom, coverage IDs, and separate Skill-shape, MCP-manifest and runtime verification states. Library/server/tool/MCP roles do not fit the three v6.1 public types. | Not new public item types, not a safety score, not permission to install, and not an adopted v6.2 schema. `agent_adoption` remains an internal experiment; unknown permissions stay `undetermined` and unexecuted checks stay `not_run`. |
| G-28 | `PROPOSED / NOT APPLIED` | Discovery topic coverage for the internal expansion loop is narrower than the upstream sources it must reach | The scale-wave1 collector queries only `topic:game-audio`, `topic:sound-effects`, `topic:game-music` for audio, `topic:game-fonts` / `topic:pixel-font` for fonts and `topic:game-assets` / `topic:game-art` / `topic:pixel-art` for assets. A read-only upstream probe on 2026-12-02 measured `topic:audio` = 6244, `topic:music` = 6639, `topic:chiptune` = 158, `topic:sound-design` = 116, `topic:font` = 1772, `topic:opentype` = 188, `topic:3d-models` = 874 and `topic:pixel-art` = 1372. The narrow topic set is the binding constraint on the category floors, not the evidence threshold | Not a licence relaxation, not a relaxation of any role-evidence rule, not a licence to lower the quality floor, and not a claim that the wider topics are game-specific. Wider topics are **discovery only**: every candidate still needs the same root licence body, README body, category-specific tree-path evidence and adversarial role review, and a repository found under a wider topic that is actually a tool, a library or a link list is re-routed or held rather than counted |
| G-29 | `PROPOSED / NOT APPLIED` | Internal role classification can confuse generic software with game-domain engines, templates, tools or libraries, and root licence evidence can be mistaken for externally downloaded content clearance | On 2026-12-02, `jkool702/forkrun` passed as an engine from generic framework/runtime language plus source depth although its README describes a GNU Parallel/xargs replacement. `ilesinge/shabda` passed as a template from samples/project markers although its README describes a Freesound download tool requiring an account/token and offering CC BY-NC downloads. The evaluator received README text but did not use it. Internal conservative guards should use description + README for direct game-development relevance, keep semantic role distinct from category, and expose unresolved external account/network/third-party-content licence facets | Not a v6.1 amendment, not a new public type, not a licence or quality-floor relaxation, and not permission to adopt a tool. Generic software remains eligible only when direct game-development evidence exists. A root repository licence never covers downloaded third-party samples; unresolved facets stay held and unexecuted checks stay `not_run` |
| G-30 | `PROPOSED / NOT APPLIED` | Agent Skill frontmatter and package-directory contract are absent from the skill shape rules | v6.1 §8.1 fixes nine mandatory `SKILL.md` sections (`What / When / Keywords / Engine / Inputs / Outputs / Dependencies / Test / Security`) and the shared validator `packages/shared_schemas/shared_schemas/skill_md.py` (275 lines) parses those sections only. It does **not** parse YAML frontmatter, does not require `name` to equal the directory name, does not cap `description` length, does not check package-directory cleanliness, does not check that `references/…` / `scripts/…` / `assets/…` paths referenced in the document exist, and does not check that the catalogue index and the directory tree agree. Measured on 2026-12-03: 4,849 internal candidates, of which the skills category holds 643 with `skill_md_validation = not_run` (which records that the **sandbox run** never happened, not that the static shape was never checked). The widely used Agent Skills shape — frontmatter `name` / `description` plus optional `license` / `compatibility` / `metadata` / `allowed-tools`, and a package layout of `SKILL.md` + `references/` + `scripts/` + `assets/` — is used by `gamedev-skills/awesome-gamedev-agent-skills` (12,963★, 79 skills), `scenario-labs/skills` (4,533★), `htdt/godogen` (7,486★), `phaserjs/phaser` (32 official skills) and `storytold/craft-anything` | Not a v6.1 amendment, not a change to the nine-section rule, not a licence relaxation and not permission to relax the evidence gate. The nine sections keep information the frontmatter shape does not carry (notably `Keywords` for trigger selection, and `Security` for the declared network/file scope). Any frontmatter support must be an **optional additional layer that maps onto** the existing sections, must keep the standard-library-only rule of `scripts/check_*.py`, and must record the migration scope before it is applied to the 643 existing records |
| G-31 | `PROPOSED / NOT APPLIED` | Verification depth is binary, so a record cannot say *which* checks ran | v6.1 and the internal adoption schema express Skill shape, MCP manifest and runtime verification as separate `not_run` / `passed` states, and every one of the 4,849 internal candidates currently reports `runtime_verification = not_run` with 4 commit-frozen exceptions. Measured on 2026-12-03: `runtime_verification = passed` count is **0**, so the catalogue has no verified-execution evidence at all. The existing enum cannot express the intermediate tiers that real verification needs, nor the difference between "static shape checked", "deterministic simulation passed", and "executed in a sandbox". A five-step chain with per-step outcomes — static check and short smoke run, deterministic multi-route simulation, real execution under a restricted sandbox, preview generation, and a re-check immediately before publication — exists upstream in `nexu-io/opengame` (`openmotion_game_validate` / `simulate` / `playtest` / `capture_cover` / `trailer`, with `building / ready / failed` lifecycle), and a reproducible *matrix × profile* model exists in `ruffle-rs/ruffle` (`[workspace.dependencies]`, `[workspace.lints]`, a dedicated `[profile.ci]`, one profile per target) | Not a v6.1 amendment, not a licence or quality-floor relaxation, and not permission to execute upstream code during collection. Any tiering must preserve the rule that a higher tier never implies a lower one, must keep `runtime_verification = not_run` truthful while other tiers are pending, and must not turn a static check into a runtime claim |
| G-32 | `PROPOSED / NOT APPLIED` | No contract binds a publisher identity to a specific artifact digest | v6.1 records `attestation_kind`, `claim_origin` and `claim_state` and §19 defines an attribution chain, but no record carries a signature or a verifiable statement that *this* publisher produced *this* digest at *this* time. The 4 commit-frozen records pin a licence body to a commit; nothing verifies the submitter's identity. The industrial answers are Sigstore keyless signing (Fulcio short-lived certificate bound to an OIDC identity, Rekor transparency log, TUF-distributed root trust), `in-toto` Statement v1, and SLSA provenance predicates — used by npm provenance and PyPI Trusted Publishing — plus a self-hosted precedent in `WhiteTowerAI/ohmygame`, which signs an index record of `id / version / size / sha256` with an Ed25519 market key, uses a **separate key and a domain-separated message** for the skill index so one signature cannot impersonate the other, sets the version number equal to the content hash, and **fails the build** when the signing key does not match the consumer's public key | Not a v6.1 amendment, not an authorisation or ownership transfer, not a claim that a signature proves licence validity or content quality, and not a paid-certificate scheme. Any signature mechanism must keep the offline-verifiable property, must not be presented as proof of authorisation, and must be optional for records that cannot yet produce one |
| G-33 | `PROPOSED / NOT APPLIED` | No AI-generation provenance facet exists on a record | The catalogue has no field distinguishing human-authored, AI-assisted, partially AI-generated and AI-generated content, and no statement of which parts of a work were machine-produced. The nearest upstream conventions are `itch.io`'s `AI Assistance` facet with six values, Fab's boolean `is_ai_generated`, the Godot Asset Store's `#ai` / `#noai` tags, and the still-unsettled community discussion on what counts as ML-generated. A stricter, evidence-based wording standard exists in `storytold/craft-anything`, which requires every claim to be layered as observed / derived / inferred, to carry an evidence id, to state "absence is not proof", and to publish confidence, coverage and limitations. The EU AI Act Art. 50 transparency obligations come into force on 2026-08-02, and China's `人工智能生成合成内容标识办法` (effective 2025-09-01) requires both explicit and implicit labelling for generated or synthesised content | Not a v6.1 amendment, not a safety score, not a quality judgement, and not a claim that any of these obligations are triggered today. A provenance facet must be able to express *partial* AI contribution and AI-assisted-with-human-refinement, must not be a boolean, and must not be presented as legal advice on any specific jurisdiction |
| G-34 | `PROPOSED / NOT APPLIED` | Local usage records cannot answer which actor used which exact resource hash | Existing usage analytics record item type and item id, while file and evidence hashes live in separate records. They do not provide a queryable local chain from a pseudonymous local actor and client through an action to an item, hash kind, exact SHA-256 and time. A local sidecar may append hash-linked events with previous/current event digests, filter them and verify the whole chain. It must distinguish metadata-record, file-content, Skill-markdown, archive-manifest and licence-text hashes; reject IP addresses, email addresses, tokens, raw search text and unnecessary local paths; and fail closed on tampering, truncation, duplicate ids or a broken previous hash | Not a v6.1 endpoint, database table, public API or eighth MCP tool. Not strong authentication, authorisation, proof of licence compliance or global observability. The actor is only a locally configured identifier; private clones, offline copies and clients that emit no local event remain unobservable. The public catalogue stays empty and the sidecar remains under ignored `var/` plus the local-only `internal/web/` surface |
| G-35 | `PROPOSED / NOT APPLIED` | AI-native model and dataset collection has no direct game-domain evidence gate | On 2026-12-05, adversarial review found that the scale collector accepted Hugging Face models and datasets from licence, revision, content-hash and artifact-role evidence alone. Its unfiltered licence search could therefore count general-purpose artifacts as game infrastructure. The datasets run was stopped before any record was accepted; the 38 existing model records require conservative re-review rather than being assumed relevant or irrelevant. A conservative internal guard may require explicit game, game-engine or game-AI evidence in the frozen repository identity or tags, preserve the matched evidence and hold unresolved records outside the formal candidate export | Not a v6.1 amendment, not adoption of the proposed AI-native public categories, and not a licence or quality-floor relaxation. Missing game-domain evidence means `held`, not proof that an artifact is non-game. Static relevance is not runtime, safety, authorisation or public-listing approval; the public catalogue stays 0 |
| G-36 | `REGISTERED_IMPLEMENTED_PENDING_V62` | The free-service boundary, future metered access and cost responsibility are not explicit in v6.1 | The 2026-12-05 L2 batch distinguishes public open material from limited hosted verification, bulk export and private sample collections. The public guide states a limited free-verification intention without promising unlimited computation or every future capability. No checkout, price, paid ranking, paid trust outcome or commercial launch is implemented | Not a retroactive edit of v6.1 or a restriction on lawful copying of published open material. Any future commercial term requires a separately adopted public revision |
| G-37 | `REGISTERED_IMPLEMENTED_PENDING_V62` | Expensive requests could reach identity/database work before an edge budget was enforced | The private reference now charges independent source-IP and presented-credential Redis budgets before actor/database work, so rotating invalid credentials cannot bypass the IP budget. It trusts forwarding headers only from configured proxy networks, weights costly routes, applies a per-process concurrency breaker and fails closed on budget-store failure. Trace middleware wraps early rejections; existing per-actor limits remain | Not a scraper trap, hidden interface or public deployment. Exact thresholds remain operator configuration. Process-local concurrency is not a fleet-wide limit |
| G-38 | `REGISTERED_IMPLEMENTED_PENDING_V62` | Agent access lacked a versioned grant, controller confirmation and signed-request identity | Migration `0006_agent_trust_channels` adds the registered L2 `agent_grants` table. The existing key route supports controller confirmation, disclaimer/access-version digest, Ed25519 public keys and independent notification opt-in/opt-out. Agent requests bind method, path/query, timestamp, nonce and body SHA-256; revocation, stale grants, tampering, replay and replay-cache failure reject | Not an eighth MCP tool, hidden caller field, global tracking mechanism, KYC or proof of ownership. The legacy human API-key flow remains compatible and no public endpoint is deployed |
| G-39 | `REGISTERED_IMPLEMENTED_PENDING_V62` | Webhook registration was not a verified two-way trust channel | The existing route now starts inactive and requires an exact activation challenge; secrets are encrypted and support rotation/revocation. The private delivery service validates DNS/IP on every connection and same-origin redirect, rejects non-public destinations, signs event id/timestamp/nonce/body digest, consumes nonces once and bounds retries. Legacy unverified rows are disabled by migration | Not a claim that webhooks are publicly deployed, that callback control proves resource ownership, or that production egress firewall and multi-instance testing are complete. Optional service updates remain separate from task and security notices |

### 2026-11-30 practice-validation evidence for G-23…G-27

G-23…G-26 come from the fourth internal QC batch. G-27 comes from the fifth batch's 27 candidates,
two holds and two rejects across infrastructure, assets, official Agent Skills, MCP and production
tools. The reproducible offline analysis is in
`internal/site-harvest/PRACTICE-VALIDATION-2026-11-30.md`; item-level permissions and coverage are in
`internal/agent-trust/`. They remain proposals, not an adopted v6.2 amendment. The internal pipeline
may add conservative regression guards for obvious false positives/negatives, but it must not present
the proposed schemas as v6.1 contract fields or turn `not_run` checks into adoption claims.

## 4.2 AI-generated asset licence facets registered on 2026-12-08 (not applied)

These four items come from a **read-only** review of six AI 3D-generation / game-generation
repositories and seven free model sites on 2026-12-08. **No repository was cloned, installed or
executed, no model was run, and no GPU was available.** The evidence is GitHub API metadata, raw
file reads and site/API reads only. Every claim below is marked **verified** or **UNVERIFIED**;
an UNVERIFIED item must never be presented as verified, and an absent check is not proof.

| ID | Status | Gap | v6.1 today | What this registration is not |
|---|---|---|---|---|
| G-41 | `PROPOSED / NOT APPLIED` | Model-weight rights and generated-output rights cannot be expressed by one licence field | Single `license_spdx` (§2.4); the G-02 proposal adds `license_code` / `license_media` / `license_font` / `data_freedom` / `name_risk_note`, but still nothing for the licence of the **weights** or for the rights in **generated output**. Verified: `tencent-hunyuan/Hunyuan3D-2.1` ships a custom agreement (GitHub API `NOASSERTION`) while its Hugging Face weights are `other` / `tencent-hunyuan-community`, and the agreement states that Tencent claims no rights in Outputs while the user is solely responsible for them; `VAST-AI-Research/TripoSR` code is MIT and the `stabilityai/TripoSR` weights are `mit` on Hugging Face; `OpenDCAI/GameFactory-3A` is Apache-2.0 while its `models/README.md` lists an audio model whose weights are CC-BY-NC. **UNVERIFIED**: the `microsoft/TRELLIS` weight licence (the Hugging Face model card returned HTTP 401) | Not a v6.3 amendment, not an admission decision, not legal advice, not a claim that any model or output may be used commercially, and not a statement that the G-02 facets already cover this |
| G-42 | `PROPOSED / NOT APPLIED` | Territory restrictions have no field | No facet can express a geographic exclusion. Verified: the Hunyuan3D 2.1 agreement defines Territory as worldwide **excluding the European Union, United Kingdom and South Korea** (§1.l) and states that use outside the Territory is unlicensed (§5.c) | Not a claim that any specific record or user is affected, not a compliance determination, not legal advice, and not a reason to admit or reject a source today |
| G-43 | `PROPOSED / NOT APPLIED` | Scale thresholds that trigger a separate licence have no field | No facet can express a condition that depends on the licensee's size. Verified: §4 of the same agreement requires a separate licence from Tencent when the licensee's products exceed **1 million monthly active users** on the release date | Not a claim about any user's monthly active users, not a compliance determination, and not permission for a record to state a threshold it has not verified |
| G-44 | `PROPOSED / NOT APPLIED` | "Usable in a product, but the assets themselves may not be redistributed" cannot be expressed, and a site label can contradict its licence page | No facet separates *use inside a product* from *redistribution of the assets themselves*, and nothing requires the licence page to be read rather than the label. Verified: Quaternius site metadata reads "CC0 License" while `quaternius.com/license.html` is the **Quaternius Asset License v1.0** (last updated 2026-08-28) — free for personal, educational and commercial use with no credit, but reselling or redistributing the assets themselves (including modified) as assets is prohibited and authorship may not be misrepresented. Also verified: Kenney (`kenney.nl/support`: CC0, commercial use allowed, attribution not required) and ambientCG (homepage: CC0, no attribution, commercial use). **UNVERIFIED**: the KayKit licence; the Poly Pizza per-model licence mix (site returned HTTP 403); the exact Sketchfab Creative Commons variant list (its help centre confirms only that each downloadable model is under a Standard License or a Creative Commons licence, that CC requires credit except CC0, and that Standard allows worldwide, all media, commercial use); Poly Haven's CC0 statement page (only its live counts were read: 1001 HDRIs, 875 textures, 522 models); Kenney's logo restriction | Not a claim that any of these sites is unsafe or non-compliant, not a crawl or import permission (§11.1 is author-submission only), not a licence-whitelist change (G-07 still decides admission), and not a statement that a label check can replace reading the licence page |

### Proposed direction for G-41…G-44 (PROPOSED, not adopted)

Record-level facets `weights_license`, `output_rights`, `territory_restriction`,
`usage_threshold`, `model_improvement_ban` and `redistribution_as_asset`, each carrying an
explicit `verified` / `unverified` state plus an evidence pointer. A record that cannot produce
evidence stays `unverified` instead of inheriting a label. These facets extend G-02 and G-24 and
sit next to G-33 (AI-generation provenance) and G-09 (NC exclusion); none of them is a contract
field today.

### Evidence boundary for this registration

No clone, no install, no execution, no model run and no GPU were involved. The internal,
unpublished reference data is `internal/absorb/reference/ai-3dgen-sources.json` and the analysis
is `internal/absorb/3DGEN-ABSORB-2026-12-08.md`; both are non-public and untracked.
`machine/registered-gaps.json` now carries `specTextGaps` entries for G-41…G-44, added on
2026-12-08 with status `PROPOSED_NOT_APPLIED`; they document gaps only and are not contract
fields, not legal advice, and not a claim that any model, weight or generated output may be used
commercially.

---

## 4.3 Boundary and contract-layer consistency registered on 2026-12-12 (not applied)

| ID | Status | Gap | v6.3 today | What this registration is not |
|---|---|---|---|---|
| G-45 | `PROPOSED / NOT APPLIED` | Six files under `machine/` are not declared by `machine/contract-manifest.json`, and the Tier A layering is not recorded in the contract layer | `machine/contract-manifest.json` declares 9 resources (7 machine files plus `AGENTS.md` and `llms.txt`) while `machine/` tracks 14 files. A local, reversible layering was applied on 2026-12-12: `machine/registered-gaps.json` and `machine/mirror-blocklist.json` stay in Tier A because `AGENTS.md` and this register reference them; `machine/contracts/catalog-entry.json` and `machine/contracts/verification-record.json` (both `PROPOSED / NOT APPLIED`), `machine/guard-waivers.json` and `machine/historical-re-review-urls.json` (no Tier A reference) are excluded | Not a decision to declare the six files in `contract-manifest.json`; not a publication-scope decision; not a change to the manifest `include` / `exclude` sets; not a claim that the two retained files are declared contract resources |
| G-46 | `PROPOSED / NOT APPLIED` | The §28.0 red-line table names two columns that do not exist in the specification's own DDL | §28.0 writes `usage_claims.showcase_opt_in` and `items.showcase_opt_in`; the §28.2.1 DDL uses `downstream_showcase_opt_in` and `author_showcase_opt_in`, and the §16.1 `items` table has no `showcase_opt_in` column. The string `showcase` occurs six times in the whole specification, all inside §28 | Not an edit to the v6.3 body; no table is created or altered; not a decision between adding the columns and correcting the references; §28.0's wording must not be read as an executable contract until that decision is made |
| G-05-e1 | `PROPOSED / NOT APPLIED` | The rule that separates `addon_kind='template'` from `game_kind='template'` is deliberately not fixed in the specification body | The §2.2 v6.2 boundary note states the two are semantically adjacent, that the adoption batch must fix the decision rule (playable gameplay decides), and that the body does not fix it and only registers the ambiguity. G-05 covers browse-view indistinguishability only, not the classification rule | Not an edit to the v6.3 body; not a reclassification of any record; no new item type (`item_type` stays `game` / `asset` / `addon` / `skill`); does not replace G-05 |
| G-47 | `PROPOSED / NOT APPLIED` | `usage_claims` implementation columns, constraints and trigger do not match §28.2.1 | Measured on 2026-12-12 by running the migration chain to head in a temporary database (exit 0, 46 tables in `public`) and comparing column by column: the implementation lacks 15 §28.2.1 columns (`entity_id`, `project_url`, `project_name`, `project_repo_host`, `project_ref`, `declarant_subject`, `origin`, `state`, `downstream_showcase_opt_in`, `author_showcase_opt_in`, `showcase_note`, `evidence`, `author_decided_at`, `author_decision_reason`, `notified_at`) and carries 10 implementation-only columns; `item_type` is `TEXT`, not the native `item_type` ENUM; `claim_status` (3 values) and `claim_state` (5 values) coexist in one database and `usage_claims.status` uses the former; the unique constraint is `uq_usage_claim UNIQUE (downstream_url, item_type, item_id)` with no `origin` dimension, no `deleted_at IS NULL` predicate and no state filter, so it is stricter than `uq_claim_once` and blocks re-registration after withdrawal or rejection; the `check_showcase_claims` trigger does not exist, so `3012` has no database backstop; `author_confirm(consent=True, public_case=True)` sets `public_case` without asking the declarant, and one boolean carries both specification switches; `MODELS` maps only `game` / `asset` / `skill`, so `addon` cannot be declared | Not an edit to the v6.3 body; no table, column or migration is created or changed; not a decision between adding columns to the specification and adding them to the implementation; not a claim that `3012` is bypassed in the application layer — that path was not executed |

### Evidence boundary for this registration

G-45 and G-46 were read from the tracked files themselves. G-47's column comparison was produced
by running `alembic upgrade head` against a temporary database inside the local loopback Postgres
container and querying `information_schema.columns`, `pg_constraint`, `pg_trigger` and `pg_enum`;
the temporary database was dropped afterwards. The application-layer statements in G-47 are read
from `apps/api/app/services/showcase.py` and `apps/api/app/models/entities.py`; the service path was
not executed. No publication, no push, no deployment and no contact with any third party.

`machine/registered-gaps.json` does **not** yet carry `specTextGaps` entries for G-45, G-46,
G-05-e1 or G-47: that ledger is now a published Tier A file, so adding entries to it is a
publication-visible change and awaits an owner decision.

**Ledger sync recorded on 2026-12-14.** The owner decided to add `specTextGaps` entries for
G-45, G-46, G-05-e1 and G-47; they were added on 2026-12-14 with status `PROPOSED_NOT_APPLIED`.
The 2026-12-12 sentence above records the state on that date and is deliberately not rewritten.
All four items stay `PROPOSED / NOT APPLIED`: G-46's specification text was applied in v6.4, but
its validator and regression batch has not landed.

### Chosen direction recorded on 2026-12-13 (not applied)

The owner accepted the recommended directions on 2026-12-13. G-46's specification text is now applied in v6.4; the validator and regression batch is still pending, so its status stays `PROPOSED / NOT APPLIED` until that batch lands. G-05-e1 and G-47 are not applied. The v6.3 body, the
table structures and the implementation are unchanged, and no version bump or erratum has been
issued.

| ID | Chosen direction | Why | Still undecided |
|---|---|---|---|
| G-46 | **A — correct the references.** §28.0 names `usage_claims.downstream_showcase_opt_in` and `usage_claims.author_showcase_opt_in`; the `items.showcase_opt_in` reference is dropped and replaced by an explicit sentence that author consent is recorded per claim, not per item | §28.2.1 DDL, the `idx_claims_showcase` index, the `check_showcase_claims` trigger and both endpoint bodies already agree on the claim-level two-switch model; §28.0 is the only outlier. Adding an item-level column would create two overlapping author switches | Whether the correction ships as a version bump or as a dated erratum |
| G-05-e1 | **A + B — write the rule into the body, fail closed, and make the two kinds distinguishable.** `game_kind='template'` requires playable-gameplay evidence (README gameplay description or a playable entry); without it the record goes to `addon_kind='template'`. The §16.1 projection and the search filters must distinguish the two | §2.2 already states the rule and says the adoption batch must make it explicit; the criterion is subjective, so it needs an evidence requirement in the fail-closed direction; §2.2 also requires distinguishability, which closes the existing G-05 | Same versioning question; the exact evidence artefacts |
| G-47 | **A — align the implementation to §28.2.1.** The migration adds the 15 missing columns, `item_type` becomes the native ENUM, `status` moves to `state`, the unique constraint becomes `uq_claim_once`, and the `check_showcase_claims` trigger is added; the service splits `public_case` into two switches and `MODELS` gains `addon` | The 15 specification columns carry semantics the implementation's 10 columns lose or duplicate (`origin` for the P1/P2/P3 paths, `evidence` for internal-only fingerprint results, `notified_at` for author-notification dedup, `project_ref`, `declarant_subject`, the decision audit columns). Option B would relax the specification to fit the implementation | `claim_status` vs `claim_state` (N-2); the backfill strategy for the five NOT NULL columns; whether `author_id` is kept as an explicit denormalisation |

---

## 4.4 Attribution-text gaps registered on 2026-12-14 (not applied)

These two items come from a read-only reading of the tracked v6.4 body on 2026-12-14. No
specification text, no implementation, no validator and no regression test was changed.

| ID | Status | Gap | v6.4 today | What this registration is not |
|---|---|---|---|---|
| G-48 | `PROPOSED / NOT APPLIED` | §19.6's attribution template carries a single `{SPDX}` slot, which is undecidable once a record holds several licence facets | §19.6 fixes the deterministic template `"{title}" ({year}) by {copyrightHolder}, licensed {SPDX}, {canonicalUrl}` and two acceptance checklists require `attribution.txt` to be verbatim identical to `suggestedCitation`. Since v6.2 the contract splits the licence into five mandatory facets (`license_code` / `license_media` / `license_font` / `data_freedom` / `name_risk_note`); `license_media` may hold `unlicensed` / `non-free` / `mixed` and `license_font` may hold `not-applicable`. G-02's impact column already names `attribution export §19`, but §19.6 was not updated with it, so a record whose code is MIT and whose media is CC-BY-SA-4.0 has no rule that says which value fills the slot | Not an edit to the v6.4 body; not a decision between a composite SPDX expression, a strictest-facet rule and per-facet lines; not a change to any checker; not a claim that any attribution text is generated or served today |
| G-49 | `PROPOSED / NOT APPLIED` | A static read-only catalogue has no carrier for the `attribution.txt` artifact | §19.6 defines `attribution.txt` as the public endpoint `GET /items/{type}/{id}/attribution.txt` (`text/plain`, distributable with the package) and §19.7 requires it to return 410 after a DMCA takedown. A static read-only catalogue with no accounts, no submissions and no API has no endpoint, so the artifact has no carrier; the catalogue publishes metadata only and carries 0 items | Not an edit to the v6.4 body; not a decision to publish per-item `attribution.txt` files on the site; not a claim that any endpoint exists; not a change to the public catalogue, which stays at 0 items |

### Proposed direction for G-48…G-49 (PROPOSED, not adopted)

For G-48, generate one line per licence facet in the fixed order `code` → `media` → `font`, omit a
line whose facet value is `not-applicable`, write `unlicensed` / `non-free` / `mixed` verbatim, keep
`data_freedom` and `name_risk_note` out of the attribution text, and let the primary facet decide
`suggestedCitation` through the single existing implementation function rather than a second copy.
The "verbatim identical" acceptance items would then become "first line identical". A composite
SPDX expression and a strictest-facet rule were considered and rejected in the draft: `AND` means
one work under two licences, while these facets cover different scopes.

For G-49, carry attribution in the catalogue entry itself (`suggestedCitation` plus the full
`attribution.txt` body as an entry field) and leave the standalone per-slug `attribution.txt` file
to the package-publication stage, because the specification defines that artifact as distributable
with the package. The §19.7 410 semantics would be equivalent to removing the entry from the
projection.

### Evidence boundary for this registration

Both items were read from the tracked v6.4 body (§19.6, §19.7, the two acceptance checklists and the
§2.4 facet definitions) and from the tracked implementation file
`apps/api/app/core/licensing/policy_v61.py`. That file's `_side(kind)` returns `assets` only for
`asset` / `assets` and `code` for everything else, so `addon` reaches the code side through the
fallback and is not listed in that file's `CODE_KINDS`; the function was read, not executed. The
detailed wording draft exists as an internal, unpublished and untracked file that is not part of
the public surface and is therefore not named here. No specification edit, no implementation
change, no validator change, no regression test, no publication, no push and no deployment.

`machine/registered-gaps.json` now carries `specTextGaps` entries for G-48 and G-49, added on
2026-12-14 with status `PROPOSED_NOT_APPLIED`; they document gaps only and are not contract fields.
On the same date the owner also decided to add the four entries that §4.3 recorded as unsynced, so
the ledger now carries G-45, G-46, G-05-e1 and G-47 as well.

---

## 5. Release-scope items (separate erratum)

The owner selected a conservative **"contracts-first" publication boundary**: the public
repository should carry the machine-readable and human-readable contract layer, while the
site's visual expression and brand artwork stay outside the public repository. This is
documented, with its conflicts and its effective date, in
[`RELEASE_SCOPE_ERRATUM.md`](RELEASE_SCOPE_ERRATUM.md). It is deliberately **not** folded
into this data-model register: it concerns publication scope, not the v6.1 contract.

---

## 6. Required order

1. **G-07 / G-08 / G-09** — licence contract first. Without a consistent whitelist the
   catalogue gate rejects real sources or admits unsafe ones.
2. **G-01 / G-02 / G-03 / G-04** — data-model erratum, with `schema` / `endpoints` /
   `enums` / `mcp` / RV updates and new regression tests.
3. **G-11 / G-12** — comparison set, specification-only.
4. **G-14 → G-16** — real entries, compatibility query, offline sample pack.
5. **G-17 / G-18** — runtime and remaining engineering batches.

Every step produces its own dated commit and its own full validator run. A partially
applied item stays `PROPOSED`; nothing here is described as shipped.

---

## 7. 中文摘要

本登记表**不是规格书修订**，逐条记录外部生态评估与产品评估发现的规格缺口，状态一律为
「已登记 / 未实施」。规格书 v6.1 仍是唯一事实来源，正文未被本文件改动。

最紧急的两组：**G-07** 许可证白名单必须先决定 CC-BY-3.0 / CC-BY-SA-3.0 / OGA-BY-4.0
与 GPL `only`/`or-later` 是否收录，否则会系统性拒掉 OpenGameArt、Game-icons 等真实源；
**G-02** 必须把代码、美术音频、字体、数据自由度、名称风险拆开，否则单一
`license_spdx` 会把「代码开源、资源并不自由」显示成一条开源游戏。**G-01** 引擎插件
缺少一等类型是当前模型最明显的缺口。第 29 章对标集、发行目的地字段、引擎枚举补全等
均已登记。

任何合同变更必须走**公开、带日期、升版本**的正式勘误，并同步校验器与回归测试；
绝不放宽检查器来消除差异。发布范围（只公开契约）另见 `RELEASE_SCOPE_ERRATUM.md`，
与本合同登记表分开处理。真实可送达的侵权/联系邮箱仍缺，属 `BLOCKED`，不会编造。

本轮另行登记 **G-20**（`source_probes`）：目录层迁移已实现该表，作为 L2 表扩展写入本登记表与 `machine/registered-gaps.json`，待 v6.2 追认。v6.1 正文未改，公开声明仍是规格书 40 张表 + 1 张已登记扩展，不得写成「规格书已有 41 张表」，也不得把 v6.2 草案当作已生效。

2026-11-30 另登记 **G-21**（§1.2 技术栈锁定与实现锁文件/镜像漂移）与 **G-22**（第十五章 P0-4 引用 `RV-6.1…6.5`，但第六章没有对应 RV 定义行；上线就绪度审计曾记为附录 F）。二者均为 `PROPOSED / NOT APPLIED`。建议补丁写在 `SPEC_V6.2_DRAFT.md`，状态仍是 **RELEASE CANDIDATE — NOT IN FORCE**。不改 v6.1 正文，也不把实现降级去迁就 §1.2。

同日的第四批实践验证新增 **G-23**（规范引用的镜像域名黑名单文件不存在且未找到实现读取）、**G-24**（SPDX 表达式与分面/文件级证据模型）、**G-25**（外部运行依赖自由度与引擎兼容矩阵）、**G-26**（默认发行单元及必需/可选/排除组件作用域）。四者均为 `PROPOSED / NOT APPLIED`，没有把实验字段写成 v6.1 合同，也没有借“可选/排除”标签放宽 NC/ND 硬闸。

第五批新增 **G-27**（Agent 采用的真实资源角色、五类权限、依赖自由度、覆盖矩阵，以及 Skill 形状／MCP manifest／运行验证分离）。状态同为 `PROPOSED / NOT APPLIED`；`agent_adoption` 仅是内部实验，不是新增公开类型、安全评分或可直接安装声明。

2026-12-07 更新：**G-23** 已实施（`docs/mirror-blocklist.md` 存在、有所有者声明与整数版本、有机器导出 `machine/mirror-blocklist.json`、失败关闭、Makefile 闸门与回归测试），状态由 `PROPOSED / NOT APPLIED` 改为 `DONE`。RV-28.13 未覆盖，因为其 `project_url` 入库路径属于第二十八章用法声明面，而该面无实现。同日 **G-40**（核验读取窄例外）状态为 `DONE`：窄例外已于 2026-12-07 获批准（单文件、只读、限速、记录 commit 与观测时间、不镜像、不发现新条目）；仓库中没有任何 fetcher 实现，也不构成对 §11.1 的修订、不允许树或资产读取、不允许发现新条目。

同日登记 **G-41**（权重许可与生成物权利无法用单一许可字段表达）、**G-42**（地域限制无字段）、**G-43**（月活等规模阈值无字段）、**G-44**（「可用于作品但资产本身不得再分发」无法表达，且站点标签可能与许可页不一致）。四条均为 `PROPOSED / NOT APPLIED`，本轮只登记，不改规格书正文、不改校验器、不改许可白名单（G-07 仍决定收录）。证据来自 2026-12-08 的只读核验：未 clone、未安装、未执行任何仓库代码，未运行任何模型，本机无 GPU。已核实项与 **UNVERIFIED** 项在 4.2 节逐条标注；TRELLIS 权重许可、KayKit 许可、Poly Pizza 许可、Sketchfab CC 变体清单、Poly Haven 的 CC0 声明页、Kenney logo 条款均标注为未核实，不得当作已核实使用。`machine/registered-gaps.json` 的 `specTextGaps` 已于 2026-12-08 追加 G-41…G-44 四条记录，status 均为 `PROPOSED_NOT_APPLIED`；它们只是缺口记录，不是合同字段、不构成法律意见，也不主张任何模型、权重或生成物可商用。

2026-12-12 登记 **G-45**（`machine/` 下 6 个文件未被 `contract-manifest.json` 声明，Tier A 分层未在契约层记录；本地可逆分层已于同日完成）、**G-46**（§28.0 红线表引用 `usage_claims.showcase_opt_in` 与 `items.showcase_opt_in`，两者在规格自身 DDL 中都不存在）、**G-05-e1**（`addon_kind='template'` 与 `game_kind='template'` 的判定规则规格明写不在正文定死）与 **G-47**（`usage_claims` 实现缺 15 列多 10 列、`item_type` 非原生枚举、双枚举同库、唯一约束严于 `uq_claim_once`、`check_showcase_claims` 触发器缺失、双 opt-in 实际单边、`addon` 无法声明）。四条均为 `PROPOSED / NOT APPLIED`：不改 v6.3 正文、不建表、不改表结构、不写迁移。G-47 的列比对来自 2026-12-12 在临时库跑迁移链到 head 后的逐列查询，临时库已删除；应用层语句为读码所得，服务路径未执行。`machine/registered-gaps.json` 尚未同步这四条——该账本现已是 Tier A 公开文件，是否追加属发布范围决定。

2026-12-14 登记 **G-48**（§19.6 署名模板只有一个 `{SPDX}` 槽，v6.2 五分面拆分后无法判定该填哪个分面；G-02 影响列已点名 `attribution export §19` 但 §19.6 未随之更新）与 **G-49**（`attribution.txt` 在 §19.6 被定义为公开端点产物、§19.7 要求 DMCA 下架后返回 410，而静态只读目录没有端点，该产物无载体）。两条均为 `PROPOSED / NOT APPLIED`：不改 v6.4 正文、不改实现、不改校验器、不改回归测试，公开目录仍为 0 条。证据来自对 v6.4 正文（§19.6、§19.7、两处验收清单、§2.4 分面定义）与 `apps/api/app/core/licensing/policy_v61.py` 的只读阅读；`_side(kind)` 只对 `asset` / `assets` 返回 `assets`、其余一律 `code`，`addon` 是靠兜底落到代码侧，该函数只读未执行。`machine/registered-gaps.json` 的 `specTextGaps` 已于 2026-12-14 追加 G-48、G-49 两条，status 均为 `PROPOSED_NOT_APPLIED`；同日按所有者决定，账本一并追加 G-45、G-46、G-05-e1、G-47 四条（status 均为 `PROPOSED_NOT_APPLIED`）；登记册 §4.3 中 2026-12-12 的「尚未同步」为当日状态，未被改写。

2026-12-14 状态注记（不改写登记原文）：本文件各条登记记录（含 §4.4 的 G-48/G-49 表格行、G-34「The public catalogue stays empty」与 G-35「the public catalogue stays 0」等行、以及 §7 各段）与 `machine/registered-gaps.json` 的 `specTextGaps` 条目里，凡写「公开目录为空 / 0 条 / stays empty / stays 0 / carries 0 items」之处，均为登记当时的当日状态，原文一律保留未改。2026-12-14 稍后的上架批次已把公开目录变为 **4 条**（game 1 / asset 2 / skill 1），四条均为项目自有、已获授权、已审核的条目，只发布元数据，不含包 URL、下载端点或包哈希；被发现的候选不列入公开目录，也不计入公开规模。G-48 与 G-49 的状态仍为 `PROPOSED / NOT APPLIED`：本次上架没有改 v6.4 正文、没有改校验器、没有改回归测试；G-49 描述的「静态只读目录没有端点、`attribution.txt` 无载体」依然成立，因为上架只发布了元数据投影，没有为该产物提供任何载体。
