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
> **Status note (2026-12-15).** The sentence above records the state on 2026-12-13 and is
> deliberately not rewritten. The operative specification advanced to v6.5 on 2026-12-15
> (`docs/SPEC_ERRATUM_2026-12-15.md`). §4.5 below registers the licence-contract gaps found
> on that date.
>
> **Status note (2026-12-16, v6.33).** The note above records the state on 2026-12-15 and is
> deliberately not rewritten. The operative specification advanced to **v6.33** on 2026-12-16
> (`docs/SPEC_ERRATUM_2026-12-16-05.md`); the specification link in the first paragraph still
> names v6.4 and is likewise a historical statement. The v6.33 pointer batch rewrote **no** gap
> row in this register.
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

### Status note for G-20 recorded on 2026-12-15 (label drift; row not rewritten)

The row above carries `REGISTERED_IMPLEMENTED_PENDING_V62`, and the §0 legend defines that label as
「present in the private reference implementation … **not** in the v6.1 body; v6.2 has not been
adopted」. v6.2 **was** adopted on 2026-12-05 (see the adoption status note at the top of this
file), so the label no longer describes the state. The row's substance is unchanged: `source_probes`
is a registered L2 extension, the v6.x body does not list it as a contract table, and the alignment
checkers still treat it as an explained extra. Only the label's premise is stale.

---

## 2. Licence-contract gaps

| ID | Gap | Detail | Required action | Priority |
|---|---|---|---|---|
| G-07 | Whitelist excludes real sources | OpenGameArt and Game-icons.net are largely CC BY / BY-SA **3.0**; F-Droid / OGA-BY variants and GPL `only` vs `or-later` are not consistently handled | Decide, in the specification, whether CC-BY-3.0, CC-BY-SA-3.0, OGA-BY-4.0 and both GPL variants are admitted; then update `licenses` (§16.2), §11.1 admission policy and the compatibility table together | **P0 — must precede any catalogue work** |
| G-07-e1 | §16.2 精确白名单 vs 宽松 §11.1 口径未对齐 | 2026-12-06 宪法 v1.1 逐条回测 trust-list 7311 条，1,335 条 `license_not_admitted_16_2`（有 SPDX token 但不在 §16.2 精确集合，多为 legacy SPDX / in_11_1_not_exact_16_2）。不当事故，但属已知口径差异，不应留到下次回测再暴露 | 按 G-07 决定统一 `licenses`(§16.2) 与 §11.1 admission policy；回测脚本 `audit_constitution_full.py` 已用 review_item 的 extracted_tokens 权威解析，不再对原文正则 | 随 G-07 一并排期 | P0 |
| G-08 | §11.1 ↔ §16.2 appear inconsistent | The earlier review called this a "table conflict"; measurement showed it is a policy summary versus the `licenses` table structure, plus a wrong cross-reference | Cross-reference was corrected to `16.2 licenses` in batch R10. A real policy/table parity test still needs to be added so the two cannot drift | P1 |
| G-09 | NC material has no default exclusion | Freesound offers CC-BY-NC 4.0 among its options; a default filter must be able to exclude NC | Add an explicit NC exclusion rule to the admission filter contract, with a test | P1 |
| G-10 | Shader licence class | Shaders are code, not CC art | State in the content policy that shaders are reviewed under a code licence | P2 |

### Status note for G-10 recorded on 2026-12-15 (substance already satisfied; row not rewritten)

The row asks to 「state in the content policy that shaders are reviewed under a code licence」. That
statement is already in the operative specification: §11.1 reads 「着色器等代码类素材按**代码侧**审查
（`kind=code`，见 G-10），不在素材白名单内重复列出；GPL / LGPL / AGPL / MPL 在 §16.2 中
`acceptable_for_assets = false`」. The v6.6 adoption note for G-51 records the same rule as the reason
the asset row of the §11.1 summary lists no copyleft identifier. The row keeps its historical text;
this note records that the requested statement exists.

### Status note for G-07 and G-07-e1 recorded on 2026-12-16 (rows not rewritten)

**The register contradicted itself about G-07, and this note reconciles it.** The adoption status
note at the top of this file records that **G-07 (licence whitelist) is `ADOPTED in v6.2`** as of
2026-12-05. The §2 row above still asks to 「decide, in the specification, whether CC-BY-3.0,
CC-BY-SA-3.0, OGA-BY-4.0 and both GPL variants are admitted」, §6's required order still lists
G-07 first, and §7's Chinese summary still calls it 最紧急. All three are historical text and are
**not rewritten**; this note records which side the tree actually supports.

**Evidence that the decision was made and applied.** The operative v6.33 body's §16.2 carries the
change note 「v6.2 变更说明（G-07 白名单扩容）」 and its 28-row table contains `CC-BY-3.0` and
`CC-BY-SA-3.0` (both marked `is_spdx_deprecated` — deprecation is not rejection), `OGA-BY-3.0`,
`OGA-BY-4.0`, and the `only` / `or-later` variants of GPL, LGPL and AGPL. The row's other two
required actions are in the tree as well: §11.1's admission summary was aligned row by row to §16.2
by G-51 (v6.6), and the compatibility table was covered by G-50 (v6.6) plus the 2b implementation
batch, which also added the §11.1 ↔ §16.2 parity assertion (G-08). **G-07 therefore moves to
`DONE`** under the §0 legend; its row keeps the historical text.

**G-07-e1 is not flipped here.** Its required action is the same unification of §16.2 with the
§11.1 admission policy, which G-51 and the G-08 parity test applied. What the row also records is
a measurement: on 2026-12-06 a constitution back-test over 7,311 trust-list records found 1,335
`license_not_admitted_16_2` entries — SPDX tokens that are not in §16.2's exact 28-row set. That is
the expected outcome of an exact whitelist, and the row itself says 「不当事故」. **The figure has
not been re-measured since 2026-12-06 and is not re-measured here**: the back-test script is an
internal, untracked tool and running it was not authorised. G-07-e1 therefore stays
`PROPOSED / NOT APPLIED` pending an owner decision on whether a re-run is still wanted.

**Evidence boundary.** The v6.33 body's §16.2 table, its v6.2 change note and the §11.1 summary were
read; no back-test was executed, no record was admitted or rejected, and no licence row was changed.

### G-57 applied in the specification text on 2026-12-16 (v6.34; row not rewritten)

**Owner decision on 2026-12-16.** Of the four options in the decision material, **A** is taken:
`license_compatibility.compatible` becomes nullable. B (unknown = no row) would have made the DDL
comment's `'unknown'` a dead value and broken the 「全组合 784 行」 statement; C (a second `verdict`
column) would have added a column and a second source for the same fact without answering what
`compatible` stores; D (leave it) would have left a known, certain failure for whoever seeds the
table.

**What landed in the specification.** §16.3's DDL drops `NOT NULL` on `compatible`, its `reason_code`
comment gains the missing `'same'` (step 2 produces it and `license_compat.py` returns it), and the
section gains one dated note. `docs/SPEC_ERRATUM_2026-12-16-06.md` is the erratum;
`OpenGameBase技术规格书_v6.33_公开版.md` gained a dated historical-version note and its body was
**not rewritten**.

**Verification.** `verify_spec` on v6.34: P0 0 / P1 0, P2 37, INFO 3, 166 RV, 7853 lines — the same
profile as v6.33.

**Not done in this batch.** **No migration, no ORM change and no code change**: dropping the
`NOT NULL`, moving the ORM to `Mapped[bool | None]` and re-verifying the column gate are a separate
batch. **No pointer was moved** — every validator, both READMEs, `AGENTS.md`, `CONTRIBUTING.md`,
`GOVERNANCE.md`, `docs/SPECIFICATION-en.md`, `llms.txt` and the contract layer still read v6.33.
`machine/public-manifest.json` and `machine/registered-gaps.json` are **not** synchronised.

**Limits.** The conflict is latent today because nothing reads or writes the table; that statement
was established by content search over `apps/` and `scripts/` only — `internal/` (untracked) and
`deploy/` were **not** searched. §16.4's `GET /api/v1/licenses/check-compatibility` and
`POST /api/v1/items/compatibility` have no route, so the module's declared public surface is not
implemented. G-57's row keeps its historical `PROPOSED / NOT APPLIED` text.

### G-57 implementation batch landed on 2026-12-16 (rows not rewritten)

**What landed.** New migration `apps/api/alembic/versions/0017_license_compat_compatible_nullable.py`
chains after `0016_points_ledger_delta_check` and runs
`ALTER TABLE license_compatibility ALTER COLUMN compatible DROP NOT NULL`; its downgrade re-adds the
constraint and fails closed if NULL rows exist. `app/models/schema_v61.py` moves the column to
`Mapped[bool | None] = mapped_column(Boolean)`. No column, table, index, trigger or row is touched.

**The column gate needed no expectation change.** `tests/unit/test_orm_migration_columns.py`'s
`_final_specs()` already replays `ALTER COLUMN … DROP NOT NULL` / `SET NOT NULL`, so the DB side and
the ORM now agree and `NULLABILITY_MISMATCH_ALLOWED` stays **empty** — the difference was eliminated,
not allowlisted.

**A different expectation did move.** `tests/unit/test_points_ledger_delta_check.py` pinned the
migration-chain head to `0016_points_ledger_delta_check`; the head is now
`0017_license_compat_compatible_nullable`. The assertion keeps its strength (exactly one head, and
the head is named) and the method was renamed `test_chain_has_exactly_one_head`, because the old
name would have asserted a 0017 head.

**Mutation backtest.** Three mutations, each turning the two relevant files red, with both restored
byte-identically (SHA-256 verified): the migration's upgrade turned into a no-op; the ORM reverted
to `nullable=False`; and `down_revision` pointed at `0015` (two heads).

**Verification.** Gate 29/29. `check_alignment --strict`: **ALL ALIGNED**, PG tables 41 / migrations
43 — the new migration creates no table. `tests/unit` 1381 passed / 1 xfailed / 9 subtests, run
without `PYTHONPATH`.

**Limits.** The migration was **not executed**: there is no PostgreSQL on this host, so nothing here
proves the chain upgrades, that the constraint is actually dropped, or that a NULL row is accepted at
runtime. **No checker compares the specification's DDL column nullability against the migrations**:
`test_orm_migration_columns` compares migration ↔ ORM, and `check_alignment`'s schema check compares
table and column **names**; a content search over `scripts/` and `tools/` for nullability terms
returns nothing relevant. A drift between §16.3's DDL and the migration would therefore not go red.
The table still has no reader, no writer and no seed. **No pointer was moved** — every validator and
document still reads v6.33.

### v6.34 pointers moved on 2026-12-16 (rows not rewritten)

The pointer batch for `OpenGameBase技术规格书_v6.34_公开版.md` has landed. **No contract change**:
41 tables / 67 endpoints / 78 error codes / 26 enum types / 7 MCP tools / 166 RV.

**Validators and tests.** `tools/verify_spec.py`, `tools/check_alignment.py`,
`scripts/check_enums.py`, `scripts/check_error_codes.py`, `scripts/check_docs_i18n.py`,
`scripts/check_legal_guard.py` and `scripts/check_brand_guard.py` now read v6.34;
`scripts/render_spec_html.py` moved with them (13 occurrences), so its integrity landmark is
`文档结束（v6.34 公开版）。`. Eight unit tests moved their `SPEC` path or their version reference, and
`tests/unit/test_v62_review_isolation.py` gained the v6.33 → v6.34 step in its adoption chain.
`scripts/build_agent_layer.py` now names v6.34 as source, authority and `specVersion`; `llms.txt`
moved with them.

**Documents.** `AGENTS.md` (7 live pointers, plus an appended v6.34 adoption note),
`CONTRIBUTING.md`, `GOVERNANCE.md`, `docs/SPECIFICATION-en.md`, `docs/README.md`,
`docs/ECOSYSTEM_TAXONOMY.md`, `docs/ENGINEERING_STATUS.md` and `docs/LEGAL.md` carry v6.34. The
**historical** dated notes are **not rewritten**: `AGENTS.md`, `NOTICE` and both READMEs each gained
a new dated note instead.

**Published surface.** `site/index.html` (20, EN **and** ZH i18n), `site/legal.html` (2),
`site/license.html` (2), `site/spec.html` (2), `site/assets/app.js` (5) and
`site/assets/ogb-social.svg` (2) moved to v6.34, and `scripts/build_site.py` regenerated the 26
built copies in `docs/`.

**OG card.** `site/assets/ogb-social.png` was re-rendered from the v6.34 SVG and **visually
compared** before overwriting: the only difference is `v6.33` → `v6.34`; fonts, grid, mark and
colours are identical. `docs/assets/ogb-social.png` and `brand/x/04-link-card-1200x630.png` carry
the same SHA-256.

**Internal prototype.** `internal/web/assets/app.js` (22 occurrences) and the seven page footers
moved to v6.34; `internal/web/spec-zh.html` was regenerated by the renderer (v6.34, 7853 source
lines, 29 chapters, 13 appendices).

**Brand.** `brand/tools/render-x-kit.mjs` moved (`V6.33` × 3, `v6.33` × 2) and the kit was re-run:
all 15 copy fields are within X limits and the three version-bearing images were **visually
verified** (`V6.34` / `v6.34`, monospace face intact, no overflow). `brand/x/`'s five PNGs and
`copy-paste.txt` were overwritten.

**Stale version references corrected (flagged, not silent).**
`apps/api/app/services/manifest_fetch.py` (two lines), `tests/unit/test_manifest_fetch.py` and
`tests/unit/test_cases_batch3.py` named v6.33 and were moved to v6.34.

**Tier A.** `machine/public-manifest.json` include grows 124 → **126**:
`OpenGameBase技术规格书_v6.34_公开版.md` and `docs/SPEC_ERRATUM_2026-12-16-06.md`, with a dated
note. Every include entry resolves. `machine/registered-gaps.json` is **still not** synchronised —
the owner reserved it.

**Verification.** `check_alignment --strict`: **ALL ALIGNED**. `verify_spec` on v6.34: P0 0 / P1 0,
P2 37, INFO 3, 166 RV, 7853 lines. `build_agent_layer --check`: 6 files current, 9 manifest
resources verified. Full gate: **29/29 exit 0**. `tests/unit`: **1381 passed, 1 xfailed, 9 subtests**,
run without `PYTHONPATH`. `packages/shared_schemas`: 10 passed.

**Mutation back-test.** Five mutations (published version string reverted in `site/spec.html` and
`site/index.html`, built copy drifted in `docs/index.html`, Tier A include pointed at a missing
specification, contract layer left at v6.33) each turned at least one gate red, and every mutated
file was restored **byte-identically** (SHA-256 verified).

**Residual `v6.33` references are historical, not stale.** Dated notes in `AGENTS.md`, `NOTICE`, both
READMEs and the errata; this register's own rows; the retained v6.33 specification body and its
rendered copy; `machine/public-manifest.json`'s accumulated note and its retained v6.33 include
entry; `tools/verify_report.json`'s `first_version` array;
`tests/unit/test_v62_review_isolation.py`'s adoption chain; and one illustrative code comment in
`scripts/check_gap_register_status.py`. `site/`, `brand/`, `apps/`, `packages/`, `.github/`,
`CONTRIBUTING.md`, `GOVERNANCE.md` and `llms.txt` hold **no** v6.33.

**Limits.** `machine/registered-gaps.json` is not synchronised. Nothing was run against a database:
this machine has no PostgreSQL, so migration `0017` is still unexecuted. Nothing was deployed; the
live VPS still serves the previously uploaded `site/`.

### G-53 applied in the specification text on 2026-12-16 (v6.35; row not rewritten)

**Owner decision on 2026-12-16.** Follow the recommended path: first run the bounded read-only
check on the FSF Free Software Directory for the four rows; take **B** where a positive
determination exists, and **D** where it does not. C and E are not taken; A is acceptable only with
a semantic comment.

**The check came back split.** `Category:Free license` was read in full (HTTP 200, 38,989
characters). `License:LGPL-2.0-only` carries `wgCategories: ["License", "Free license"]` and
`License:LGPL-2.0-or-later` carries `Free license`; both appear in that category listing. The
`License:CC-BY 3.0` page does **not** exist (`wgArticleId: 0`, `wgCurRevisionId: 0`), and neither
`CC-BY-3.0` nor `CC-BY-SA-3.0` appears in the listing. The FSF Various Licenses List has no entry
for any of the four identifiers — its `#ccby` / `#ccbysa` anchors cover the **4.0** versions only,
and its LGPL entries are `LGPLv2.1` and `LGPLv3`.

**What landed in the specification.** §16.2's DDL changes `is_fsf_free` from
`BOOLEAN NOT NULL DEFAULT FALSE` to `BOOLEAN`, with a three-state comment: TRUE = a source was read
and says the licence is free; FALSE = a source was read and says it is not; NULL = no positive
source was found. The section gains one dated note. `docs/SPEC_ERRATUM_2026-12-16-07.md` is the
erratum; `OpenGameBase技术规格书_v6.34_公开版.md` gained a dated historical-version note and its
body was **not rewritten**.

**Verification.** `verify_spec` on v6.35: P0 0 / P1 0, P2 37, INFO 3, 166 RV, 7855 lines.

**Not done in this batch.** **No migration, no ORM change, no seed change.** Dropping the
`NOT NULL`, moving the ORM to `Mapped[bool | None]`, and the seed's new values — TRUE for the two
LGPL-2.0 rows on the Directory's evidence, NULL for the two CC 3.0 rows — are a separate batch.
**No pointer was moved**: every validator and document still reads v6.34.
`machine/public-manifest.json` and `machine/registered-gaps.json` are **not** synchronised.

**An inconsistency this batch deliberately did not resolve.** `OGA-BY-3.0` / `OGA-BY-4.0` are **not**
among the four rows, so they keep `FALSE` — but they sit in exactly the same 「no positive source」
condition that now maps to `NULL` for the two CC 3.0 rows. After the implementation batch the table
would therefore encode one situation two ways. Whether to extend the NULL treatment to them is an
owner decision and was **not** taken here.

**Limits.** The Directory's two CC 3.0 pages could not be read in full: the fetcher returned a
truncated response, so for `CC-BY-SA-3.0` the page's own categories are **unverified** — only its
absence from the fully-read `Category:Free license` listing is established. `?action=raw` is refused
by the server (HTTP 403 on the query string), so that route was abandoned rather than retried.
SPDX `license-list-data` was **not** re-read today; the 2026-12-15 reading recorded in the seed
comment stands. G-53's row keeps its historical `PROPOSED / NOT APPLIED` text.

### G-53 implementation batch landed on 2026-12-16 (rows not rewritten)

**What landed.** `apps/api/alembic/versions/0001_baseline.py` moves `licenses.is_fsf_free` to
`BOOLEAN`, and the seed writes the three-state values — `TRUE` for `LGPL-2.0-only` /
`LGPL-2.0-or-later`, `NULL` for `CC-BY-3.0` / `CC-BY-SA-3.0` — with the sources recorded in the seed
comment. New migration `0018_license_fsf_free_nullable` chains after `0017`, runs
`ALTER TABLE licenses ALTER COLUMN is_fsf_free DROP NOT NULL` and the two UPDATEs; its downgrade
restores `FALSE` for the four rows and re-adds `NOT NULL`. `app/models/entities.py` moves the column
to `Mapped[bool | None] = mapped_column(Boolean)`.

**Two test expectations moved, and one file was added.**
`tests/unit/test_licenses_seed_alignment.py` now accepts `NULL` for `is_fsf_free` — and only for
that column — and gains `test_fsf_free_three_state_rows`, which pins the NULL set to exactly the two
CC 3.0 rows and the two LGPL-2.0 rows to `TRUE`. `tests/unit/test_points_ledger_delta_check.py`'s
chain-head assertion moves to `0018`.

**A gap the column gate cannot cover, and what closes it.** Because the baseline already creates the
column nullable, deleting `0018`'s `DROP NOT NULL` leaves the chain's final state nullable, so
`test_orm_migration_columns` stays green — while an existing database would fail the upgrade. CI has
no PostgreSQL, so nothing would catch it. New `tests/unit/test_license_fsf_free_nullable.py`
(5 assertions) pins the statement statically, following the `0016` precedent.

**Mutation backtest.** Five mutations, each turning the relevant files red, with every file restored
byte-identically (SHA-256 verified): `0018`'s `DROP NOT NULL` removed; `SET_TRUE`'s id list altered;
the ORM reverted to `nullable=False`; the seed's `CC-BY-3.0` put back to `FALSE`; and
`down_revision` pointed at `0016` (two heads).

**Verification.** Gate 29/29. `check_alignment --strict`: **ALL ALIGNED**. `tests/unit`
1387 passed / 1 xfailed / 9 subtests, run without `PYTHONPATH`; `packages/shared_schemas` 10 passed.
One earlier run reported `test_usage_audit.py::test_concurrent_writers_preserve_one_valid_chain`
failing with `PermissionError`; that file touches none of the changed paths, it passes three times in
isolation and passes in a repeat full run — it is the pre-existing concurrency file-lock flake, not a
regression from this batch.

**Limits.** The migration was **not executed**: there is no PostgreSQL on this host, so nothing here
proves the chain upgrades, that the constraint is dropped, or that the UPDATEs land. The
`CC-BY-SA-3.0` Directory page could not be read in full, so its own categories are **unverified** —
only its absence from the fully-read `Category:Free license` listing is established.
`OGA-BY-3.0` / `OGA-BY-4.0` still carry `FALSE` under the same 「no positive source」 condition that
now maps to `NULL`; that inconsistency is **not** resolved here. **No pointer was moved** — every
validator and document still reads v6.34.

### v6.35 pointers moved on 2026-12-16 (rows not rewritten)

The pointer batch for `OpenGameBase技术规格书_v6.35_公开版.md` has landed. **No contract change**:
41 tables / 67 endpoints / 78 error codes / 26 enum types / 7 MCP tools / 166 RV.

**Validators and tests.** `tools/verify_spec.py`, `tools/check_alignment.py`,
`scripts/check_enums.py`, `scripts/check_error_codes.py`, `scripts/check_docs_i18n.py`,
`scripts/check_legal_guard.py` and `scripts/check_brand_guard.py` now read v6.35;
`scripts/render_spec_html.py` moved with them (13 occurrences), so its integrity landmark is
`文档结束（v6.35 公开版）。`. Eight unit tests moved their `SPEC` path or their version reference, and
`tests/unit/test_v62_review_isolation.py` gained the v6.34 → v6.35 step in its adoption chain.
`scripts/build_agent_layer.py` now names v6.35 as source, authority and `specVersion`; `llms.txt`
moved with them.

**Documents.** `AGENTS.md` (7 live pointers, plus an appended v6.35 adoption note),
`CONTRIBUTING.md`, `GOVERNANCE.md`, `docs/SPECIFICATION-en.md`, `docs/README.md`,
`docs/ECOSYSTEM_TAXONOMY.md`, `docs/ENGINEERING_STATUS.md` and `docs/LEGAL.md` carry v6.35. The
**historical** dated notes are **not rewritten**: `AGENTS.md`, `NOTICE` and both READMEs each gained
a new dated note instead.

**Published surface.** `site/index.html` (20, EN **and** ZH i18n), `site/legal.html` (2),
`site/license.html` (2), `site/spec.html` (2), `site/assets/app.js` (5) and
`site/assets/ogb-social.svg` (2) moved to v6.35, and `scripts/build_site.py` regenerated the 26
built copies in `docs/`.

**OG card.** `site/assets/ogb-social.png` was re-rendered from the v6.35 SVG and **visually
compared** before overwriting: the only difference is `v6.34` → `v6.35`; fonts, grid, mark and
colours are identical. `docs/assets/ogb-social.png` and `brand/x/04-link-card-1200x630.png` carry
the same SHA-256.

**Internal prototype.** `internal/web/assets/app.js` (22 occurrences) and the seven page footers
moved to v6.35; `internal/web/spec-zh.html` was regenerated by the renderer (v6.35, 7855 source
lines, 29 chapters, 13 appendices).

**Brand.** `brand/tools/render-x-kit.mjs` moved (`V6.34` × 3, `v6.34` × 2) and the kit was re-run:
all 15 copy fields are within X limits and the three version-bearing images were **visually
verified** (`V6.35` / `v6.35`, monospace face intact, no overflow). `brand/x/`'s five PNGs and
`copy-paste.txt` were overwritten.

**Stale version references corrected (flagged, not silent).**
`apps/api/app/services/manifest_fetch.py` (two lines), `tests/unit/test_manifest_fetch.py` and
`tests/unit/test_cases_batch3.py` named v6.34 and were moved to v6.35.

**Tier A.** `machine/public-manifest.json` include grows 126 → **128**:
`OpenGameBase技术规格书_v6.35_公开版.md` and `docs/SPEC_ERRATUM_2026-12-16-07.md`, with a dated
note. Every include entry resolves. `machine/registered-gaps.json` is **still not** synchronised —
the owner reserved it.

**Verification.** `check_alignment --strict`: **ALL ALIGNED**. `verify_spec` on v6.35: P0 0 / P1 0,
P2 37, INFO 3, 166 RV, 7855 lines. `build_agent_layer --check`: 6 files current, 9 manifest
resources verified. Full gate: **29/29 exit 0**. `tests/unit`: **1387 passed, 1 xfailed, 9 subtests**,
run without `PYTHONPATH`. `packages/shared_schemas`: 10 passed.

**Mutation back-test.** Five mutations (published version string reverted in `site/spec.html` and
`site/index.html`, built copy drifted in `docs/index.html`, Tier A include pointed at a missing
specification, contract layer left at v6.34) each turned at least one gate red, and every mutated
file was restored **byte-identically** (SHA-256 verified).

**Residual `v6.34` references are historical, not stale.** Dated notes in `AGENTS.md`, `NOTICE`, both
READMEs and the errata; this register's own rows; the retained v6.34 specification body and its
rendered copy; `machine/public-manifest.json`'s accumulated note and its retained v6.34 include
entry; `tools/verify_report.json`'s `first_version` array;
`tests/unit/test_v62_review_isolation.py`'s adoption chain; and
`apps/api/alembic/versions/0017_license_compat_compatible_nullable.py`, whose docstring names v6.34
as the specification version that made `license_compatibility.compatible` nullable — a historical
statement that must **not** follow the pointer. `site/`, `brand/`, `scripts/`, `packages/`,
`.github/`, `CONTRIBUTING.md`, `GOVERNANCE.md` and `llms.txt` hold **no** v6.34.

**Limits.** `machine/registered-gaps.json` is not synchronised. Nothing was run against a database:
this machine has no PostgreSQL, so migrations `0017` and `0018` are still unexecuted. Nothing was
deployed; the live VPS still serves the previously uploaded `site/`.

### G-45 applied on 2026-12-16 (option D; row not rewritten)

**Owner decision on 2026-12-16.** Option D of the decision material: declare the two Tier A files and
record the Tier A layering **structurally** in the contract layer. C (declare all six) was rejected
because four of the six are excluded from the Tier A snapshot, so their `rawUrl` would 404 on
`opengamebase/public` — and `scripts/check_agent_layer.py` verifies only the URL **prefix**, never
reachability, so the false promise would not be caught. E (`verification-record.json`) is a separate
decision and was **not** taken here.

**What landed.** `scripts/build_agent_layer.py` declares `machine/registered-gaps.json` and
`machine/mirror-blocklist.json` (both already in the Tier A include list, so their raw URLs resolve);
the manifest's `resourceCount` goes 9 → **11**. A new `notDeclared` array records the four excluded
files with a reason each.

**Guards added, all in `scripts/check_agent_layer.py`.** `specVersion` must equal the operative
version derived from `tools/verify_report.json`'s `doc`; `authority` must name the same version; every
`notDeclared` entry must carry a path and a reason; `notDeclared` must equal the `machine/` entries of
`public-manifest.json`'s `exclude` list; and **every file under `machine/` must be declared, listed as
`notDeclared`, or be the manifest itself** — which makes the gap structurally impossible to
reintroduce silently.

**A defect this batch found and fixed.** `build_agent_layer.py` carried `"specVersion": "6.33"` —
a hardcoded string with **no `v` prefix**, so the v6.34 and v6.35 pointer sweeps' `v6.3x` replacements
never matched it and the contract layer's version stamp went two versions stale while `authority`
moved. It is now a single module constant `SPEC_VERSION` that also builds the `authority` string, and
the two assertions above bind it to the operative version.

**A second guard, in `scripts/check_brand_guard.py`.** `brand/x/04-link-card-1200x630.png` must be
byte-identical to `site/assets/ogb-social.png`, because `render-x-kit.mjs` reuses that file. During the
v6.35 pointer batch the kit was rendered **before** the OG card was refreshed, leaving a stale 04 that
no gate detected; it was caught only by comparing hashes.

**Mutation backtest.** Five mutations, each turning the intended assertion red with every file
restored byte-identically: `specVersion` regressed to 6.33; `authority` naming another version; one
`notDeclared` entry removed; a stray file added under `machine/`; and the link card altered by one
byte.

**Verification.** Gate 29/29. `check_agent_layer.py`: 30 checks, 0 failures. `check_brand_guard.py`:
13 checks, 0 failures. `tests/unit` 1387 passed / 1 xfailed / 9 subtests, run without `PYTHONPATH`.

**Limits.** `check_agent_layer.py --snapshot` was **not** exercised: no Tier A snapshot was built in
this batch, so the snapshot path's behaviour with the new assertions is unverified. The `notDeclared`
drift assertion was added on this batch's own judgement — the owner's decision named the layering
record, not the check that keeps it honest — and can be removed if unwanted. E remains open: the
published specification still names `machine/contracts/verification-record.json`, which is neither
declared nor published. G-45's row keeps its historical `PROPOSED / NOT APPLIED` text.

### G-09 closed on 2026-12-16: the explicit NC exclusion rule and its test already exist (row not rewritten)

**Owner decision on 2026-12-16.** Option A: the row's required action is already satisfied, so a dated
note records it. B (the §14.3 module-name drift) is the next batch; C (the §14.2 negative-sample set)
and D (token-based NC matching) are **not** taken now.

**The rule exists and is explicit.** `apps/api/app/core/licensing/policy_v61.py` declares
`ALWAYS_REJECT_NEEDLES = ("-nc-", "-nc", "-nd-", "-nd", "sspl", "commons-clause",
"commons clause", "all rights reserved")` plus a `custom` / `proprietary` token regex;
`evaluate_license()` runs both against the raw string **before** any kind or table decision, so an NC
licence is rejected for every `kind` with `LICENSE_NOT_OPEN_SOURCE`. The same needles back
`license_filter.parse_license_values()` (the search `license` parameter) and
`license_compat._ND_NC_NEEDLES` (§16.3 step 1). The specification states the rule in four places:
the `3002 LICENSE_NOT_OPEN_SOURCE` row, the 「不接受」 row listing `CC-BY-NC-*` / `CC-BY-ND-*`,
§11.1's rejected column with 「CC-BY-NC / ND 直接拒绝」, and §14.3's reference list.

**The test exists.** `tests/unit/test_policy_v61.py::test_still_rejected` asserts `CC-BY-NC-4.0` and
`CC-BY-ND-4.0` are not admitted; `test_auto_collect.py`, `test_auto_pipeline.py`,
`test_audit_constitution_full.py` and `test_attribution.py` exercise NC on their own paths.

**The row's premise is stale.** 「a default filter must be able to exclude NC」 no longer describes the
system: NC cannot pass admission, so no NC item can enter the catalogue and a browse or search default
has nothing to exclude, and the search parameter additionally rejects NC values outright.

**What this note deliberately does not claim.** The §14.2 negative-sample set
`scripts/fixtures/rejects/` — which the specification requires and which names 「NC 许可证」 — does
**not** exist (glob over `scripts/fixtures/**` returns nothing). That is a §14.2 obligation, not a
G-09 one, and was left to the owner (option C). The needle match is substring-based on the raw
string, so a space-separated form such as 「CC BY NC」 does not hit a needle and is rejected later
with `LICENSE_NOT_IN_SECTION_16_2` instead of `LICENSE_NOT_OPEN_SOURCE`; the item is rejected either
way (option D, not taken).

**Evidence boundary.** `policy_v61.py`, `license_filter.py`'s parser, `license_compat.py`'s needle
definition, `test_policy_v61.py` and the four specification passages were **read**; `evaluate_license`
was **not** executed in this batch and no file was changed by this note. G-09's row keeps its
historical `PROPOSED / NOT APPLIED` text.

### G-09 option B applied in the specification text on 2026-12-16 (v6.36; row not rewritten)

**What landed.** §14.3's licence-admission snippet no longer names `app.services.license_policy` /
`classify` / `Admission` / `apps/api/tests/test_license_policy.py` — none of which exist. It now names
`app.core.licensing.policy_v61` / `evaluate_license` / `PolicyVerdict` / `tests/unit/test_policy_v61.py`
and carries the `kind` / `asset_type` arguments the real signature requires. §14.3 gains one dated
note; `docs/SPEC_ERRATUM_2026-12-16-08.md` is the erratum; v6.35 gained a dated historical-version
note and its body was **not rewritten**.

**Verification.** All 14 rows were executed read-only against the real module on 2026-12-16 and every
`admitted` value matches the ACCEPT / REJECT the previous snippet asserted. `verify_spec` on v6.36:
P0 0 / P1 0, P2 37, INFO 3, 166 RV. The G-09 closure note above records that `evaluate_license` was
not executed while that note was written; the 14-row execution belongs to this batch.

**Not done in this batch.** **No code change and no migration.** The snippet is now implementable but
**not fully implemented**: in `tests/unit/test_policy_v61.py` seven of the fourteen rows have no
assertion — `Apache-2.0`, `CC-BY-4.0`, `OGA-BY-3.0`, the `SIL OFL 1.1` alias form, `CC-BY-NC-SA-4.0`,
`Commons-Clause` and `UNKNOWN` — and the empty-string row is exercised through `license_present=False`
rather than an empty SPDX id. **No pointer was moved**: every validator and document still reads
v6.35. `machine/public-manifest.json` and `machine/registered-gaps.json` are **not** synchronised.

**Limits.** The §14.2 negative-sample set `scripts/fixtures/rejects/` still does not exist (option C,
not taken). The needle match is still substring-based on the raw string (option D, not taken).
G-09's row keeps its historical `PROPOSED / NOT APPLIED` text.

### v6.36 pointers moved on 2026-12-16 (rows not rewritten)

The pointer batch for `OpenGameBase技术规格书_v6.36_公开版.md` has landed. **No contract change**:
41 tables / 67 endpoints / 78 error codes / 26 enum types / 7 MCP tools / 166 RV.

**Validators and tests.** `tools/verify_spec.py`, `tools/check_alignment.py`,
`scripts/check_enums.py`, `scripts/check_error_codes.py`, `scripts/check_docs_i18n.py`,
`scripts/check_legal_guard.py` and `scripts/check_brand_guard.py` now read v6.36;
`scripts/render_spec_html.py` moved with them (13 occurrences), so its integrity landmark is
`文档结束（v6.36 公开版）。`. Eight unit tests moved their `SPEC` path or their version reference, and
`tests/unit/test_v62_review_isolation.py` gained the v6.35 → v6.36 step in its adoption chain.
`scripts/build_agent_layer.py`'s two `v6.35` export strings moved, **and its `SPEC_VERSION` constant —
which carries no `v` prefix and was therefore missed by the two earlier sweeps — moved from `6.35` to
`6.36`**; the assertion added in the G-45 batch confirms `specVersion=6.36 operative=v6.36`.
`llms.txt` moved with them.

**Documents.** `AGENTS.md` (7 live pointers, plus an appended v6.36 adoption note),
`CONTRIBUTING.md`, `GOVERNANCE.md`, `docs/SPECIFICATION-en.md`, `docs/README.md`,
`docs/ECOSYSTEM_TAXONOMY.md`, `docs/ENGINEERING_STATUS.md` and `docs/LEGAL.md` carry v6.36. The
**historical** dated notes are **not rewritten**: `AGENTS.md`, `NOTICE` and both READMEs each gained
a new dated note instead.

**Published surface.** `site/index.html` (20, EN **and** ZH i18n), `site/legal.html` (2),
`site/license.html` (2), `site/spec.html` (2), `site/assets/app.js` (5) and
`site/assets/ogb-social.svg` (2) moved to v6.36, and `scripts/build_site.py` regenerated the 26
built copies in `docs/`.

**OG card.** `site/assets/ogb-social.png` was re-rendered from the v6.36 SVG and **visually
compared** before overwriting: the only difference is `v6.35` → `v6.36`. This batch refreshed the OG
card **before** rendering the X kit, which is the order the v6.35 batch got wrong;
`docs/assets/ogb-social.png` and `brand/x/04-link-card-1200x630.png` carry the same SHA-256, and the
byte-identity invariant added in the G-45 batch passes.

**Internal prototype.** `internal/web/assets/app.js` (22 occurrences) and the seven page footers
moved to v6.36; `internal/web/spec-zh.html` was regenerated by the renderer (v6.36, 7857 source
lines, 29 chapters, 13 appendices).

**Brand.** `brand/tools/render-x-kit.mjs` moved (`V6.35` × 3, `v6.35` × 2) and the kit was re-run:
all 15 copy fields are within X limits and the three version-bearing images were **visually
verified** (`V6.36` / `v6.36`, monospace face intact, no overflow). `brand/x/`'s five PNGs and
`copy-paste.txt` were overwritten.

**Stale version references corrected (flagged, not silent).**
`apps/api/app/services/manifest_fetch.py` (two lines), `tests/unit/test_manifest_fetch.py` and
`tests/unit/test_cases_batch3.py` named v6.35 and were moved to v6.36.

**Tier A.** `machine/public-manifest.json` include grows 128 → **130**:
`OpenGameBase技术规格书_v6.36_公开版.md` and `docs/SPEC_ERRATUM_2026-12-16-08.md`, with a dated
note. Every include entry resolves. `machine/registered-gaps.json` is **still not** synchronised —
the owner reserved it.

**Verification.** `check_alignment --strict`: **ALL ALIGNED**. `verify_spec` on v6.36: P0 0 / P1 0,
P2 37, INFO 3, 166 RV, 7857 lines. `build_agent_layer --check`: 6 files current, 11 manifest
resources verified. Full gate: **29/29 exit 0**. `tests/unit`: **1387 passed, 1 xfailed, 9 subtests**,
run without `PYTHONPATH`.

**Mutation back-test.** Six mutations, each turning at least one gate red, with every mutated file
restored **byte-identically** (SHA-256 verified): the published version string reverted in
`site/spec.html` and `site/index.html`, the built copy drifted in `docs/index.html`, the Tier A
include pointed at a missing specification, the contract layer left at v6.35, and the generator's
`SPEC_VERSION` left at `6.35`.

**Residual `v6.35` references are historical, not stale.** Dated notes in `AGENTS.md`, `NOTICE`, both
READMEs and the errata; this register's own rows; the retained v6.35 specification body and its
rendered copy; `machine/public-manifest.json`'s accumulated note and its retained v6.35 include
entry; `tools/verify_report.json`'s `first_version` array;
`tests/unit/test_v62_review_isolation.py`'s adoption chain; and two migration docstrings —
`0001_baseline.py`'s 「is_fsf_free 三态（v6.35）」 and `0018_license_fsf_free_nullable.py`'s
「v6.35 的规格侧已把该列改为可空」 — which name the specification version that made the change and
must **not** follow the pointer. `site/`, `brand/`, `scripts/`, `packages/`, `.github/`,
`CONTRIBUTING.md`, `GOVERNANCE.md` and `llms.txt` hold **no** v6.35.

**Limits.** `machine/registered-gaps.json` is not synchronised. Nothing was run against a database:
this machine has no PostgreSQL, so migrations `0017` and `0018` are still unexecuted. Nothing was
deployed; the live VPS still serves the previously uploaded `site/`.

### E resolved on 2026-12-16: verification-record.json corrected, published and declared (option C)

**Owner decision on 2026-12-16.** Option C: correct the file first, then publish it and declare it in
the contract layer. The `status` sub-decision is to record both layers honestly — the specification
makes the shape normative, no validator enforces it and no implementation reads it — rather than
writing `ADOPTED` or leaving `PROPOSED`.

**What landed.** `machine/contracts/verification-record.json`: `required` now carries the ten fields
the specification's MUST names plus `schemaVersion` (it previously required only `schemaVersion` and
`status`, so the schema contradicted the MUST that names it); `authority` names v6.36 instead of v6.4;
`status` is `SPECIFICATION-NORMATIVE / NOT MACHINE-ENFORCED` with a `statusNote` spelling out the two
layers. `machine/public-manifest.json` moves the file from `exclude` to `include` with a dated note.
`scripts/build_agent_layer.py` declares it in `OTHER_RESOURCES` and drops it from `NOT_DECLARED`.
Regenerated: the contract manifest lists **12** resources.

**Verification.** Gate 29/29. `check_agent_layer.py`: 30 checks, 0 failures — `specVersion=6.36
operative=v6.36`, `notDeclared` down to 3 entries and equal to the public manifest's `machine/`
excludes, `every file under machine/ is declared, listed as notDeclared, or is the manifest itself`
with `unaccounted=[]`, include 131 / exclude 37, no overlap. `tests/unit` 1387 passed / 1 xfailed /
9 subtests, run without `PYTHONPATH`.

**Mutation backtest, including one honest gap.** Three mutations, every file restored
byte-identically (SHA-256 verified): removing the file from `OTHER_RESOURCES` turns the generator-sync
check red; putting it back into `exclude` turns both the overlap and the `notDeclared` checks red; and
**reverting `required` to two fields turns the digest and byte-count checks red — but only because the
file is now a pinned resource.** No check validates `required` against the specification's MUST, so a
revert followed by a regenerate would be invisible.

**Limits.** No Tier A snapshot was built, so `check_agent_layer.py --snapshot` was **not** exercised
with the new resource. Nothing enforces the shape at runtime: `verification_records` is still an
untyped `JSONB` list in the ORM, so a record may violate the schema with no check — the dangling
reference is resolved, the unenforced shape is not. `docs/RELEASE_SCOPE_ERRATUM.md` was **not**
touched; the dated record of this publication addition lives in `machine/public-manifest.json`'s
`note`, which is where the earlier per-file additions were recorded.

### M3 guard and the §14.3 rows landed on 2026-12-16 (rows not rewritten)

**Owner decisions on 2026-12-16.** (1) Add the M3 guard: a declared resource's JSON Schema `required`
must cover the field set the specification's MUST names. (2) Add the missing assertions for §14.3's
fourteen rows. (3) `docs/RELEASE_SCOPE_ERRATUM.md` stays untouched; the dated record keeps living in
`machine/public-manifest.json`'s `note`.

**The guard.** `scripts/check_agent_layer.py` gains `JSON_SCHEMA_RESOURCES` (the declared resources
that are JSON Schemas — kept explicit so a second one cannot slip past unnoticed) and
`VERIFICATION_RECORD_MUST_FIELDS` (the ten fields §16.x's MUST names). Two assertions: every declared
resource carrying `$schema` must be in that tuple, and the schema's `required` must cover the MUST
fields while staying inside `properties`.

**Explicit list rather than a parse, and why.** The field set is written out rather than parsed out of
the specification's prose: a parse would break silently if that sentence were reworded, and an empty
parse must never pass. The residual is stated rather than hidden — **a change to the specification's
MUST list would not update this list automatically**, so a spec-side addition needs a matching edit
here.

**The §14.3 rows.** `tests/unit/test_policy_v61.py` gains the specification's fourteen-row parametrize
verbatim (`test_admission`), which makes §14.3's 「必须实现」 literally true. It covers the seven rows
that previously had no assertion — `Apache-2.0`, `CC-BY-4.0`, `OGA-BY-3.0`, the `SIL OFL 1.1` alias
form, `CC-BY-NC-SA-4.0`, `Commons-Clause` and `UNKNOWN` — and restates the other seven in the
specification's own shape. All fourteen values were executed read-only against the real module on
2026-12-16 and match.

**Verification.** Gate 29/29. `check_agent_layer.py`: **32** checks, 0 failures. `tests/unit`
**1401** passed / 1 xfailed / 9 subtests, run without `PYTHONPATH` (was 1387; the fourteen-row
parametrize adds fourteen cases).

**Mutation backtest.** Five mutations, every file restored byte-identically (SHA-256 verified):
`required` reverted to two fields; one MUST field dropped with the JSON still valid; `required` naming
a field that is not a property; and a second declared resource starting to carry `$schema`. Each turned
the intended assertion red. **One mutation was mislabelled and is recorded rather than dropped:** the
first "one field dropped" mutation removed a line without fixing the preceding comma, so the file
became invalid JSON and the run exercised the fail-closed path (empty parse → red) instead of the
single-field path; it was rewritten as a syntactically valid mutation, which then reported
`missing=['evidenceFiles'] unknown=[]`.

**Limits.** `check_agent_layer.py --snapshot` was **not** exercised: no Tier A snapshot was built.
Nothing enforces the shape at runtime — `verification_records` is still an untyped `JSONB` list, so a
record may violate the schema with no check. The guard covers the published file against the MUST; it
does not make the MUST self-checking.

### §14.2 negative-sample set landed on 2026-12-16 (no gap row involved)

**Owner decision on 2026-12-16.** Build §14.2's negative-sample set — a pure implementation batch,
the specification already requires it. The rest of §14.2 is **not** in scope and remains unimplemented.

**What landed.** `scripts/fixtures/rejects/` holds the six samples §14.2 names, plus a `README.md`
recording which guard rejects each one and the safety bounds. `tests/unit/test_reject_fixtures.py`
(7 tests) asserts each sample is rejected **for the reason it exists for**, not merely that it fails:
`nc-license.json` must come back `admitted=False` with a `LICENSE_NOT_OPEN_SOURCE` reason;
`missing-license.json` must come back `admitted=False`; `malicious-skill.md` must produce a
`TEST_FORBIDDEN` error **and no** `SECTION_MISSING` / `NAME_MISSING` / `ENGINE_INVALID` /
`SECURITY_*_UNDECLARED` — otherwise the sample would prove nothing about the security red line;
`zip-bomb.zip` must raise `FILE_TOO_LARGE`; `executable.exe` must raise `FILE_TYPE_NOT_ALLOWED`;
`path-traversal.zip` must raise `FILE_TYPE_NOT_ALLOWED` with reason `path traversal in archive`.
A completeness test pins the set to exactly those six files.

**The six guards already existed; this batch only proves them.** `policy_v61.evaluate_license`,
`shared_schemas.skill_md.validate_skill_md`, `app.services.files.inspect_archive` and
`app.services.files.check_extension` are all pure functions, so no database is involved.

**Safety bounds, stated because a negative-sample set can be dangerous.** `zip-bomb.zip` is one
member of 1 MiB of zeros, deflated: the guard reads `info.file_size` / `info.compress_size` from the
ZIP headers and **never decompresses**, so the committed file is 1,147 bytes, and the test asserts it
stays under 8 KiB. `executable.exe` is 64 inert bytes beginning with `MZ`; `check_extension` rejects
on the extension alone and nothing in the repository runs it. `malicious-skill.md` is never executed —
`validate_skill_md`'s own docstring states it must never run submitted content.

**Verification.** Gate 29/29. `tests/unit` **1408** passed / 1 xfailed / 9 subtests, run without
`PYTHONPATH` (was 1401; the new file adds 7 tests).

**Mutation backtest.** Four mutations, each turning exactly one test red, every file restored
byte-identically (SHA-256 verified): the `## Security` section removed from the malicious SKILL.md
(it would then also be rejected for an undeclared-security reason); the forbidden Test commands
removed (`TEST_FORBIDDEN` disappears, so the red line is no longer proven); the NC fixture switched
to an admitted licence; and the path-traversal archive made harmless.

**Limits.** §14.2's **dataset** half is still unimplemented: the specification also requires ≥ 30
games / ≥ 35 assets / ≥ 35 skills with the stated coverage, a `seed_bot` author account and an
「示例数据」 badge. Only the negative-sample set was approved and built. The `README.md` in the
fixture directory was added on this batch's own judgement — §14.2 names the six samples, not a
document — and can be removed if unwanted.

### §28.3's second clause moved to 【预留】 on 2026-12-16 (v6.37) — a NARROWING of a MUST

**Owner decision on 2026-12-16.** Option A of the decision material: mark the second clause of §28.3's
MUST as 【预留】 rather than implement it or leave the contradiction in place.

**What landed.** §28.3's MUST is split. The first clause — the author-confirmation entry point lives
only in the author's own backend — is implemented (v6.26) and stays a MUST. The second clause —
「作者在 30 天未处理 → 自动 `rejected` 并记 `auto_reason=expired`，不发催办邮件」 — becomes a
**【预留】** block carrying three reasons and an explicit promotion condition.
`docs/SPEC_ERRATUM_2026-12-16-09.md` is the erratum; v6.36 gained a dated historical-version note
and its body was **not rewritten**.

**This is a narrowing, and the register says so.** The 【预留】 pattern in this specification normally
marks something reserved **from the start** (§28.5's P2 row, RV-28.7). Here an **existing MUST is being
demoted** because it is not implemented. That reduces normative force; it is not a clarification, and
the erratum and this note both state it plainly rather than presenting it as one.

**Why the clause was not implementable as written.** (1) `usage_claims` has **no `auto_reason`
column** — §28.2.1's DDL carries `evidence`, `author_decided_at`, `author_decision_reason`,
`notified_at` and `{{COMMON_COLS}}`; the column `auto_reason TEXT` belongs to a **different table**,
`feedback_items`, whose `decision` enum includes `auto_rejected`. (2) **The 30-day start point is
undefined** — the only timestamps on the table are `created_at`, `notified_at` (written by nothing in
the repository) and `author_decided_at`. (3) The project has **no scheduled-job infrastructure**.

**A third defect the register had not recorded.** The G-68 note recorded the missing column and the
MUST-versus-「已裁决不排」 conflict; the **undefined start point** is a third finding and is recorded
here for the first time.

**The v6.26 「不排」 reason does not apply to this rule.** That decision reads 「§28.3 的 30 天自动
`rejected` **不排**（无出站邮件，`notified_at` 仍不写）」. But the clause itself says
「**不发催办邮件**」, so outbound email is not a prerequisite for it, and `notified_at` belongs to the
`— → pending_author` side effect that the v6.33 note already handled for P2. **The recorded blocker
was mis-applied**; anyone re-opening this must not carry it forward unchanged.

**Verification.** `verify_spec` on v6.37: P0 0 / P1 0, P2 37, INFO 3, 166 RV.

**Not done in this batch.** **No migration, no ORM change, no scheduler, no code change.**
**No pointer was moved**: every validator and document still reads v6.36.
`machine/public-manifest.json` and `machine/registered-gaps.json` are **not** synchronised. G-68 stays
open.

### v6.37 pointers moved on 2026-12-16 (rows not rewritten)

The pointer batch for `OpenGameBase技术规格书_v6.37_公开版.md` has landed. **No contract change**:
41 tables / 67 endpoints / 78 error codes / 26 enum types / 7 MCP tools / 166 RV.

**Validators and tests.** `tools/verify_spec.py`, `tools/check_alignment.py`,
`scripts/check_enums.py`, `scripts/check_error_codes.py`, `scripts/check_docs_i18n.py`,
`scripts/check_legal_guard.py` and `scripts/check_brand_guard.py` now read v6.37;
`scripts/render_spec_html.py` moved with them (13 occurrences), so its integrity landmark is
`文档结束（v6.37 公开版）。`. Eight unit tests moved their `SPEC` path or their version reference, and
`tests/unit/test_v62_review_isolation.py` gained the v6.36 → v6.37 step in its adoption chain.
`scripts/build_agent_layer.py`'s two export strings moved, and its `SPEC_VERSION` constant — which
carries **no** `v` prefix and is therefore missed by any `[vV]6.NN` sweep — moved from `6.36` to
`6.37`; the assertion added in the G-45 batch confirms `specVersion=6.37 operative=v6.37`.
`llms.txt` moved with them.

**Documents.** `AGENTS.md` (live pointers, plus an appended v6.37 adoption note),
`CONTRIBUTING.md`, `GOVERNANCE.md`, `docs/SPECIFICATION-en.md`, `docs/README.md`,
`docs/ECOSYSTEM_TAXONOMY.md`, `docs/ENGINEERING_STATUS.md` and `docs/LEGAL.md` carry v6.37. The
**historical** dated notes are **not rewritten**: `AGENTS.md`, `NOTICE` and both READMEs each gained
a new dated note instead (the `NOTICE` note is its seventh).

**Published surface.** `site/index.html` (20, EN **and** ZH i18n), `site/legal.html` (2),
`site/license.html` (2), `site/spec.html` (2), `site/assets/app.js` (5) and
`site/assets/ogb-social.svg` (2) moved to v6.37, and `scripts/build_site.py` regenerated the 26
built copies in `docs/`.

**OG card.** `site/assets/ogb-social.png` was re-rendered from the v6.37 SVG and **visually
compared** against the previous card before overwriting: the only difference is `v6.36` → `v6.37`.
This batch refreshed the OG card **before** rendering the X kit, keeping the order the v6.35 batch
got wrong; `docs/assets/ogb-social.png` and `brand/x/04-link-card-1200x630.png` carry the same
SHA-256 and the byte-identity invariant added in the G-45 batch passes.

**Internal prototype.** `internal/web/assets/app.js` (22 occurrences) and the seven page footers
moved to v6.37; `internal/web/spec-zh.html` was regenerated by the renderer (v6.37, 7861 source
lines, 29 chapters, 13 appendices).

**Brand.** `brand/tools/render-x-kit.mjs` moved (`V6.36` × 3, `v6.36` × 2) and the kit was re-run:
all 15 copy fields are within X limits and the three version-bearing images were **visually
verified** (`V6.37` / `v6.37`, monospace face intact, no overflow). `brand/x/`'s five PNGs and
`copy-paste.txt` were overwritten.

**Stale version references corrected (flagged, not silent).**
`apps/api/app/services/manifest_fetch.py` (two lines) and
`machine/contracts/verification-record.json`'s `authority` string named v6.36 and were moved to
v6.37.

**Tier A.** `machine/public-manifest.json` include grows 131 → **133**:
`OpenGameBase技术规格书_v6.37_公开版.md` and `docs/SPEC_ERRATUM_2026-12-16-09.md`, with a dated
note. Every include entry resolves and there are no duplicates. `machine/registered-gaps.json` is
**still not** synchronised — the owner reserved it.

**Verification.** `check_alignment --strict`: **ALL ALIGNED**. `verify_spec` on v6.37: P0 0 / P1 0,
P2 37, INFO 3, 166 RV, 7861 lines. `build_agent_layer --check`: 6 files current, 12 manifest
resources verified. Full gate: **29/29 exit 0**. `tests/unit`: **1408 passed, 1 xfailed, 9 subtests**,
run without `PYTHONPATH`. `packages/shared_schemas/tests`: 10 passed.

**Mutation back-test.** Ten mutations, every mutated file restored **byte-identically** (SHA-256
verified). Seven turned a gate red: the generator's `SPEC_VERSION` left at `6.36`
(`check_agent_layer`, 32 checks), the contract layer's `authority` left at v6.36 (`check_agent_layer`,
2 failures), `docs/SPECIFICATION-en.md` reverted (`check_docs_i18n`, 20 checks), the Tier A include
missing the v6.37 specification (`check_agent_layer`, 3 failures), `brand/x/04` not byte-identical to
the OG card (`check_brand_guard`, 13 checks), and the **whole** published version string reverted in
`site/index.html` (20 occurrences) and in `site/assets/ogb-social.svg` (2 occurrences) — both turn
`check_docs_i18n` red.

**A guard boundary found by the back-test, recorded rather than patched.** Two mutations stayed
green by design: reverting **one** occurrence of `v6.37` in `site/index.html` or in
`site/assets/ogb-social.svg` does not fail `check_docs_i18n`, because check 2e only requires that a
live Tier A document which names *any* specification version also names the current one. A third
mutation shows the real limit: **deleting the version string entirely** from
`site/assets/ogb-social.svg` leaves `check_docs_i18n`, `check_brand_guard`, `check_site_ui` and
`check_public_web` all green, because a file that names no `v6.NN` at all is skipped. The failure
direction is safe — it under-reports a version rather than asserting a stale one as authoritative —
but the hole is real. **This batch does not change the checker**: tightening 2e would be a third,
independent batch, and no checker was relaxed to remove a diff.

**Residual `v6.36` references are historical, not stale.** Dated notes in `AGENTS.md`, `NOTICE`, both
READMEs and the errata; this register's own rows; the retained v6.36 specification body and its
rendered copy; `machine/public-manifest.json`'s accumulated note and its retained v6.36 include
entry; `tools/verify_report.json`'s `first_version` array;
`tests/unit/test_v62_review_isolation.py`'s adoption chain; and two migration docstrings —
`0001_baseline.py`'s 「is_fsf_free 三态（v6.35）」 and `0018_license_fsf_free_nullable.py`'s
「v6.35 的规格侧已把该列改为可空」 — which name the specification version that made the change and
must **not** follow the pointer.

**Limits.** `machine/registered-gaps.json` is not synchronised. Nothing was run against a database:
this machine has no PostgreSQL, so migrations `0017` and `0018` are still unexecuted. Nothing was
deployed; the live VPS still serves the previously uploaded `site/`. The rendered OG card and the
three X-kit images were checked by eye, not by pixel diff.

### The version-string deletion hole closed on 2026-12-16 (rows not rewritten)

**Owner decision on 2026-12-16.** Close the M10 hole found by the v6.37 pointer batch's
mutation back-test **in the tightening direction**: a live Tier A document must not be able to
escape the version guard by having its version string deleted outright.

**The hole.** `scripts/check_docs_i18n.py` check 2e fires only when a file names *some*
`v6.NN` and omits the current one. Deleting **every** version string therefore made the check
skip the file: removing both occurrences from `site/assets/ogb-social.svg` left
`check_docs_i18n`, `check_brand_guard`, `check_site_ui` and `check_public_web` all green. The
failure direction was safe — it under-reported a version rather than asserting a stale one as
authoritative — but the hole was real.

**What landed.** Two explicit lists in `scripts/check_docs_i18n.py`. `VERSION_REQUIRED` (16
files) must carry the current version **unconditionally**; `VERSION_EXEMPT` (10 files) must
name **no** `v6.NN` at all. Check 2e2 asserts that both lists are non-empty, do not overlap,
partition `TIER_A_LIVE` exactly, that every required file carries the current version, and that
no exempt file names any version. An empty list, an empty `current_version` or an unreadable
file fails closed. Check 2e is **unchanged**. The checker goes from 20 to **21 checks**.

**Why not simply require a version in every live file.** Ten live Tier A documents legitimately
carry none: `docs/COPYRIGHT.md`, `docs/PRIVACY.md`, `docs/TERMS.md`, `docs/CONTENT_POLICY.md`,
`docs/RISK_ASSESSMENT.md`, `docs/mirror-blocklist.md`, `docs/AGENT_ACCESS.md`,
`docs/brand-status.md`, `docs/LICENSE-DOCS` and `site/llms.txt`. Demanding one there would mean
rewriting documents that never made a version claim, and the only way to make the checker green
afterwards would have been to relax it. **No checker was relaxed.**

**Mutation back-test.** Eight checker mutations and two test mutations, every mutated file
restored **byte-identically** (SHA-256 verified). Red as intended: deleting every version string
from `site/assets/ogb-social.svg` (the M10 re-run — `missing=['site/assets/ogb-social.svg']`),
deleting `docs/LEGAL.md`'s single occurrence, an exempt file starting to name the current
version (`exempt_names_version`), an exempt file naming an older version (2e **and** 2e2 both
fire), a file dropped from `VERSION_REQUIRED` (`unclassified`), a file in both lists (`overlap`
plus `exempt_names_version`), and `VERSION_REQUIRED` emptied (16 files unclassified). Green as
intended: the **control** — one of `site/index.html`'s twenty occurrences reverted, nineteen
remaining — proving the tightening did not silently change 2e's semantics into a per-occurrence
check.

**Regression.** `tests/unit/test_docs_i18n_version_guard.py` (30 tests) locks the partition, the
non-overlap, the non-emptiness, the `SPEC` constant against `tools/verify_report.json`'s `doc`,
and each of the 26 files against its own classification. Mutating a required file's version
string and moving a version-bearing file into the exempt list each produce **1 failed, 29
passed** with a real `AssertionError` — not a collection error.

**Verification.** Full gate **29/29 exit 0**. `tests/unit`: **1438 passed, 1 xfailed, 9 subtests**
(1408 + 30), run without `PYTHONPATH`. `packages/shared_schemas/tests`: 10 passed. No
specification, contract, implementation or migration changed: this is a checker batch only, and
the contract counts stay 41 / 67 / 78 / 26 / 7 / 166.

**Limits.** The residual hole named in the `TIER_A_LIVE` comment is untouched:
`docs/TRADEMARK.md` is still deliberately excluded, and a genuine stale authority claim added
to it later would still not be caught. `machine/registered-gaps.json` is not synchronised. The
lists are hand-maintained by design — a newly added live file is unclassified until someone
places it, which fails closed rather than passing unchecked.

### The TRADEMARK.md version-guard exclusion confirmed on 2026-12-16 (no file changed)

**Owner decision on 2026-12-16.** Keep `docs/TRADEMARK.md` out of `TIER_A_LIVE`. The version
guard hole this file leaves is accepted rather than closed.

**What the file actually contains.** Its only version mention is line 19, inside a quoted
third-party nominative-use example in §2: `"compatible with the OpenGameBase specification
v6.1"`. A read-only scan of the whole file found exactly one `v6.NN` occurrence. The file is
**published**: `machine/public-manifest.json` lists it in include, and it is present in the
generated Tier A snapshot. It is covered by `scripts/check_legal_guard.py`, which checks
`22.4`, `fork` and `not legal advice`, but that guard reads no version string.

**The hole, stated plainly.** A genuine stale authority claim added to this file later would
not be caught by `check_docs_i18n` checks 2e or 2e2. The failure direction is safe -- it
under-detects a newly added stale claim, it does not assert an old version as authoritative --
and the risk is hypothetical: no such claim exists today.

**The four options that were weighed.** (1) Keep the exclusion. (2) Rewrite the example without
a version number, which would let the file enter `VERSION_EXEMPT` and close the hole, but
reverses the standing decision that usage examples are not rewritten. (3) Rewrite the example
to name the current version, which would let it enter `VERSION_REQUIRED`, but is semantically
wrong: the example is for third parties, who should name the version they are compatible with,
and pinning it would make it expire at every version bump -- which is how `v6.1` got there.
(4) Add a third list to `check_docs_i18n` naming the quoted example version strings, which
closes the hole without rewriting anything.

**Why option 1.** The hole is hypothetical and fails safe. Closing it would either reverse a
standing decision about usage examples or add a third change to a checker that has already been
changed twice in this session. Option 4 remains available if the owner later decides a blind
spot on the published surface is not acceptable.

**Nothing was changed.** No example was rewritten, no checker was modified, no version string
was touched, and no file other than this register was edited.

### The ledger-sync closing batch recorded on 2026-12-16 (rows not rewritten)

**What the batch contained** (commit `6c7acf7`, three files). It closed the two
inconsistencies the ledger sync left behind. This note is the register's record of that
batch; it was omitted when the batch landed and is written after the fact.

**The A-section semantics.** `scripts/check_gap_register_status.py` compares the register's
table rows against `machine/registered-gaps.json`. Seven entries now read `DONE` in the
ledger while their table rows keep the historical text `PROPOSED / NOT APPLIED`, which
produced seven CONFLICT lines. That combination is structural, not drift: the table rows are
historical by convention and are never rewritten, while the ledger records current status,
and every one of the seven is declared closed in this register's own prose. The checker now
computes closure declarations before section A and routes a ledger `DONE` that has a
declaration into a printed `declared_closed` list instead of a CONFLICT. A ledger `DONE` with
no declaration anywhere in the register is still reported as a CONFLICT.

**Mutation back-test.** Three mutations, each restored byte-identically (SHA-256 verified).
Marking a still-open gap `DONE` in the ledger with no declaration turned the check red
(`CONFLICT G-41`, signals 39 to 40). Removing **both** of G-34's closure declarations -- the
English one and the Chinese one -- turned it red (`CONFLICT G-34`, declared_closed 7 to 6);
a first attempt that removed only the English declaration did not, because the Chinese one
still supplied the declaration. Regressing G-24 to `PROPOSED_NOT_APPLIED` produced no
conflict, which is correct: ledger and row then agree.

**G-46's summary.** The entry's `status` reads `DONE` while its `summary` still said the
validator and regression batch had not landed. The closing sentence now records that the
batch landed on 2026-12-15. The historical `v6.4` in the same sentence was kept: it names
the specification version in which the text change was made, not the current authoritative
version, and rewriting it would falsify the record.

**Verification.** Contract layer regenerated and `--check` clean. Full gate 29/29 exit 0.
`tests/unit`: 1438 passed, 1 xfailed, 9 subtests, run without `PYTHONPATH`.
`packages/shared_schemas/tests`: 10 passed. Tier A snapshot: 39 checks, 0 failures,
snapshot mode.

**Nothing else changed.** No contract, no validator, no test and no migration was touched by
this note; it records a batch that had already landed.

### v6.38 pointers moved on 2026-12-16 (rows not rewritten)

The pointer batch for `OpenGameBase技术规格书_v6.38_公开版.md` has landed. **No contract change**:
41 tables / 67 endpoints / 78 error codes / 26 enum types / 7 MCP tools / 166 RV.

**Validators and tests.** `tools/verify_spec.py`, `tools/check_alignment.py`,
`scripts/check_enums.py`, `scripts/check_error_codes.py`, `scripts/check_docs_i18n.py`,
`scripts/check_legal_guard.py` and `scripts/check_brand_guard.py` now read v6.38;
`scripts/render_spec_html.py` moved with them (13 occurrences), so its integrity landmark is
`文档结束（v6.38 公开版）。`. Seven unit tests moved their `SPEC` path, and
`tests/unit/test_v62_review_isolation.py` gained the v6.37 → v6.38 step in its adoption chain.
`scripts/build_agent_layer.py`'s two export strings moved, and its `SPEC_VERSION` constant —
which carries **no** `v` prefix and is therefore missed by any `[vV]6.NN` sweep — moved from
`6.37` to `6.38`. `llms.txt` moved with them.

**Documents.** `AGENTS.md`, `CONTRIBUTING.md`, `GOVERNANCE.md`, `docs/SPECIFICATION-en.md`,
`docs/README.md`, `docs/ECOSYSTEM_TAXONOMY.md`, `docs/ENGINEERING_STATUS.md` and `docs/LEGAL.md`
carry v6.38. The **historical** dated notes are **not rewritten**: `AGENTS.md`, `NOTICE` and both
READMEs each gained a new dated note instead (the `NOTICE` note is its eighth).

**Published surface.** `site/index.html` (20, EN **and** ZH i18n), `site/legal.html` (2),
`site/license.html` (2), `site/spec.html` (2), `site/assets/app.js` (5) and
`site/assets/ogb-social.svg` (2) moved to v6.38, and `scripts/build_site.py` regenerated the 26
built copies in `docs/`.

**OG card.** `site/assets/ogb-social.png` was re-rendered from the v6.38 SVG and **visually
compared** against the previous card before overwriting: the only difference is `v6.37` →
`v6.38`. This batch refreshed the OG card **before** rendering the X kit, keeping the order the
v6.35 batch got wrong; `docs/assets/ogb-social.png` and `brand/x/04-link-card-1200x630.png`
carry the same SHA-256 and the byte-identity invariant passes.

**Internal prototype.** `internal/web/assets/app.js` (22 occurrences) and the seven page footers
moved to v6.38; `internal/web/spec-zh.html` was regenerated by the renderer (v6.38, 7873 source
lines, 29 chapters, 13 appendices).

**Brand.** `brand/tools/render-x-kit.mjs` moved and the kit was re-run: all 15 copy fields are
within X limits and the three version-bearing images were **visually verified** (`V6.38` /
`v6.38`, monospace face intact, no overflow). `brand/x/`'s five PNGs and `copy-paste.txt` were
overwritten.

**Tier A.** `machine/public-manifest.json` include grows 133 → **135**:
`OpenGameBase技术规格书_v6.38_公开版.md` and `docs/SPEC_ERRATUM_2026-12-16-10.md`, with a dated
note. Every include entry resolves and there are no duplicates. `machine/registered-gaps.json` is
**still not** synchronised — the owner reserved it.

**Verification.** `check_alignment --strict`: **ALL ALIGNED**. `verify_spec` on v6.38: P0 0 /
P1 0, P2 37, INFO 3, 166 RV, 7873 lines. `build_agent_layer --check`: 6 files current, 12
manifest resources verified. Full gate: **29/29 exit 0**. `tests/unit`: **1438 passed, 1 xfailed,
9 subtests**, run without `PYTHONPATH`. `packages/shared_schemas/tests`: 10 passed.

**Mutation back-test.** Ten mutations, every mutated file restored **byte-identically**
(SHA-256 verified). Eight turned a gate red: the generator's `SPEC_VERSION` left at `6.37`,
the contract layer's `authority` left at v6.37, `docs/SPECIFICATION-en.md` reverted, the Tier A
include missing the v6.38 specification, `brand/x/04` not byte-identical to the OG card, and the
**whole** published version string reverted in `site/index.html` (20 occurrences) and in
`site/assets/ogb-social.svg` (2 occurrences). Two stayed green by design, because check 2e only
requires that a file naming *any* version also names the current one. **The tenth mutation —
deleting every version string from `site/assets/ogb-social.svg` — now turns the deletion guard
red**, which it did not before the guard was added in this session.

**One line deliberately not moved.** `apps/api/app/services/manifest_fetch.py` still reads
「规格自 v6.37 起已定义推导规则（§28.1.1）」. That sentence is a version **fact** — §28.1.1 was
introduced by **v6.30** — not a pointer to the operative version, and moving it to v6.38 would
make it false. The sentence's own version number is already wrong (it should name v6.30); that
is a separate correction and was not made here.

**Residual `v6.37` references are historical, not stale.** Dated notes in `AGENTS.md`, `NOTICE`,
both READMEs and the errata; this register's own rows; the retained v6.37 specification body and
its rendered copy; `machine/public-manifest.json`'s accumulated note and its retained v6.37
include entry; `tools/verify_report.json`'s `first_version` array;
`tests/unit/test_v62_review_isolation.py`'s adoption chain;
`scripts/check_docs_i18n.py`'s and `tests/unit/test_docs_i18n_version_guard.py`'s docstrings,
which narrate the v6.37 batch that found the deletion hole; and the manifest_fetch sentence
above.

**Limits.** `machine/registered-gaps.json` is not synchronised. Nothing was run against a
database: this machine has no PostgreSQL, so migrations `0017` and `0018` are still unexecuted.
Nothing was deployed; the live VPS still serves the previously uploaded `site/`. The rendered OG
card and the three X-kit images were checked by eye, not by pixel diff.

### G-41…G-44's specification side landed in v6.39 on 2026-12-16 (rows not rewritten)

**Owner decision on 2026-12-16.** Option 2 of the decision material, after a read-only
inventory: the six record-level facets land as **one JSONB column**, not as separate columns.

**What the inventory found.** `internal/absorb/reference/ai-3dgen-sources.json` already carries
the six facets for 6 models (36 cells): 20 `null`, 2 whose value string itself reads
`unverified`, 14 with a value. **Only `weights_license` has a state field**
(`weights_license_verified`); the other five have none, so **19 of the 20 nulls cannot be
classified from existing data** — `null` may mean the clause does not exist or that it was never
checked, and the two cases are identical in the data. Every non-null value is free text, from a
licence id to a territory list to a monthly-active-user threshold.

**Why JSONB.** §2.5's own change note records that v1.0 split three columns, produced
「大量 NULL 且无法扩展」, and was replaced by `extra JSONB` with Pydantic discriminated
validation. 56% null is the same shape. Separate columns would cost 52–72 columns across four
tables.

**What v6.39 changes.** `games` / `assets` / `skills` / `addons` each gain
`record_facets JSONB NOT NULL DEFAULT '{}'` — **4 columns, no new table**. A new §2.6-ter fixes
the shape: all six keys MUST be present, each carrying `value` / `state` / `evidenceType` /
`evidence`. `state` (three values) and `evidenceType` (five values) are **JSON-internal
restricted value sets, not PostgreSQL native ENUMs**, so **the enum type count stays 26**.
`value` is free text or null and MUST NOT be enumerated.

**Three MUSTs.** (1) An `evidenceType` of `label` MUST NOT be the basis of any licence
conclusion. (2) `state` `not_applicable` MUST carry evidence, and its `evidenceType` MUST NOT be
`none` or `label`. (3) Without evidence the record MUST be `unverified` / null / `none`, and
inferring `not_applicable` from a site label or metadata is forbidden. §2.6-ter also states the
classification rule for the existing cells: they are not back-filled.

**Shape declaration.** `machine/contracts/record-facets.json` declares the shape and is added to
the Tier A include list together with `docs/SPEC_ERRATUM_2026-12-16-11.md` (include 135 → 137).
No validator enforces the shape at runtime and no implementation reads it.

**Guard change required by the new resource.** `scripts/check_agent_layer.py` kept one
`VERIFICATION_RECORD_MUST_FIELDS` tuple and applied it to every JSON Schema resource, so a
second schema would have been checked against the wrong field set. It is now
`SCHEMA_MUST_FIELDS`, an explicit per-resource mapping. The verification-record entry is
**unchanged**; the record-facets entry is a **new** assertion that the schema requires all six
keys. No existing assertion was relaxed.

**Verification.** `verify_spec` on v6.39: P0 0 / P1 0, P2 37, INFO 3, 166 RV, 7923 lines, 29
chapters, 13 appendices.

**Not done in this batch.** **No pointer was moved**: every validator and document still reads
v6.38. **No migration, no ORM mapping, no Pydantic validation, no regression** — the
implementation batch is separate. Contract counts are unchanged: 41 tables / 67 endpoints / 78
error codes / **26 enum types** / 7 MCP tools / 166 RV. `machine/registered-gaps.json` still
records G-41…G-44 as `PROPOSED_NOT_APPLIED`.

### v6.39 pointers moved on 2026-12-16 (rows not rewritten)

The pointer batch for `OpenGameBase技术规格书_v6.39_公开版.md` has landed. **No contract change**:
41 tables / 67 endpoints / 78 error codes / **26 enum types** / 7 MCP tools / 166 RV.

**Validators and tests.** `tools/verify_spec.py`, `tools/check_alignment.py`,
`scripts/check_enums.py`, `scripts/check_error_codes.py`, `scripts/check_docs_i18n.py`,
`scripts/check_legal_guard.py` and `scripts/check_brand_guard.py` now read v6.39;
`scripts/render_spec_html.py` moved with them (13 occurrences), so its integrity landmark is
`文档结束（v6.39 公开版）。`. Seven unit tests moved their `SPEC` path, and
`tests/unit/test_v62_review_isolation.py` gained the v6.38 → v6.39 step in its adoption chain.
`scripts/build_agent_layer.py`'s two export strings moved, and its `SPEC_VERSION` constant —
which carries **no** `v` prefix and is therefore missed by any `[vV]6.NN` sweep — moved from
`6.38` to `6.39`. `llms.txt` moved with them.

**Documents.** `AGENTS.md`, `CONTRIBUTING.md`, `GOVERNANCE.md`, `docs/SPECIFICATION-en.md`,
`docs/README.md`, `docs/ECOSYSTEM_TAXONOMY.md`, `docs/ENGINEERING_STATUS.md` and `docs/LEGAL.md`
carry v6.39. The **historical** dated notes are **not rewritten**: `AGENTS.md`, `NOTICE` and both
READMEs each gained a new dated note instead (the `NOTICE` note is its ninth).

**Published surface.** `site/index.html` (20, EN **and** ZH i18n), `site/legal.html` (2),
`site/license.html` (2), `site/spec.html` (2), `site/assets/app.js` (5) and
`site/assets/ogb-social.svg` (2) moved to v6.39, and `scripts/build_site.py` regenerated the 26
built copies in `docs/`.

**OG card.** `site/assets/ogb-social.png` was re-rendered from the v6.39 SVG and **visually
compared** against the previous card before overwriting: the only difference is `v6.38` →
`v6.39`. This batch refreshed the OG card **before** rendering the X kit, keeping the order the
v6.35 batch got wrong; `docs/assets/ogb-social.png` and `brand/x/04-link-card-1200x630.png`
carry the same SHA-256 and the byte-identity invariant passes.

**Internal prototype.** `internal/web/assets/app.js` (22 occurrences) and the seven page footers
moved to v6.39; `internal/web/spec-zh.html` was regenerated by the renderer (v6.39, 7923 source
lines, 29 chapters, 13 appendices).

**Brand.** `brand/tools/render-x-kit.mjs` moved and the kit was re-run: all 15 copy fields are
within X limits and the three version-bearing images were **visually verified** (`V6.39` /
`v6.39`, monospace face intact, no overflow). `brand/x/`'s five PNGs and `copy-paste.txt` were
overwritten.

**Tier A.** `machine/public-manifest.json` include grows 137 → **138**:
`OpenGameBase技术规格书_v6.39_公开版.md`. The v6.39 specification batch's note already claimed the
file was included; it was not, and this batch added it. Every include entry resolves and there
are no duplicates. `machine/registered-gaps.json` is **still not** synchronised.

**Verification.** `check_alignment --strict`: **ALL ALIGNED**. `verify_spec` on v6.39: P0 0 /
P1 0, P2 37, INFO 3, 166 RV, 7923 lines. `build_agent_layer --check`: 6 files current, **13**
manifest resources verified. Full gate: **29/29 exit 0**. `tests/unit`: **1438 passed, 1 xfailed,
9 subtests**, run without `PYTHONPATH`. `packages/shared_schemas/tests`: 10 passed.

**Mutation back-test.** Ten mutations, every mutated file restored **byte-identically**
(SHA-256 verified). Eight turned a gate red: the generator's `SPEC_VERSION` left at `6.38`,
the contract layer's `authority` left at v6.38, `docs/SPECIFICATION-en.md` reverted, the Tier A
include missing the v6.39 specification, `brand/x/04` not byte-identical to the OG card, and the
**whole** published version string reverted in `site/index.html` (20 occurrences) and in
`site/assets/ogb-social.svg` (2 occurrences). Two stayed green by design, because check 2e only
requires that a file naming *any* version also names the current one. **The tenth mutation —
deleting every version string from `site/assets/ogb-social.svg` — turns the deletion guard red**,
as it has since that guard was added.

**Residual `v6.38` references are historical, not stale.** Dated notes in `AGENTS.md`, `NOTICE`,
both READMEs and the errata; this register's own rows; the retained v6.38 specification body and
its rendered copy; `machine/public-manifest.json`'s accumulated note and its retained v6.38
include entry; `tools/verify_report.json`'s `first_version` array;
`tests/unit/test_v62_review_isolation.py`'s adoption chain;
`apps/api/app/services/manifest_fetch.py`'s 「规格自 v6.37 起已定义推导规则（§28.1.1）」, which
is a version **fact** — §28.1.1 was introduced by v6.30 — and must not follow the pointer.

**Limits.** `machine/registered-gaps.json` is not synchronised. Nothing was run against a
database: this machine has no PostgreSQL, so migrations `0017` and `0018` are still unexecuted,
and the `record_facets` column has **no migration at all** — the implementation batch is separate.
Nothing was deployed; the live VPS still serves the previously uploaded `site/`. The rendered OG
card and the three X-kit images were checked by eye, not by pixel diff.

### G-41…G-44's implementation batch landed on 2026-12-16 (rows not rewritten)

**What landed.** Migration `0019_record_facets_columns` adds `record_facets JSONB NOT NULL
DEFAULT '{}'` to `games` / `assets` / `skills` / `addons` — **4 columns, no new table, no new
enum type**. The four ORM mappings are `Mapped[dict] = mapped_column(JSONB, default=dict,
nullable=False)`. `apps/api/app/schemas/record_facets.py` carries the discriminated validation.
`tests/unit/test_record_facets.py` adds 14 tests.

**The validation discriminates on `state`.** All six keys MUST be present and `extra="forbid"`
rejects a seventh key or a fifth field inside a facet.

- `verified` requires a non-empty `evidence`, and forbids `evidenceType` `none` **and `label`** —
  a site label cannot support a verified licence conclusion.
- `not_applicable` requires evidence and forbids `evidenceType` `none` or `label`.
- `unverified` requires `value=null` and `evidenceType=none`.

`value` stays free text: the tests assert that the observed values — a licence id, a territory
list, a monthly-active-user threshold, a mixed weights note — are all accepted, so the field
cannot drift into an enumeration.

**No backfill.** The migration writes no facet value. §2.6-ter states that 20 of the 36 existing
cells are `null`, 19 of them without a state field, and cannot be classified from existing data.

**One existing assertion moved with the chain.** `test_points_ledger_delta_check.py` pins the
migration head; its own comment says every new migration moves the head and that the pin exists
so a fork or an unexpected head change fails loudly. The pin moved from `0018` to `0019`. The
constraint that migration must not be declared twice is unchanged.

**Mutation back-test.** Six mutations, each restored byte-identically (SHA-256 verified), all
turning the new tests red: dropping the `label` prohibition on `verified`, dropping the evidence
requirement on `not_applicable`, dropping the `value=null` requirement on `unverified`, skipping
the `addons` table in the migration, drifting one of the four ORM mappings, and drifting
`FACET_KEYS` away from the published shape.

**Verification.** `tests/unit`: **1452 passed, 1 xfailed, 9 subtests**, run without
`PYTHONPATH`. `packages/shared_schemas/tests`: 10 passed. Full gate 29/29 exit 0.

**Not done.** **No migration was executed**: this machine has no PostgreSQL, so `0019` is
unexecuted like `0017` and `0018`. The column therefore has no runtime verification — only the
static column-level gate and the Pydantic tests. `machine/registered-gaps.json` still records
G-41…G-44 as `PROPOSED_NOT_APPLIED`; that ledger is owner-reserved.

### G-41…G-44's ledger synchronised on 2026-12-16 (rows not rewritten)

**Owner decision on 2026-12-16.** Synchronise the machine ledger after the implementation batch
landed, the same way the seven closed gaps were synchronised earlier in this session.

**Status change.** G-41, G-42, G-43 and G-44 are therefore **DONE** under the §0 legend: the
specification side landed in v6.39, the implementation side landed as migration `0019`, four ORM
mappings, the discriminated Pydantic validation and 14 regression tests, and this batch
synchronises `machine/registered-gaps.json`. The table rows above keep their historical
`PROPOSED / NOT APPLIED` text and are not rewritten.

**What changed in the ledger.** The four `specTextGaps` entries now read `DONE`. No summary,
topic or `doesNotAmend` field was touched. The ledger's DONE count moves from 9 to 13 across its
29 entries.

**Why the register still shows the historical status.** The table rows are historical by
convention and are never rewritten, so `check_gap_register_status.py` reports the four as
`declared_closed` — the ledger records the current status, the register's own prose declares the
closure, and the row keeps its dated text. That is a structural difference, not drift.

**Verification.** Contract layer regenerated (the ledger is sha256-locked in
`machine/contract-manifest.json`) and `--check` clean. `check_gap_register_status.py`: 0
CONFLICT. Full gate 29/29 exit 0. `tests/unit`: 1452 passed, 1 xfailed, 9 subtests, run without
`PYTHONPATH`. `packages/shared_schemas/tests`: 10 passed.

**Limits.** Migration `0019` was **not executed** — this machine has no PostgreSQL, so the
`record_facets` column still has no runtime verification. Nothing was deployed.

### G-71's reference normalisation landed in v6.40 on 2026-12-16 (row not rewritten)

**Owner decision on 2026-12-16.** Option 1 of the decision material: normalise §29.2's
references across all 17 rows, as a specification batch, before any §29.6 carrier is built.

**Why the references had to move first.** §29.6's `landscape_check.py` asserts that every
`us.status == done` entry's ref exists — an endpoint, a test file or a chapter heading. The
inventory found 8 rows citing a chapter **range** (`5.x` / `19.x` / `20.x` / `23.x` / `24.x` /
`26.x` / `27.x` / `28.x`) and 2 rows citing nothing. `19.x` alone resolves to ten candidate
sections, so a range cannot be verified mechanically, and a missing ref fails outright. Relaxing
the assertion is forbidden.

**What v6.40 changes.** `19.x` → 19.3 / 19.5; `20.x` → 20.3 / 20.8; `23.x` → 23.4; `24.x` →
24.1 / 24.6; `26.x` → 26.2; `27.x` → 27.4 / 27.5; `28.x` → 28.4 / 28.5; `5.x` → 19.2 / 20.3 /
24.5. The two ref-less rows gain §2.4 `games` + `GET /api/v1/search/games` and §8.1 +
`GET /api/v1/search/skills`. `docs/landscape/out_of_scope.yaml`'s `spec_version` moves from
`v6.1` to `v6.39`. `docs/SPEC_ERRATUM_2026-12-16-12.md` is the erratum; v6.39 gained a dated
historical-version note and its body was not rewritten.

**Three findings, recorded rather than decided.**

1. **The old `5.x` ref pointed at the wrong chapter.** Chapter 5 is 「文件存储与资产管理」 and its
   eight sections (5.0–5.8) contain **none** of the keywords 「不可变版本」, 「内容寻址」,
   「`yanked`」 or 「版本撤销」. Content addressing actually appears in 19.2, 20.3 and 24.5.
2. **The matrix contradicts this chapter's own backlog.** 「不可变版本 + 版本撤销」 is marked ✅ in
   §29.2, while §29.3 lists 「版本撤销（`yanked`）语义」 as **P2 · 🟡 29.5 列为 v1.1** and §29.5
   places it in the not-doing / deferred list. **The ✅ mark was not changed** — that is a
   specification conclusion and belongs to the owner.
3. **`yanked` has no implementation chapter at all.** The word occurs only in §29.1, §29.2, §29.3
   and §29.5 — the benchmarking sections themselves. The cell's own `🟡` mark is therefore
   accurate.

**Verification.** `verify_spec` on v6.40: P0 0 / P1 0, P2 37, INFO 3, 166 RV, 7942 lines, 29
chapters, 13 appendices.

**Not done in this batch.** **No pointer was moved**: every validator and document still reads
v6.39. The §29.6 carriers are still not built — `peers.yaml`, `capabilities.yaml`, `README.md`,
`scripts/landscape_check.py` and `ogbctl landscape refresh` do not exist, so RV-29.1 and RV-29.2
remain unsatisfiable. **RV-29.1's own verification still has no object**: none of the 17 rows'
refs points at a test file, so 「delete a ref's test」 cannot be performed against the current
matrix. No code, no migration, no contract count changed: 41 tables / 67 endpoints / 78 error
codes / 26 enum types / 7 MCP tools / 166 RV.

### v6.40 pointers moved on 2026-12-16 (rows not rewritten)

The pointer batch for `OpenGameBase技术规格书_v6.40_公开版.md` has landed. **No contract change**:
41 tables / 67 endpoints / 78 error codes / **26 enum types** / 7 MCP tools / 166 RV.

**Validators and tests.** `tools/verify_spec.py`, `tools/check_alignment.py`,
`scripts/check_enums.py`, `scripts/check_error_codes.py`, `scripts/check_docs_i18n.py`,
`scripts/check_legal_guard.py` and `scripts/check_brand_guard.py` now read v6.40;
`scripts/render_spec_html.py` moved with them (13 occurrences), so its integrity landmark is
`文档结束（v6.40 公开版）。`. Seven unit tests moved their `SPEC` path, and
`tests/unit/test_v62_review_isolation.py` gained the v6.39 → v6.40 step in its adoption chain.
`scripts/build_agent_layer.py`'s two export strings moved, and its `SPEC_VERSION` constant —
which carries **no** `v` prefix and is therefore missed by any `[vV]6.NN` sweep — moved from
`6.39` to `6.40`. `llms.txt` moved with them. `machine/contracts/record-facets.json`'s
`authority` string moved with them too.

**Documents.** `AGENTS.md`, `CONTRIBUTING.md`, `GOVERNANCE.md`, `docs/SPECIFICATION-en.md`,
`docs/README.md`, `docs/ECOSYSTEM_TAXONOMY.md`, `docs/ENGINEERING_STATUS.md` and `docs/LEGAL.md`
carry v6.40. The **historical** dated notes are **not rewritten**: `AGENTS.md`, `NOTICE` and both
READMEs each gained a new dated note instead (the `NOTICE` note is its tenth).

**Published surface.** `site/index.html` (20, EN **and** ZH i18n), `site/legal.html` (2),
`site/license.html` (2), `site/spec.html` (2), `site/assets/app.js` (5) and
`site/assets/ogb-social.svg` (2) moved to v6.40, and `scripts/build_site.py` regenerated the 26
built copies in `docs/`.

**OG card.** `site/assets/ogb-social.png` was re-rendered from the v6.40 SVG and **visually
compared** against the previous card before overwriting: the only difference is `v6.39` →
`v6.40`. The OG card was refreshed **before** the X kit was rendered, so `brand/x/04` carries the
same SHA-256 and the byte-identity invariant passes.

**Internal prototype.** `internal/web/assets/app.js` (22 occurrences) and the seven page footers
moved to v6.40; `internal/web/spec-zh.html` was regenerated by the renderer (v6.40, 7942 source
lines, 29 chapters, 13 appendices).

**Brand.** `brand/tools/render-x-kit.mjs` moved and the kit was re-run: all 15 copy fields are
within X limits and the three version-bearing images were **visually verified** (`V6.40` /
`v6.40`, monospace face intact, no overflow).

**Tier A.** `machine/public-manifest.json` include grows 138 → **140**:
`OpenGameBase技术规格书_v6.40_公开版.md` and `docs/SPEC_ERRATUM_2026-12-16-12.md`, with a dated
note. Every include entry resolves and there are no duplicates.

**Verification.** `check_alignment --strict`: **ALL ALIGNED**. `verify_spec` on v6.40: P0 0 /
P1 0, P2 37, INFO 3, 166 RV, 7942 lines. `build_agent_layer --check`: 6 files current, **13**
manifest resources verified. Full gate: **29/29 exit 0**. `tests/unit`: **1452 passed, 1 xfailed,
9 subtests**, run without `PYTHONPATH`. `packages/shared_schemas/tests`: 10 passed.

**Mutation back-test.** Ten mutations, every mutated file restored **byte-identically**
(SHA-256 verified). Eight turned a gate red: the generator's `SPEC_VERSION` left at `6.39`,
the contract layer's `authority` left at v6.39, `docs/SPECIFICATION-en.md` reverted, the Tier A
include missing the v6.40 specification, `brand/x/04` not byte-identical to the OG card, and the
**whole** published version string reverted in `site/index.html` (20 occurrences) and in
`site/assets/ogb-social.svg` (2 occurrences). Two stayed green by design. **The tenth mutation —
deleting every version string from `site/assets/ogb-social.svg` — turns the deletion guard red**,
as it has since that guard was added.

**References deliberately left at v6.39 or earlier.** The docstrings of migration `0019`,
`app/schemas/record_facets.py` and `tests/unit/test_record_facets.py` name the version that
introduced §2.6-ter, which is a version **fact** and must not follow the pointer.
`docs/landscape/out_of_scope.yaml` keeps `spec_version: v6.39` per the owner's ruling.
`apps/api/app/services/manifest_fetch.py` keeps 「规格自 v6.37 起已定义推导规则（§28.1.1）」 for
the same reason — §28.1.1 was introduced by v6.30.

**Limits.** The §29.6 carriers are still not built, so RV-29.1 and RV-29.2 remain
unsatisfiable, and RV-29.1's own verification still has no object because none of the 17 rows'
refs points at a test file. Migrations `0017`, `0018` and `0019` are unexecuted: this machine has
no PostgreSQL. Nothing was deployed; the live VPS still serves the previously uploaded `site/`.
The rendered OG card and the three X-kit images were checked by eye, not by pixel diff.

### G-71's implementation batch landed on 2026-12-16 (row not rewritten)

**What landed.** The §29.6 carriers now exist: `docs/landscape/peers.yaml` (21 rows),
`docs/landscape/capabilities.yaml` (20 rows, 17 with `us.status: done`),
`docs/landscape/README.md`, and `scripts/landscape_check.py` with its three assertions.
`ogbctl landscape refresh` lists the peers whose `asOf` is stale or never verified; it reuses
the checker's parser and threshold through `importlib`, so there is no second implementation.
`tests/unit/test_landscape_check.py` adds 12 tests.

**The three assertions.** (1) A `peers.yaml` row whose `asOf` is more than 180 days old warns;
a row whose `asOf` is `null` warns more strongly, because it has never been re-verified and no
date is back-filled for a review that did not happen. (2) Every `capabilities.yaml` row whose
`us.status` is `done` must carry at least one ref, and every ref must resolve — a chapter
heading in the specification, an endpoint in the OpenAPI snapshot, or a test file under `tests/`.
(3) Every `out_of_scope.yaml` item must carry `revisit_at`. Warnings do not change the exit
code; failures do. The operative specification is derived from `tools/verify_report.json`, so
the checker follows the pointer batch instead of drifting with it.

**A standard-library YAML subset.** `scripts/check_*.py` may not import a YAML library, so
`landscape_check.py` parses a deliberately small subset — nested maps, lists of maps and
scalars — and an empty parse is a failure, never a pass.

**RV-29.1 and RV-29.2 now have objects.** RV-29.1 asks that deleting a ref's test makes the
checker exit non-zero; four rows carry a `test` ref (`test_license_filter.py`,
`test_attribution.py`, `test_policy_v61.py`, `test_local_receipts.py`), so the mutation can be
performed. RV-29.2 asks that a stale `asOf` warns without blocking.

**Mutation back-test.** Six mutations, each restored byte-identically (SHA-256 verified).
Deleting a ref's test file turned the checker red. Making a verified `asOf` older than 180 days
produced a warning and **not** a failure, which is what RV-29.2 requires. Removing an
`out_of_scope` item's `revisit_at` turned it red. Pointing a test ref at a non-existent file
turned it red. An empty `peers` list and an empty file both turned it red. The empty-file
mutation first surfaced an uncaught `YamlError` traceback; `main()` now catches it and prints a
failure line, so the exit code was always right but the output is now honest.

**Verification.** `scripts/landscape_check.py`: 21 peers, 17 done capabilities, 6 out-of-scope
items, 318 headings, 66 OpenAPI paths, 11 warnings, **0 failures**. Full gate 29/29 exit 0.
`tests/unit`: **1464 passed, 1 xfailed, 9 subtests**, run without `PYTHONPATH`.
`packages/shared_schemas/tests`: 10 passed.

**Not done.** `scripts/landscape_check.py` is **not** in the 29-command gate; §29.6 calls it a
CI check, but adding it to `make check` is a gate change and was not part of this ruling. No
pointer moved. No contract count changed: 41 tables / 67 endpoints / 78 error codes / 26 enum
types / 7 MCP tools / 166 RV.

### G-71's ledger synchronised on 2026-12-16 (row not rewritten)

**Owner decision on 2026-12-16.** Record G-71 in the machine ledger and mark it closed, after
the carriers landed.

**Status change.** G-71 is therefore **DONE** under the §0 legend: the specification side named
the carriers in §29.6, §29.2's references were normalised in v6.40, and the implementation side
landed as `peers.yaml`, `capabilities.yaml`, `README.md`, `scripts/landscape_check.py` and the
`ogbctl landscape refresh` subcommand. The §3 table row above keeps its historical text and is
not rewritten.

**Why the ledger gained an entry rather than only a note.** `machine/registered-gaps.json` had
no G-71 entry: the gap was registered in the §3 table on 2026-12-16, and that table carries no
status column, so the ledger never mirrored it. The ledger's `specTextGaps` list already holds
implementation gaps — G-34's local sidecar, G-45's Tier A layering and G-47's implementation
versus §28.2.1 — so G-71 belongs there. **The ledger's own note says `specTextGaps` are
「documentation/specification-text items only」, which does not describe those three entries
accurately; that sentence was not rewritten.**

**What changed in the ledger.** One new `specTextGaps` entry with `status: DONE`, `topic`
`section-29.6-continuous-benchmarking-carriers`, and a `doesNotAmend` that records what the
closure is not: not a claim that any peer's numbers are project audit results, not a licence
authority, not a catalogue, not permission to crawl or mirror, and **not a gate change**. The
ledger now carries 30 entries, 14 of them `DONE`.

**Verification.** Contract layer regenerated (the ledger is sha256-locked in
`machine/contract-manifest.json`) and `--check` clean. Full gate 29/29 exit 0. `tests/unit`:
1464 passed, 1 xfailed, 9 subtests, run without `PYTHONPATH`. `packages/shared_schemas/tests`:
10 passed. `scripts/landscape_check.py`: 21 peers, 17 done capabilities, 6 out-of-scope items,
11 warnings, 0 failures.

**Limits.** `scripts/landscape_check.py` is still **not** in the 29-command gate. The 11
`asOf: null` warnings stay: those peers have never been re-verified, and no date is back-filled.
No pointer moved. No contract count changed: 41 tables / 67 endpoints / 78 error codes / 26 enum
types / 7 MCP tools / 166 RV.

### §29.2's merged row split in v6.41, and landscape_check entered the gate on 2026-12-16 (rows not rewritten)

**Owner decision on 2026-12-16.** Split §29.2's 「不可变版本 + 版本撤销」 row, and add
`scripts/landscape_check.py` to the `make check` gate.

**The contradiction that was resolved.** §29.2 marked one row ✅ while the same chapter says
otherwise twice: §29.3 lists 「版本撤销（`yanked`）语义」 as a **P2 backlog item**, and §29.5
defers it to **v1.1** with the reason 「yank 需要不可变版本语义配套，别半成品上线」. A
read-only check found that `yanked`, 版本撤销 and 不可变版本 occur **nowhere outside chapter
29**, while content addressing does have an implementation in 19.2, 20.3 and 24.5.

**What v6.41 changes.** The row becomes two: 「内容寻址（不可变对象）」 ✅ citing 19.2 / 20.3 /
24.5, and 「版本撤销 `yanked`」 🟡, which now agrees with §29.3 and §29.5. The matrix grows
from 20 rows to **21**. `docs/landscape/capabilities.yaml` follows the split, so
`landscape_check.py` reports 21 peers, **17 done capabilities**, 6 out-of-scope items, 11
warnings and 0 failures. `docs/SPEC_ERRATUM_2026-12-16-13.md` is the erratum; v6.40 gained a
dated historical-version note and its body was not rewritten.

**One correction to the ruling's arithmetic, recorded rather than silently applied.** The
ruling expected the done count to fall from 17 to 16. It does not: one ✅ became one ✅ plus
one 🟡, so **the count is unchanged at 17** — only the matrix's row count grows. The
specification's own change note, the erratum and `capabilities.yaml` all state 17.

**Recorded rather than decided.** The three peer columns for both new rows carry the original
merged values. The original row stated them for the merged capability only; each reference
class was not checked against each of the two capabilities separately, and no value is
back-filled for a review that did not happen.

**The gate now carries 30 commands.** `scripts/landscape_check.py` is added to `make check`
after `scripts/check_waivers.py`. The note above, which recorded that the checker was not in
the gate, keeps its historical text and is not rewritten.

**Verification.** `verify_spec` on v6.41: P0 0 / P1 0, P2 37, INFO 3, 166 RV, 29 chapters, 13
appendices. `landscape_check.py`: 0 failures. Full gate **30/30 exit 0**. `tests/unit`: 1464
passed, 1 xfailed, 9 subtests, run without `PYTHONPATH`. `packages/shared_schemas/tests`: 10
passed.

**Limits.** **No pointer was moved**: every validator and document still reads v6.40, and v6.41
is not yet in the Tier A include list. The 11 `asOf: null` warnings stay. No code and no
migration changed. Contract counts are unchanged: 41 tables / 67 endpoints / 78 error codes /
26 enum types / 7 MCP tools / 166 RV.

### v6.41 pointers moved on 2026-12-16 (rows not rewritten)

The pointer batch for `OpenGameBase技术规格书_v6.41_公开版.md` has landed. **No contract change**:
41 tables / 67 endpoints / 78 error codes / 26 enum types / 7 MCP tools / 166 RV.

**Validators and tests.** `tools/verify_spec.py`, `tools/check_alignment.py`,
`scripts/check_enums.py`, `scripts/check_error_codes.py`, `scripts/check_docs_i18n.py`,
`scripts/check_legal_guard.py` and `scripts/check_brand_guard.py` now read v6.41;
`scripts/render_spec_html.py` moved with them (13 occurrences). Seven unit tests moved their
`SPEC` path, and `tests/unit/test_v62_review_isolation.py` gained the v6.40 → v6.41 step.
`scripts/build_agent_layer.py`'s `SPEC_VERSION` — which carries **no** `v` prefix and is missed
by any `[vV]6.NN` sweep — moved from `6.40` to `6.41`. `llms.txt` and both contract resources'
`authority` strings moved with them. `docs/landscape/peers.yaml` and `capabilities.yaml` moved
their `spec_version` to v6.41.

**Documents and published surface.** `AGENTS.md`, `CONTRIBUTING.md`, `GOVERNANCE.md`,
`docs/SPECIFICATION-en.md`, `docs/README.md`, `docs/ECOSYSTEM_TAXONOMY.md`,
`docs/ENGINEERING_STATUS.md` and `docs/LEGAL.md` carry v6.41, each keeping its historical notes
and gaining a new dated one (the `NOTICE` note is its eleventh). `site/` (6 files),
`internal/web/` (8 files) and `brand/tools/render-x-kit.mjs` moved; `build_site.py` and
`render_spec_html.py` regenerated their outputs (v6.41, 7954 source lines).

**OG card.** Re-rendered from the v6.41 SVG and **visually compared** before overwriting: the
only difference is `v6.40` → `v6.41`. The OG card was refreshed **before** the X kit, so
`brand/x/04` carries the same SHA-256. The three version-bearing X images were visually
verified.

**Tier A.** `machine/public-manifest.json` include grows 140 → **142**:
`OpenGameBase技术规格书_v6.41_公开版.md` and `docs/SPEC_ERRATUM_2026-12-16-13.md`.

**A file corruption found and repaired in this batch.** `docs/landscape/capabilities.yaml` had
two `notes:` keys on one line: the v6.41 specification batch's scripted replacement omitted the
original `notes:` line, so it survived and was concatenated with the new one. The line is
repaired and the file now carries 21 capability entries with no doubled key. **This corruption
had passed the gate**: `landscape_check.py` reported 0 failures, because its restricted parser
splits a line on the first colon only and therefore read the whole doubled line as one scalar.
The parser's blind spot is real and is recorded here rather than patched in a pointer batch —
tightening it is a checker change and needs its own batch with a mutation back-test.

**Verification.** `check_alignment --strict`: **ALL ALIGNED**. `verify_spec` on v6.41: P0 0 /
P1 0, P2 37, INFO 3, 166 RV. `build_agent_layer --check`: 13 manifest resources. Full gate
**30/30 exit 0**. `tests/unit`: **1464 passed, 1 xfailed, 9 subtests**, run without
`PYTHONPATH`. `packages/shared_schemas/tests`: 10 passed. `landscape_check.py`: 21 peers, 17
done capabilities, 6 out-of-scope items, 11 warnings, 0 failures.

**Mutation back-test.** Ten mutations, every mutated file restored **byte-identically**
(SHA-256 verified). Eight turned a gate red, including the tenth — deleting every version
string from `site/assets/ogb-social.svg` — which the deletion guard catches.

**Limits.** Migrations `0017`, `0018` and `0019` are unexecuted: this machine has no PostgreSQL.
The 11 `asOf: null` warnings stay. Nothing was deployed; the live VPS still serves the
previously uploaded `site/`.

### The landscape parser's blind spot closed on 2026-12-16 (row not rewritten)

**Owner decision on 2026-12-16.** Tighten `scripts/landscape_check.py` so a doubled key on one
line and a duplicate key inside one map both fail, with regression tests and a mutation
back-test.

**The blind spot.** The v6.41 specification batch's scripted replacement left two `notes:` keys
on one line of `docs/landscape/capabilities.yaml`. The gate reported **0 failures** for it,
because the restricted parser splits a line on the first colon only and therefore read the whole
doubled line as a single scalar. The corruption was repaired in the v6.41 pointer batch, but the
parser would have let the same shape through again.

**What landed — two detectors, both tightening.**

1. `_reject_second_key_on_a_line` scans a scalar and rejects a bare `identifier:` that follows
   whitespace **outside quotes**. A colon inside quotes stays data, so URLs, Chinese colons and
   time values are unaffected — the quote guard is what keeps the rule from misreading them.
2. `_parse_map` and the list-item map builder both reject a key that already exists in the same
   map.

**Regression.** `tests/unit/test_landscape_check.py` grows from 12 to **17 tests**: the doubled
`notes:` shape, a duplicate key inside a list item, a duplicate key at the top level, a quoted
colon that must stay allowed, and an unquoted value carrying a bare second key.

**Mutation back-test.** Five mutations, each restored byte-identically (SHA-256 verified), all
turning the suite or the checker red. Disabling the second-key detector failed 2 tests;
disabling the top-level duplicate detector failed 1; disabling the list-item detector failed 1;
removing the quote guard failed 2, which shows the rule would otherwise misread quoted colons;
and **reintroducing the real corruption into `capabilities.yaml` made the checker itself fail** —
the shape that previously passed silently.

**Verification.** Full gate **30/30 exit 0**, including `scripts/landscape_check.py` (21 peers,
17 done capabilities, 6 out-of-scope items, 11 warnings, 0 failures). `tests/unit`: **1469
passed, 1 xfailed, 9 subtests**, run without `PYTHONPATH`. `packages/shared_schemas/tests`: 10
passed. No contract count changed: 41 tables / 67 endpoints / 78 error codes / 26 enum types /
7 MCP tools / 166 RV.

### §14.2's seed-dataset feasibility inventory recorded on 2026-12-16 (read-only; nothing changed)

**Owner decision on 2026-12-16.** Option 4 of the decision material: take a read-only inventory
of `internal/qc-catalog` to quantify what a full §14.2 seed dataset would actually cost, before
choosing between building it, narrowing §14.2, or leaving it open.

**The pool is large; authorisation is zero.** 73 candidate sets hold **31,495 records**:
`auto-collect.discovered` 10,272, `candidates.import.auto-1` 10,036, `scale-wave1` 4,908,
`auto-1.dedup` 3,881, `shard-agent-a` 1,686, and batch2–batch64 for the rest. Collection is not
the bottleneck.

**Authorisation is 0 of 31,495.** 21,223 records carry a `status`, and every one of them is
`candidate` with a non-empty `missing_authorization` — the field reads 「尚未获得作者或可核验控制者的投稿/授权，
故不得标为已上架」. The remaining 10,272 are raw `auto-collect` discoveries with no authorisation
field at all. **No record in the pool is authorised.**

**Licence evidence exists, but media and font facets are largely undetermined.** All 31,495
records carry a `license_evidence_url`. In `facets`, `undetermined` occurs **28,353** times, and
6,700 records state 「本轮未下载或逐项审计媒体；根许可不自动闭合第三方素材」.

**The coverage matrix cannot be read off the pool.** §14.2 asks for every engine enum at least
once, but `engine_tags` is free text with **13,163 distinct values**, including noise such as
`engine` / `engines` / `game` / `games` / `gamedev` — not the 19-value `engine_type` enum.
`category` has **277 distinct values**, 7,717 of them `unknown`. The licences §14.2 names are
present — GPL 735 + 103 + 41, AGPL 101 + 3 + 1, CC-BY-SA 22 + 1 + 1, OFL 289 — **except
`OGA-BY`, which does not occur in the pool at all**.

**What a full dataset would cost.** Collection: already done. Licence evidence URLs: already
done. What remains is a per-record media and font audit, about **96 successful author
outreaches**, a re-mapping of the free tags onto the enums, and a dedicated `OGA-BY`
collection. `seed_bot` and the 「示例数据」 badge are small engineering work. **The bottleneck is
external outreach, not engineering** — which is what G-14 already records: 「requires author
outreach; no fabricated records will ever be inserted」.

**This was a read-only inventory.** No dataset, no fixture, no seed script and no specification
text was changed. **§14.2 stays open**, and its dataset half waits on G-14's author outreach.

### The quarterly peer re-verification ran on 2026-12-16 (rows not rewritten)

**Owner decision on 2026-12-16.** Run the §29.6 quarterly SOP step on the 11 peers whose `asOf`
was `null`: read the external sites, fill `asOf` where the check was conclusive, and leave
`null` where it was not.

**Nine rows now carry `asOf: 2026-12-16`.** Kenney.nl, OpenGameArt, Unity Asset Store /
Package Manager, MCP Official Registry, Smithery, the MCP directory row (Glama / Unyly /
PulseMCP / mcp.so), the analytics row (Plausible / Umami / Satsu / Prisme / Liwan / Offen), the
registry row (npm / PyPI / crates.io / Modrinth) and the compliance row (Reuse / SPDX /
ClearlyDefined). The five rows that had no `sourceUrl` now carry one — the first entry of the
row, with every other entry named in `notes`, because one URL standing for several sites would
mislead.

**Two rows stay `null`, with the reason recorded.** Both are on the `itch.io` domain: the
「itch.io（免费/开源区）」 row and the 「Game Off / Ludum Dare / js13kGames」 row. Every fetch
of that domain returned HTML whose `GENERATOR` meta tag reads `IBM HomePage Builder 2001`,
which does not match itch.io's actual pages. **The content was treated as untrustworthy and no
`asOf` was written**, rather than recording a date for a check that could not be believed.
`landscape_check.py` now reports **2 warnings** instead of 11.

**One material change found in the comparison set.** Smithery's own announcement states that its
**MCP proxy and managed identity services shut down on 2026-10-31**; the site remains as a
public, non-proxied MCP directory now powered by Arcade.dev. The `run.tools` and
`server.smithery.ai` URLs, the Smithery API / Connect / Toolbox, accounts and API keys, and the
CLI and SDKs all stop working; paid plans were refunded and cancelled. §29.1 still records this
row's category as 「MCP 托管」 with the note 「一键接入体验标杆 + 托管网关对照」 — **that
positioning is now out of date**. Whether §29.1 should be amended is a specification decision;
this batch changed only `peers.yaml` and did not touch §29.1.

**Third-party figures were not adopted.** Unyly's directory page states its own size as
130,767+ and lists Glama 67,600+, mcp.so 20,000+ and PulseMCP 11,800+, marked 「Updated
2026-08-03 · counts are approximate public figures from each catalog」. Those are Unyly's
statements about other catalogues, so they are recorded as such in `notes` and are **not**
written as the peers' own claims or as project audit results.

**Verification.** `landscape_check.py`: 21 peers, 17 done capabilities, 6 out-of-scope items,
**2 warnings, 0 failures**. Full gate 30/30 exit 0. `tests/unit`: 1469 passed, 1 xfailed, 9
subtests, run without `PYTHONPATH`. `packages/shared_schemas/tests`: 10 passed.

**Limits.** The two `itch.io` rows remain unverified. §29.1's Smithery row still carries its
pre-shutdown positioning. No contract count changed: 41 tables / 67 endpoints / 78 error codes /
26 enum types / 7 MCP tools / 166 RV.

### Smithery's outdated positioning corrected in v6.42 on 2026-12-16 (rows not rewritten)

**Owner decision on 2026-12-16.** Option 2 of the decision material: correct §29.1's category
and §29.3's dead reference, and leave the other four Smithery references alone.

**What the re-verification established.** Smithery's own announcement states that its MCP proxy
and managed identity services shut down on **2026-10-31**; the site remains as a public,
non-proxied MCP directory powered by Arcade.dev, and the live page is titled 「Smithery · MCP
servers, now part of Arcade」.

**What v6.42 changes — two rows.** §29.1 row 7's category moves from 「MCP 托管」 to 「MCP 目录
（Arcade 旗下）」, its relationship cell records the shutdown, and its `asOf` becomes
`2026-12-16`. §29.3's P3 row 「远程托管网关（`ogb://gateway`）」 now states that its Smithery
reference no longer holds and **does not substitute another reference**.

**What deliberately did not change.** The specification names Smithery in six places; the other
four still stand. §29.2 marks 「客户端配置片段一键复制」 as a Smithery strength, which it still
is — Smithery remains a directory that hands out client config. §29.3's P1 row is already ✅.
§29.5's not-doing decision rests on sandbox cost and security responsibility, not on whether
Smithery operates. Appendix L is a historical quotation.

**Verification.** `verify_spec` on v6.42: P0 0 / P1 0, P2 37, INFO 3, 29 chapters, 13
appendices.

**Not done in this batch.** **No pointer was moved**: every validator and document still reads
v6.41, and v6.42 is not yet in the Tier A include list. No replacement reference was found for
§29.3's P3 row. No code and no migration changed. Contract counts are unchanged: 41 tables / 67
endpoints / 78 error codes / 26 enum types / 7 MCP tools / 166 RV.

### v6.42 pointers moved on 2026-12-16 (rows not rewritten)

The pointer batch for `OpenGameBase技术规格书_v6.42_公开版.md` has landed. **No contract change**:
41 tables / 67 endpoints / 78 error codes / 26 enum types / 7 MCP tools / 166 RV.

**Validators and tests.** `tools/verify_spec.py`, `tools/check_alignment.py`,
`scripts/check_enums.py`, `scripts/check_error_codes.py`, `scripts/check_docs_i18n.py`,
`scripts/check_legal_guard.py` and `scripts/check_brand_guard.py` now read v6.42;
`scripts/render_spec_html.py` moved with them (13 occurrences). Seven unit tests moved their
`SPEC` path, and `tests/unit/test_v62_review_isolation.py` gained the v6.41 → v6.42 step.
`scripts/build_agent_layer.py`'s `SPEC_VERSION` — which carries **no** `v` prefix and is missed
by any `[vV]6.NN` sweep — moved from `6.41` to `6.42`. `llms.txt` and both contract resources'
`authority` strings moved with them. `docs/landscape/peers.yaml` and `capabilities.yaml` moved
their `spec_version` to v6.42; the `v6.41` inside a `capabilities.yaml` note is historical prose
about the split and was not touched.

**Documents and published surface.** `AGENTS.md`, `CONTRIBUTING.md`, `GOVERNANCE.md`,
`docs/SPECIFICATION-en.md`, `docs/README.md`, `docs/ECOSYSTEM_TAXONOMY.md`,
`docs/ENGINEERING_STATUS.md` and `docs/LEGAL.md` carry v6.42, each keeping its historical notes
and gaining a new dated one (the `NOTICE` note is its twelfth). `site/` (6 files),
`internal/web/` (8 files) and `brand/tools/render-x-kit.mjs` moved; `build_site.py` and
`render_spec_html.py` regenerated their outputs (v6.42, 7954 source lines).

**OG card.** Re-rendered from the v6.42 SVG and **visually compared** before overwriting: the
only difference is `v6.41` → `v6.42`. The OG card was refreshed **before** the X kit, so
`brand/x/04` carries the same SHA-256. The three version-bearing X images were visually
verified.

**Tier A.** `machine/public-manifest.json` include grows 142 → **144**:
`OpenGameBase技术规格书_v6.42_公开版.md` and `docs/SPEC_ERRATUM_2026-12-16-14.md`.

**Verification.** `check_alignment --strict`: **ALL ALIGNED**. `verify_spec` on v6.42: P0 0 /
P1 0, P2 37, INFO 3, 166 RV. `build_agent_layer --check`: 13 manifest resources. Full gate
**30/30 exit 0**. `tests/unit`: **1469 passed, 1 xfailed, 9 subtests**, run without
`PYTHONPATH`. `packages/shared_schemas/tests`: 10 passed. `landscape_check.py`: 21 peers, 17
done capabilities, 6 out-of-scope items, 2 warnings, 0 failures.

**Mutation back-test.** Ten mutations, every mutated file restored **byte-identically**
(SHA-256 verified). Eight turned a gate red, including the tenth — deleting every version
string from `site/assets/ogb-social.svg` — which the deletion guard catches.

**Limits.** Migrations `0017`, `0018` and `0019` are unexecuted: this machine has no PostgreSQL.
The two `itch.io` peers still carry `asOf: null`. §29.3's P3 row still has no replacement
reference. Nothing was deployed; the live VPS still serves the previously uploaded `site/`.

---

## 3. Comparison set and ecosystem references (§29)

| ID | Gap | Required action | Priority |
|---|---|---|---|
| G-11 | §29 comparison set is out of date | Add OSGL, osgameclones, Libregamewiki, itch Open Source tag, Flathub, F-Droid, Godot Wild Jam, LibreGaming, FreeGameDev; replace "Asset Library" as the primary engine entry with Godot Asset Store (announced 2026-05-22, fully in 4.7) and note the deprecated/read-only status of the old library and the store's future trade features | P1 |
| G-12 | Comparison conclusions must not leak into marketing | Keep the comparison in the specification only; do not put competitor names in site copy (§17.6, V3-21) | P1 |
| G-13 | No structured ecosystem source register existed | Added as non-normative `ECOSYSTEM_TAXONOMY.md` + `machine/ecosystem-sources.json` in this batch. **Not** a contract | DONE (documentation only) |
| G-71 | §29.6's continuous-benchmarking carriers do not exist, so the chapter's own mechanism cannot run | Build `docs/landscape/peers.yaml`, `capabilities.yaml` and `README.md`, `scripts/landscape_check.py` (three assertions: an `asOf` older than 180 days warns; every `us.status == done` entry's ref must exist; every `out_of_scope.yaml` item needs `revisit_at`), and the `ogbctl landscape refresh` subcommand. First take a read-only inventory of the 17 rows §29.2 marks as ✅ to see how many carry a real endpoint, test file or chapter ref | P2 |

### G-11's comparison set refreshed in v6.38 on 2026-12-16 (row not rewritten)

**Owner decision on 2026-12-16.** Option 1 of the decision material: refresh §29.1 only, as a
specification batch. The §29.6 carriers are a separate gap and are not built here.

**What the read-only check found.** Every source the G-11 row names is already recorded in
`machine/ecosystem-sources.json` (97 sources), including the Godot Asset Store announcement of
2026-05-22. That register's own notes already said what §29.1 did not: `godot-asset-library` is
「Deprecated and becoming read-only; indexes rather than hosts binaries. Section 29 must stop
treating it as the primary engine entry」, and `godot-wild-jam` is 「missing from spec comparison
set」. What was missing was the normative table, not the research.

**What v6.38 changes.** §29.1 gains an `asOf` column; row 4 moves from `Godot AssetLib` to
`Godot Asset Store`; rows 13–21 add nine sources; two dated notes are appended under the table.
`docs/SPEC_ERRATUM_2026-12-16-10.md` is the erratum; v6.37 gained a dated historical-version
note and its body was not rewritten.

**The asOf honesty boundary.** Rows 4 and 13–21 carry `2026-11-29`, the source register's
`provenance.verifiedOn`. That register states `projectReverified: false` and that its counts are
the sources' own statements, so the two numbers the new rows carry are marked as source
statements and not as project audit results. Rows 1–3 and 5–12 carry `—`: no dated
re-verification of them happened in this batch, and none is recorded as if it had.

**Verification.** `tools/verify_spec.py` on v6.38: P0 0 / P1 0, P2 37, INFO 3, 166 RV, 7873
lines, 29 chapters, 13 appendices, title and closing marker both read v6.38.

**Not done in this batch.** **No pointer was moved**: every validator and document still reads
v6.37. No code, no migration, no contract count changed: 41 tables / 67 endpoints / 78 error
codes / 26 enum types / 7 MCP tools / 166 RV. `machine/public-manifest.json` and
`machine/registered-gaps.json` are not synchronised.

### G-71 registered on 2026-12-16: §29.6's benchmarking carriers do not exist (not applied)

**Why this is registered separately rather than folded into G-11.** The owner ruled on
2026-12-16 that G-11 is the §29.1 comparison set only. §29.6's mechanism is a different and
larger gap: the chapter states that comparison conclusions live in versioned assertion files
checked by CI, and almost none of that exists.

**What is missing.** `docs/landscape/` holds only `out_of_scope.yaml`. `peers.yaml`,
`capabilities.yaml` and `README.md` do not exist; `scripts/landscape_check.py` does not exist;
`ogbctl landscape refresh` does not exist (`apps/cli` has no landscape reference).
`out_of_scope.yaml` itself still reads `spec_version: v6.1` with `generated: 2026-11-29`.

**Consequences.** RV-29.1 (the checker exits 0 on a clean repository and non-zero when a ref's
test is deleted) and RV-29.2 (an `asOf` older than 180 days warns) cannot be satisfied, because
neither the checker nor `peers.yaml` exists. RV-29.6 depends on `out_of_scope.yaml`, which does
exist but whose version field is stale.

**The risk to size before building.** §29.2's capability matrix has 20 rows, of which **17 mark
ourselves ✅**. The checker's second assertion requires every `us.status == done` entry to carry a
ref that exists — an endpoint in the OpenAPI snapshot, a test file under `tests/`, or a chapter
heading. Most of the current cells cite a chapter number only, and RV-29.1 requires deleting a
ref's **test**, which presumes such refs exist. A read-only inventory of those 17 rows is the
first step; it may surface entries marked ✅ without an implementation behind them.

**Not a decision.** This registration does not decide whether the matrix's ✅ marks are accurate,
does not build any carrier, does not change §29.2, and does not schedule the work.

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

### Status note for G-36…G-39 recorded on 2026-12-15 (label drift; rows not rewritten)

Those four rows carry `REGISTERED_IMPLEMENTED_PENDING_V62`, and the §0 legend defines that label as
「… **not** in the v6.1 body; v6.2 has not been adopted」. v6.2 **was** adopted on 2026-12-05, so the
label's premise is stale. The substance of the four rows is unchanged and is not asserted here as
contract: G-36 is the free-service boundary, G-37 the edge budget, G-38 the `agent_grants` L2 table,
G-39 the two-way webhook channel. Each row's own 「What this registration is not」 column still holds —
none of them is a claim of a public deployment. `docs/SPEC_V6.2_DRAFT.md` Appendix E holds the
candidate wording and remains **DRAFT — NOT IN FORCE**.

### 2026-11-30 practice-validation evidence for G-23…G-27

G-23…G-26 come from the fourth internal QC batch. G-27 comes from the fifth batch's 27 candidates,
two holds and two rejects across infrastructure, assets, official Agent Skills, MCP and production
tools. The reproducible offline analysis is in
`internal/site-harvest/PRACTICE-VALIDATION-2026-11-30.md`; item-level permissions and coverage are in
`internal/agent-trust/`. They remain proposals, not an adopted v6.2 amendment. The internal pipeline
may add conservative regression guards for obvious false positives/negatives, but it must not present
the proposed schemas as v6.1 contract fields or turn `not_run` checks into adoption claims.

### Status note for G-34 and G-35 recorded on 2026-12-15 (rows not rewritten)

**G-34 moves to `DONE`.** The local sidecar the gap describes exists as
`packages/shared_schemas/shared_schemas/local_receipts.py` (`CHAIN_VERSION =
"OGB-LOCAL-RECEIPT-V1"`). It distinguishes the hash kinds the gap requires — `metadata_record`,
`file_content`, `skill_markdown`, `archive_manifest`, `licence_text`, plus `catalog_entry` — chains
every event to the previous digest, rejects IP addresses, e-mail addresses, tokens, raw query text
and unnecessary local paths **before anything is written**, refuses to write inside a published tree
(`PUBLIC_TREE_MARKERS`), and fails closed on tampering, truncation, a duplicate id or a broken
previous digest. `tests/unit/test_local_receipts.py` covers chain integrity and privacy
minimisation and runs in the unit suite; `apps/cli/ogbctl.py` and `apps/mcp/tools/catalog.py` both
reference the module. Under the §0 legend `DONE` means "applied in a dated batch with validators
and tests updated", and both conditions hold. The row's status cell keeps its historical
`PROPOSED / NOT APPLIED` text and is not rewritten; the row's "What this registration is not" column
stays true — this is not an endpoint, a database table, a public API or an eighth MCP tool, and it
is not authentication, authorisation or global observability.

**G-35's row says the public catalogue stays 0; that is no longer true.** The 2026-12-14 status note
already records that the public catalogue became 4 entries (game 1 / asset 2 / skill 1). The row is
kept verbatim. G-35's own status is unchanged at `PROPOSED / NOT APPLIED`, because the game-domain
evidence gate and the conservative re-review of the 38 model records have not been done.

**G-16's tooling is confirmed, not missing.** `packages/shared_schemas/shared_schemas/archive.py`
implements ogb-archive v1 creation and verification with Ed25519 signing
(`SIGNATURE_NAME = "manifest.json.sig"`), `verify_cli.py` exposes it, and
`packages/shared_schemas/tests/test_conformance.py` pins the observable verdicts against the
shipped fixtures, including unsigned-fails-closed by default and a wrong-public-key rejection. What
G-16 still lacks is **content**: the fixtures are synthetic, so there is no genuinely
offline-verifiable real sample pack.

### G-33 applied on 2026-12-15 (specification text, v6.13)

`docs/SPEC_ERRATUM_2026-12-15-09.md` adopts the facet in the specification text. §2.1 gains the
native enum `ai_provenance_type` (`human_authored` / `ai_assisted_human_refined` /
`partially_ai_generated` / `ai_generated` / `undetermined`); `games` / `assets` / `skills` / `addons`
each gain `ai_provenance` and `ai_provenance_scope`, so 8 columns and no new table. The row's
constraints are honoured: it is **not** a boolean, it expresses partial AI contribution (with a
mandatory non-empty scope) and AI-assisted-with-human-refinement (its own value), a missing
declaration is `undetermined` and is never inferred, and the text is framed as a submitter
declaration rather than legal advice for any jurisdiction. It also does not change §11.1 admission,
does not enter the §19.6 attribution text, and does not enter the `items` projection, the §3.3
filters or the sort. **Contract counts change**: enum types 25 → 26, RV 158 → 159 (RV-2.9 added).
The table row above keeps its historical `PROPOSED / NOT APPLIED` text and is not rewritten; the
implementation, migration and validators are still outstanding.

### G-30 applied on 2026-12-15 (specification text, v6.14)

`docs/SPEC_ERRATUM_2026-12-15-10.md` adopts the layer in the specification text as §8.7. The row's
constraints are honoured: frontmatter is an **optional additional layer that maps onto** the
existing sections and never replaces one; the nine-section rule is not changed; it is not a licence
relaxation and not permission to relax the evidence gate — frontmatter does not turn
`skill_md_validation = not_run` into `passed`; the standard-library-only rule of `scripts/check_*.py`
is kept, so the parser is a restricted subset with no PyYAML; and the migration scope for the **643**
records is recorded as a mandatory read-only inventory before any record enables frontmatter, with
bulk generation forbidden. **Contract counts change**: RV 159 → 160 (RV-8.10 added). The table row
above keeps its historical `PROPOSED / NOT APPLIED` text and is not rewritten; the implementation and
validators are still outstanding.

### G-30 allowed-key set corrected on 2026-12-15 (specification text, v6.15)

`docs/SPEC_ERRATUM_2026-12-15-11.md` corrects a defect the v6.14 text introduced. v6.14 §8.7 fixed
the allowed frontmatter keys at exactly six, which excluded `schema_version` — a key the project's
own `validate_skill_md` recommends in the head (absence is only a `SCHEMA_VERSION_MISSING` warning)
and which the repository's own `skills/opengamebase/SKILL.md` carries. Implementing v6.14 therefore
rejected the project's own Skill package with `FRONTMATTER_KEY_UNKNOWN: schema_version`. v6.15 makes
the allowed set **seven**: `schema_version` is allowed, optional, MUST be a string, maps to no
section, and does not change the warning. The other six keys are not relaxed. The RV count is
unchanged at 160; RV-8.10 is reworded to say "keys outside the seven allowed keys".

### G-62 registered on 2026-12-15 (SKILL.md mandatory-section count drift)

| ID | Status | Gap | Evidence | What this registration is not |
|---|---|---|---|---|
| G-62 | `PROPOSED / NOT APPLIED` | §8.1 and the shared validator disagree on how many SKILL.md sections are mandatory | §8.1's body reads 「**七节必填**」 and lists `## Dependencies` / `## Security` as **可选节**; §8.2's code sketch `REQUIRED_SECTIONS` is also seven; but `packages/shared_schemas/shared_schemas/skill_md.py:13` has `REQUIRED_SECTIONS` with **nine** entries including `Dependencies` and `Security`. The §4.1 G-30 row additionally claims §8.1 fixes nine mandatory sections, which the body does not say | Not a decision on which side is authoritative; not a change to §8.1 or to `skill_md.py`; not a relaxation of the evidence gate |

### Evidence boundary for this registration

Read from the tracked v6.13 body (§8.1, §8.2, the chapter 8 RV list) and from
`packages/shared_schemas/shared_schemas/skill_md.py`. The validator was read, not executed, and no
sandbox was run. The upstream conventions cited for the value constraints (`name` ≤ 64 with
`^[a-z0-9-]+$`, `description` ≤ 1024 forbidding `<`/`>`, `compatibility` ≤ 500, and the fact that the
upstream validator depends on PyYAML) come from the internal 2026-12-03 enablement audit, which is
unpublished and not part of the public surface. `machine/registered-gaps.json` is **not**
synchronised.

### G-62 applied on 2026-12-15 (specification text, v6.16)

`docs/SPEC_ERRATUM_2026-12-15-12.md` resolves the row above **in favour of nine**. §8.1 now reads
「九节必填」 and `## Dependencies` / `## Security` are rows of the mandatory table with the
constraints the implementation already enforces; §8.2's skeleton `REQUIRED_SECTIONS` becomes nine;
the chapter 7 request schema wording follows; §8.7's disclosure note is replaced by the ruling.
**This is a tightening, not a relaxation**: `## Security` is the gate that declares network and file
scope, a record without it has no security declaration, and a missing section stays `3024` and MUST
NOT be downgraded to a warning. **The implementation is unchanged** — `skill_md.py` already required
nine sections, so the specification now matches it. The table row above keeps its historical
`PROPOSED / NOT APPLIED` text and is not rewritten. Contract counts are unchanged (41 / 60 / 78 / 26
/ 7 / 160).

### G-31 applied on 2026-12-15 (specification text, v6.17)

`docs/SPEC_ERRATUM_2026-12-15-13.md` adopts the tiering in the specification text. Six tiers are
recorded independently; the row's constraints are honoured: it is **not** a licence or quality-floor
relaxation, it does **not** authorise executing upstream code during collection, **a higher tier
passing never implies a lower one**, `runtime_verification = not_run` stays truthful while other
tiers are pending, and a static check is never presented as a runtime claim. Storage is one JSONB
column per entity table — 4 columns, no new table, no new enum type. **Contract counts change**: RV
160 → 161 (RV-2.10 added). The table row above keeps its historical `PROPOSED / NOT APPLIED` text and
is not rewritten; the migration, ORM mapping and validators are still outstanding.

### Not done in this batch

`machine/contracts/verification-record.json` is the normative element shape, but its own `status`
(`PROPOSED / NOT APPLIED`) and `authority` (it still names v6.4) are **not** updated here, and it is
**not** moved from the Tier A exclude list into include. That file is hand-maintained and outside
`scripts/build_agent_layer.py`, so promoting it is a separate, explicitly scoped follow-up.

### G-17 / G-18 description drift recorded on 2026-12-15 (rows not rewritten)

The §4 table rows for G-17 and G-18 are kept verbatim. Two statements in them no longer describe
the repository:

- **G-17 lists "7 MCP tools" as part of what is still to be built.** They are implemented and
  aligned. `tools/alignment_report.json` reports `mcp.spec` and `mcp.code` both as
  `ogb_check_license` / `ogb_get_skill` / `ogb_install_skill` / `ogb_search_assets` /
  `ogb_search_games` / `ogb_search_skills` / `ogb_submit_skill` with `missing: []`, `extra: []` and
  `aligned: true`. What remains of G-17 is the **sandbox** — no sandbox runner exists under `apps/`;
  `apps/worker` is an ingestion worker (`github_discovery` / `invite_draft` / `gates`), not a
  sandbox — plus the rest of the self-host toolchain. The owner ruled on 2026-12-15 that the sandbox
  is treated as **not started** and is not scheduled.
- **G-18 says "214 RV checks".** The operative count is **161** (`tools/verify_report.json`:
  `rv_unique = rv_defs = 161`). The 214 figure is historical and is not the current acceptance scope.

Both rows keep their `PROPOSED` status: the sandbox, the 18 L2 routes and the item-by-item RV
acceptance are genuinely outstanding. Only the descriptions were stale, and the workflow's own
warning applies — a stale label must be verified before scheduling, not copied.

### G-21 applied on 2026-12-15 (specification text, v6.18)

`docs/SPEC_ERRATUM_2026-12-15-14.md` resolves the row above by updating §1.2 to the **actual**
stack, per the owner's ruling that the implementation must not be downgraded. Every value was read
from the repository on 2026-12-15 rather than copied from the row's 2026-11-30 measurement:
Next.js 15.1.x, FastAPI 0.165.x, Pydantic 2.14.x, SQLAlchemy 2.1.x, Alembic 1.20.x, asyncpg 0.32.x,
Meilisearch 1.12, pytest 9.2, PostgreSQL `postgres:16`; chapter 9's title follows. The row's own
"not a reason to downgrade the implementation" constraint is honoured. Contract counts are
unchanged. The table row above keeps its historical `PROPOSED / NOT APPLIED` text and is not
rewritten.

### G-63 registered on 2026-12-15 (§1.2 declares components the implementation does not have)

| ID | Status | Gap | Evidence | What this registration is not |
|---|---|---|---|---|
| G-63 | `PROPOSED / NOT APPLIED` | §1.2 declares stack components that do not exist in the implementation, and its dependency-pinning MUST does not match the build | `Tailwind CSS 3.4.x` and `Jest 29 / Playwright 1.48` are in neither `dependencies` nor `devDependencies` of `apps/web/package.json`; `rq 1.16` is in neither `apps/api/pyproject.toml` nor `apps/api/uv.lock`. Separately, §1.2's MUST requires committing `requirements.txt` and installing with `pip install --require-hashes`, while the implementation uses `pyproject.toml` + `uv.lock` (`apps/web/package-lock.json` does exist) | Not a decision to add the components or to delete the rows; not a change to §1.2's MUST; not a downgrade of the implementation |

### Evidence boundary for this registration

Read from `apps/web/package.json` (full `dependencies` and `devDependencies`),
`apps/api/pyproject.toml`, `apps/api/uv.lock` and `deploy/docker-compose.yml` on 2026-12-15. No
build, install or test was run. `machine/registered-gaps.json` is **not** synchronised.

### G-63 applied on 2026-12-15 (specification text, v6.19)

`docs/SPEC_ERRATUM_2026-12-15-15.md` resolves the row above by **narrowing the specification to the
implementation**, per the owner's ruling that the missing components are not to be added. The
Tailwind CSS row and the Jest + Playwright row are deleted, the queue row loses RQ, and the pinning
MUST becomes `pyproject.toml` + `uv.lock` with `uv.lock` authoritative and CI required to install
from the lockfile. Contract counts are unchanged. The table row above keeps its historical
`PROPOSED / NOT APPLIED` text and is not rewritten.

### G-64 registered on 2026-12-15 (the image build ignores `uv.lock`)

| ID | Status | Gap | Evidence | What this registration is not |
|---|---|---|---|---|
| G-64 | `PROPOSED / NOT APPLIED` | v6.19's MUST requires installing from the lockfile, but the container build does not use the lockfile | `apps/api/Dockerfile` lines 11–12: `COPY apps/api/pyproject.toml ./apps/api/pyproject.toml` then `RUN uv pip install --system -r apps/api/pyproject.toml`. `apps/api/uv.lock` is never copied and never read, so the image re-resolves the `>=` floors at build time. `apps/api/uv.lock` does exist and does pin exact versions (`pydantic 2.14.4`, `fastapi 0.165.0`, `sqlalchemy 2.1.9`, `alembic 1.20.1`, `asyncpg 0.32.0`, `pytest 9.2.0`, `redis 8.2.0`) | Not a decision to change the Dockerfile or to relax the MUST; not a build, install or image build — none was run |

### Evidence boundary for this registration

`apps/api/Dockerfile` was read in full on 2026-12-15; `apps/api/uv.lock` was read by pattern match.
No build, no image build, no install and no test outside the unit suite was run.
`machine/registered-gaps.json` is **not** synchronised.

### G-64 applied on 2026-12-15 (implementation fix, no specification change)

The owner ruled on 2026-12-15 to **fix `apps/api/Dockerfile` rather than relax the MUST**.
`apps/api/Dockerfile` now copies `apps/api/uv.lock` and installs in locked mode:

```dockerfile
COPY apps/api/pyproject.toml ./apps/api/pyproject.toml
COPY apps/api/uv.lock ./apps/api/uv.lock
RUN cd /srv/apps/api \
 && uv export --frozen --no-emit-project --no-dev --format requirements-txt -o /tmp/requirements.lock.txt \
 && uv pip install --system --require-hashes -r /tmp/requirements.lock.txt
```

`--frozen` keeps the lock from being updated and fails closed when it disagrees with `pyproject.toml`;
`--no-emit-project` is required because `ogb-api` is in the lock as `source = { editable = "." }`
while the application source is not copied until a later layer; `--no-dev` matches the previous
`-r pyproject.toml` behaviour. The table row above keeps its historical `PROPOSED / NOT APPLIED`
text and is not rewritten. No specification version and no contract count changed.

### Evidence boundary for this fix

Verified on this machine with `uv 0.11.19`: `uv export --frozen --no-emit-project --no-dev
--format requirements-txt` exits 0 and emits 1917 lines containing 1727 `--hash=` entries;
`uv pip install --system --require-hashes -r <that file> --dry-run` exits 0 and resolves the locked
versions (for example `sqlalchemy==2.1.9`, `uvicorn==0.55.0`). **The container image was not built**,
and no package was actually installed. `machine/registered-gaps.json` is **not** synchronised.

### G-22 applied on 2026-12-15 (specification text, v6.20)

`docs/SPEC_ERRATUM_2026-12-15-16.md` resolves the row above by **defining the five points** rather
than by removing the chapter 15 citation. RV-6.1…6.5 are added at the end of chapter 6, adopting the
candidate wording drafted on 2026-11-30 in `docs/SPEC_V6.2_DRAFT.md` Appendix D.2; Appendix D.1 (the
§1.2 pins, G-21) had already been adopted in v6.18, so the appendix is now complete. The checker was
**not** relaxed: `tools/verify_report.json` reported 「被引用但无定义行: 1 个, 例 ['RV-6.1']」 before
this batch, and that line is gone from the regenerated report because the definitions now exist.
**Contract counts change**: RV 161 → 166. The table row above keeps its historical
`PROPOSED / NOT APPLIED` text and is not rewritten.

### G-54 and G-55 applied on 2026-12-15 (specification text, v6.21)

`docs/SPEC_ERRATUM_2026-12-15-17.md` resolves both rows above.

**G-54**: the §16.2 `OFL-1.1` OSI cell was ❌; OSI's own approved-licenses page lists
`SIL OPEN FONT LICENSE / OFL-1.1 / Special Purpose`, read on 2026-12-15, and SPDX's
`isOsiApproved: true` agrees. The ❌ was a specification error, not OSI's position, and the cell is
now ✅. **Consequence carried to the next batch**: `is_osi_approved` for `OFL-1.1` becomes `TRUE`, so
§3.3's `osi_only=true` starts matching `OFL-1.1` font entries; `0001_baseline.py` still seeds
`FALSE` and `tests/unit/test_licenses_seed_alignment.py` still reads v6.20, so neither moves here.

**G-55**: `OGA-BY-3.0` / `OGA-BY-4.0` are **not SPDX identifiers** (SPDX has no `OGA-*` entry, both
detail files 404; OSI's list has none). They are project-owned ids handled per OpenGameArt's
definition, which §11.1 already states. v6.21 keeps both rows, renames nothing, and instead declares
the fact plus aligns three 「精确 SPDX id」 wordings to 「精确 id」. Deleting or renaming the rows was
rejected: they are real licences §11.1 admits.

Contract counts are unchanged. Both table rows above keep their historical `PROPOSED / NOT APPLIED`
text and are not rewritten.

### Evidence boundary for this batch

OSI's list was read from `https://opensource.org/licenses` on 2026-12-15 through a web search whose
result content reproduces the page's own table row; a direct fetch of the same URL returned a
139-byte stub and was **not** usable. Corroboration: Gentoo's `License groups/OSI-APPROVED` page and
the Hermine project's `OFL-1.1` page both record OFL-1.1 as OSI-approved. SPDX's `OGA-*` absence is
the register's own 2026-12-15 read and was not re-fetched here. No implementation file was changed;
`0001_baseline.py` and the parity test were read, not modified. `machine/registered-gaps.json` is
**not** synchronised.

### G-54 landed on 2026-12-15 (implementation batch, no specification change)

`apps/api/alembic/versions/0001_baseline.py` now seeds `is_osi_approved = TRUE` for `OFL-1.1`
(the eighth value of that row), matching the §16.2 cell v6.21 corrected to ✅. All version
pointers moved to v6.21 and the contract layer was regenerated. `tests/unit/test_licenses_seed_alignment.py`
now reads v6.21, so the three-way §16.2 ↔ seed parity is genuinely checked against the corrected
table rather than against v6.20. Consequence: §3.3's `osi_only=true` now matches `OFL-1.1` font
entries at runtime. The table row above keeps its historical `PROPOSED / NOT APPLIED` text and is
not rewritten.

### G-22 validator and regression batch recorded on 2026-12-15

`tests/unit/test_rv6_error_contract.py` (9 assertions) locks the part of RV-6.1…6.5 that is actually
true today, and deliberately does **not** assert the parts that are not.

- **RV-6.1 — asserted.** `scripts/check_error_codes.py` already enforced the three-way parity as a
  gate but no unit test locked it; the new test asserts no duplicate symbol in §6.2, all three
  artifacts matching the spec, equal counts across all four sides, and no code reference outside the
  registry.
- **RV-6.2 — partially asserted.** `AppException` raises `KeyError` for an unregistered symbol, every
  registry entry has a code / http / message, `INTERNAL_ERROR` is a documented 5xx, the envelope
  carries the symbol and no traceback, and the three mapped Starlette statuses (404 / 413 / 429)
  match their §6.2 http. The fallback gap is registered as G-65 below.
- **RV-6.3 — not satisfied, not asserted.** The implementation uses the standard library `logging`,
  not structlog; only the unhandled-exception path writes a log line; and **no error line binds the
  error-code symbol**.
- **RV-6.4 — vacuous.** No error sink (Sentry) is configured anywhere in `apps/api/app`, so the
  「若配置了」 condition is false and there is nothing to assert.
- **RV-6.5 — not satisfied, not asserted.** §12.2 describes three checks that `scripts/check_error_codes.py`
  does not perform: it names `apps/web/src/lib/api-error.ts` (the script reads `apps/web/lib/errors.ts`)
  and claims a chapter-12-table-versus-REGISTRY check that the script does not do. Because the log
  carries no symbol (RV-6.3), the runbook trace chain is broken as well.

### G-65 registered on 2026-12-15 (RV-6.2 fallback and the RV-6.3 / RV-6.5 chain)

| ID | Status | Gap | Evidence | What this registration is not |
|---|---|---|---|---|
| G-65 | `PROPOSED / NOT APPLIED` | The error-response contract has three gaps against the RV-6.1…6.5 the specification now defines | (a) `apps/api/app/core/exceptions.py` `_http` falls back to `INTERNAL_ERROR` for any unmapped Starlette status while still returning `exc.status_code`, so an unmapped 405 emits `(INTERNAL_ERROR, 405)` — a pair that does not exist in §6.2. (b) RV-6.3 requires every support-facing error line to bind the request id **and the error-code symbol**; the implementation uses stdlib `logging`, logs only on the unhandled path, and binds no symbol. (c) RV-6.5 requires a chapter 12 runbook path from the error symbol through the log back to the §6.2 row; §12.2 describes checks the script does not perform, and the log carries no symbol | Not a change to §6.2 or to the five RV texts; not a decision between fixing the handlers and narrowing the RVs; no claim that any of this was executed — only read |

### Evidence boundary for this batch

Read `scripts/check_error_codes.py`, `apps/api/app/core/errors.py`, `apps/api/app/core/exceptions.py`,
`apps/api/app/main.py`, `apps/api/app/api/deps.py` and §6.2 / §12.1 / §12.2 of v6.21. The new test
was executed (9 passed). No request was issued against a running application, no log line was
produced, and no error sink was configured. `machine/registered-gaps.json` is **not** synchronised.

### G-65 applied on 2026-12-15 (implementation fix plus specification text, v6.22)

The owner ruled on 2026-12-15 to **fix the implementation and not to narrow the RV wording**.

**Implementation** — `apps/api/app/core/exceptions.py`:

- `_http` now returns `REGISTRY[symbol].http` instead of `exc.status_code`, so an unmapped Starlette
  status can no longer emit a (symbol, HTTP) pair that does not exist in §6.2. The three mapped
  statuses (404 / 413 / 429) are unchanged because their §6.2 http already equals the status.
- A new `_log_error` helper is called by **all four** handlers; every error response now writes one
  log line binding `trace_id` plus `error_symbol` and `error_code` (RV-6.3). The unhandled path still
  logs with a traceback.

**Specification** — `docs/SPEC_ERRATUM_2026-12-15-18.md` rewrites §12.2 to the script's actual three
checks, stops naming the non-existent `apps/web/src/lib/api-error.ts`, and adds the log-chain MUST
that RV-6.3 / RV-6.5 require.

**Tests** — `tests/unit/test_rv6_error_contract.py` gains three assertions driven through a real
FastAPI app and `TestClient`: the unmapped-status path returns `REGISTRY["INTERNAL_ERROR"].http`,
`AppException` returns its symbol's §6.2 http, and every error line binds `trace_id`, `error_symbol`
and `error_code`.

**Residual, not hidden**: RV-6.3 names 「结构化应用日志（structlog 或其继任者）」. The implementation
writes standard-library `logging` records carrying the required fields through `extra=`; the binding
requirement is met, the library named in the RV is not. Adopting structlog would change
`apps/api/pyproject.toml` and `apps/api/uv.lock` and is not part of this batch.

The table row above keeps its historical `PROPOSED / NOT APPLIED` text and is not rewritten.

### Version-label drift corrected on 2026-12-15 (specification text, v6.23)

An external read-only audit found version-label drift. `docs/SPEC_ERRATUM_2026-12-15-19.md` corrects
it without changing any contract content.

- `OpenGameBase技术规格书_v6.21_公开版.md` and `OpenGameBase技术规格书_v6.22_公开版.md` both ended
  with 「**文档结束（v6.20 公开版）。**」. Each now carries its own version, and v6.23 carries its
  own. `v6.20` was already correct and was not touched. **Two already-committed historical files were
  edited, final line only**; their bodies and historical status notes are unchanged.
- `README.md` and `README.zh-CN.md` each had eight live references to v6.5; all are moved to v6.23.
  The dated status notes (`README.md` lines 115/117, `README.zh-CN.md` lines 116/118, and the two in
  `docs/SPECIFICATION-en.md`) record the state on a specific date and were **not** rewritten; a new
  dated note was appended instead.
- A stale count was found in the same pass: the roadmap row in both READMEs read 「158 regression
  verification points」. The operative count is 166 and the figure was corrected.

Contract counts are unchanged (41 / 60 / 78 / 26 / 7 / 166).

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

### G-47 applied on 2026-12-15 (implementation batch, no specification change)

Direction A landed in the working tree. `apps/api/alembic/versions/0009_usage_claims_spec_alignment.py`
renames the equivalent columns, moves `item_type` to the native ENUM, moves `status` to `state`
(`claim_state`), adds the eight missing specification columns, drops `fingerprint_matched` in
favour of `evidence`, replaces the unique constraint with `uq_claim_once` and adds the
`check_showcase_claims` trigger (the 3012 database backstop). `app/models/entities.py`,
`app/services/showcase.py`, `app/api/v1/claims_mine.py`, `app/api/v1/public_showcase.py`,
`app/api/v1/analytics_admin.py` and `app/schemas/requests.py` follow; the two opt-in switches are
now independent and each party can flip only its own. `tests/unit/test_usage_claims_alignment.py`
locks the final column set against §28.2.1, the trigger, the ORM mapping and the
evidence-never-serialised rule.

Owner decisions recorded on 2026-12-15: `claim_state` is authoritative and the `claim_status`
type is kept; the NOT NULL columns without a default are added directly (fail-closed if rows
exist); `author_id` is kept as an explicit denormalisation; `claimer_id` stays NOT NULL and the
nullable `declarant_subject` is added beside it, so anonymous registration (§28.4) is **not**
implemented and needs its own gap.

Validator change in the same batch: `tools/check_alignment.py`'s reverse ORM/ENUM check now
follows `RENAME COLUMN`, `ALTER COLUMN ... TYPE` and `DROP COLUMN`, and orders migration
statements by source line, so an ALTER-based migration is no longer invisible to it.

Not done in this batch: the case-withdrawal cascade (`author_showcase_opt_in=false`), the public
wall still aggregates `usage_claims` instead of reading `showcase_cases`, the §28.4 endpoint
paths (`/api/v1/usage-claims/*`, `/api/v1/me/usage-inbox/*`) still do not exist, and
`project_url` has no mirror-blocklist check.

### G-46 validator and regression batch applied on 2026-12-15 (rows not rewritten)

**G-46 moves to `DONE`.** The 2026-12-14 sentence above ("its validator and regression batch has not
landed") records that date and is not rewritten. Under the §0 legend `DONE` means "applied in a dated
batch with validators and tests updated"; both conditions now hold, and the row keeps its historical
`PROPOSED / NOT APPLIED` text.

Validator (`tools/verify_spec.py`, new check 8, category `SHOWCASE_OPT_IN`, **no new gate**): every
backticked `table.column` reference in the §28.0 red-line table must be `usage_claims.<a column that
really exists in the §28.2.1 DDL>`, the named showcase opt-in set must be exactly
`downstream_showcase_opt_in` + `author_showcase_opt_in`, and the whole document must contain no
unqualified `showcase_opt_in` token — which is what catches `items.showcase_opt_in`. A missing §28.0 or
§28.2.1 heading, an empty DDL parse or an empty reference set is a `P1` finding, never a silent pass;
success adds one `INFO` finding, so `tools/verify_report.json` goes from `INFO: 2` to `INFO: 3` while
`P0` and `P1` stay 0.

Regression (`tests/unit/test_usage_claims_alignment.py`, new class `TestSection280Wording`, 7 assertions,
**reusing that file's existing DDL parser instead of adding a second one**): §28.0 names exactly the two
claim-level columns, both exist in the §28.2.1 DDL, every backticked column reference resolves, the
per-claim sentence is present, the document carries no bare or item-level token, no migration adds or
renames an opt-in column onto anything but `usage_claims`, and no ORM model other than `usage_claims`
declares one.

Mutation backtest (temporary script under ignored `var/`, not committed): reverting §28.0 to the v6.3
wording, renaming a switch to a column that does not exist, dropping one switch, removing the §28.0
heading (validator and regression) or the §28.2.1 heading (validator), and adding an item-level column
in the ORM or in a migration each turn the checks red; the unmodified document stays green.

Limits of this lock: prose that names a column without backticks and without the `showcase_opt_in`
suffix is not machine-checked. The implementation side is static only (ORM attributes and
`ALTER TABLE ... ADD/RENAME COLUMN` statements) and **no migration was executed** — this machine has no
PostgreSQL, so nothing here proves the migration chain upgrades or that the `check_showcase_claims`
trigger rejects at runtime. `machine/registered-gaps.json` still records G-46 as `PROPOSED_NOT_APPLIED`;
that ledger is a Tier A public file and a status change there is publication-visible, so it awaits an
owner decision.

### v6.24 adopted on 2026-12-15: §28.5 narrowed to the implementation (G-47 follow-up, rows not rewritten)

Owner decisions on 2026-12-15, all recorded before any file was touched:

| Question | Decision |
|---|---|
| §3.2 vs §28.5 | **P-B** — §3.2 and the implementation are authoritative; §28.5 is rewritten and unimplemented endpoints become 【预留】 |
| Public usage payload | tighten: drop the count of claims without both consents, apply the <3 suppression |
| Mirror-blocklist matcher | move down into `packages/shared_schemas`; `scripts/mirror_blocklist.py` imports it — one implementation |
| Next implementation scope | batch 1 + batch 2 (no PostgreSQL needed); the case wall and curation desk stay unscheduled |

**v6.24 landed** (`docs/SPEC_ERRATUM_2026-12-15-20.md`): §3.2 gains `DELETE /api/v1/claims/{claimId}` and
`POST /api/v1/claims/{claimId}/dispute` (endpoints 60 → **62**); §28.5 is rewritten to the implemented paths
with 【预留】 markers for case detail, author inbox, curation desk, governance view and anonymous
registration; RV-28.2 names the implemented usage path and RV-28.7 is marked 【预留】. Contract counts:
41 / **62** / 78 / 26 / 7 / 166. `tools/verify_spec.py` on v6.24 reports P0 0 / P1 0 and 166 RV;
`spec_endpoints()` on v6.24 returns 62 while the code still has 60, so the two declared endpoints are
**not implemented yet** — the next batch closes that window.

**G-47 stays open.** Its table row keeps its historical text. Of the items its 2026-12-15 note listed as
not done: the endpoint-path item is now decided at specification level; the mirror-blocklist check, the
case-withdrawal cascade and the wall data source are not implemented; anonymous registration is now
explicitly 【预留】 and still needs its own gap.

**Open items observed on 2026-12-15, not yet registered as numbered gaps (owner decision pending):**
the public wall still aggregates `usage_claims` while §28.2.2 describes curated `showcase_cases`; §28.3
has no 30-day auto-reject and no one-time author notification (the repository has no outbound mail);
§28.6 points are never written to `points_ledger`; §28.7 has no `incident`, no 「正在核查」 placeholder and
no one-hour purge; §28.8 lists `ogbctl unlink` / `claims` / `inbox` / `manifest init`, which do not exist;
`fingerprint_check()` has no caller and `USAGE_SCAN_ENABLED` does not exist in `apps/api` (RV-28.9); the
§28.4 / §28.8 front-end pages do not exist, so the `/me/usage-inbox` wording there is not yet verifiable.

`machine/registered-gaps.json` not synchronised.

### Batch I applied on 2026-12-15: v6.24 pointers, implementation and regression (rows not rewritten)

The owner chose to land batch I as **one** batch — version pointers, contract-layer regeneration,
implementation and validator/regression updates together — so that no commit leaves the gate red.

**Pointers.** `tools/verify_spec.py`, `tools/check_alignment.py`, `scripts/check_error_codes.py`,
`scripts/check_enums.py`, `scripts/build_agent_layer.py`, three unit tests, `AGENTS.md`,
`CONTRIBUTING.md`, `GOVERNANCE.md`, both READMEs and `docs/SPECIFICATION-en.md` now point at v6.24, and
`build_agent_layer.py` asserts 62 endpoints. Both READMEs' endpoint rows (still 59/59 from before v6.7)
and the English guide's `60 / 60` are corrected to 62. Dated status notes are not rewritten; a new dated
note is appended in each README and in `AGENTS.md`.

**Implementation (no PostgreSQL needed, and none was used).**

- The mirror-blocklist matcher moved down to `packages/shared_schemas/shared_schemas/mirror_blocklist.py`;
  `scripts/mirror_blocklist.py` is now a thin reverse import. One implementation, no second copy;
  `scripts/check_mirror_blocklist.py` (9 checks) and `tests/unit/test_mirror_blocklist.py` (15 tests) pass.
- `showcase.validate_repo` consults the blocklist: non-https, unknown host and blocklisted host all return
  `2003 INVALID_FORMAT` (RV-28.13). An unreadable blocklist **fails closed** with `5001`.
- `item_usage` returns only `{downstreamCount}` and 0 below 3 double-opt-in claims. `confirmedTotal`,
  `myClaim` and the note field are gone — `confirmedTotal` leaked the count of claims without both consents.
- `declare` is idempotent: a repeat registration returns the first `id` with 200 and creates no row (RV-28.4).
- `author_decide` accepts only `pending_author`; `confirmed`, `rejected`, `withdrawn` and `disputed` are refused (RV-28.5).
- New `withdraw` (claimer; `pending_author` / `confirmed` → `withdrawn`) and `dispute` (author or admin;
  `confirmed` → `disputed`), with routes `DELETE /api/v1/claims/{claimId}` and `POST /api/v1/claims/{claimId}/dispute`.
- `notified_at` is **not** written: the repository has no outbound mail, and a timestamp for a notification
  that never happens would be a fabricated fact.

**Verification.** `verify_spec` on v6.24 reports P0 0 / P1 0 and 166 RV. `check_alignment --strict` reports
**ALL ALIGNED** — the 「缺 2」 window v6.24 declared is closed (62 / 62). Gate 29/29. `tests/unit` 1188
passed / 1 xfailed / 9 subtests; `packages/shared_schemas/tests` 10 passed; `unittest discover` 325 OK.
An in-memory mutation check (threshold 0, a matcher returning `None`, an unreadable blocklist) breaks the
new tests, so they are not vacuously green.

**Limits.** No migration or trigger was executed — this machine has no PostgreSQL — so nothing here proves
the `check_showcase_claims` trigger or the migration chain at runtime. `apps/api/Dockerfile` does not copy
`docs/mirror-blocklist.md`, so inside a container `validate_repo` fails closed (`5001`) until the list is
reachable; that needs a decision. Still open: case-withdrawal cascade, wall data source, `incident`,
「正在核查」 placeholder, one-hour purge, §28.6 points, 30-day auto-reject, author notification, P3 switch,
§28.8 CLI, §28.4 / §28.8 front end. `machine/registered-gaps.json` not synchronised. Two validators
(`scripts/check_docs_i18n.py`, `scripts/check_brand_guard.py`) still read the v6.4 specification; that
pre-existing drift was not touched.

### v6.25 adopted on 2026-12-15: case wall and curation desk declared (rows not rewritten)

Owner decisions on 2026-12-15, recorded before any file was touched: wall reads `showcase_cases` plus a
three-endpoint curation desk (62 → **65**); a new `showcase:curate` permission in §4.3 (admin only); the
「正在核查」 placeholder and the one-hour CDN purge are 【预留】; a dispute writes an `incidents` row (P1,
`state=open`, `fingerprint` de-duplicated). The old `usage_claims` aggregation is deleted in the
implementation batch so that no second wall survives.

**v6.25 landed** (`docs/SPEC_ERRATUM_2026-12-15-21.md`): §3.2 +3 rows; §4.3 curation row and MUST; §28.5
promotes case detail and the curation desk from 【预留】, rewrites the wall row and adds four MUSTs
(published-only, cascade on withdraw / dispute, `incident` on dispute, purge and placeholder 【预留】);
§28.2.2 carries a dated note; RV-28.6 and RV-28.8 follow. Contract counts: 41 / **65** / 78 / 26 / 7 / 166.
`tools/verify_spec.py` on v6.25 reports P0 0 / P1 0 and 166 RV; `spec_endpoints()` returns 65 while the
code still has 62, so the three endpoints are **not implemented yet**.

**Still open after this batch:** author inbox, governance view, anonymous registration (all 【预留】), the
§28.6 points, the 30-day auto-reject, the one-time author notification, the P3 switch, the §28.8 CLI and
the §28.4 / §28.8 front end. No case exists, so the wall stays empty until something is curated. No
migration or trigger was executed. `machine/registered-gaps.json` not synchronised.

### Batch 3-P+I applied on 2026-12-15: v6.25 pointers, case wall, curation desk, cascade and incident (rows not rewritten)

Landed as **one** batch so that no commit leaves the gate red.

**Pointers.** Validators, scripts, three unit tests, `AGENTS.md`, `CONTRIBUTING.md`, `GOVERNANCE.md`, both
READMEs and `docs/SPECIFICATION-en.md` now point at v6.25; `build_agent_layer.py` asserts 65 endpoints;
the README rows and the English guide move from 62 to 65. Dated status notes are not rewritten; a new
dated note is appended in `AGENTS.md` and both READMEs.

**Implementation.**

- `app/core/permissions.py` gains `showcase:curate` (admin only), judged through the single `can()` entry.
- `app/services/showcase.py` gains `list_cases`, `admin_cases`, `get_case`, `create_case`, `update_case`,
  `_assert_claims_eligible` (`3012`, listing which claim lacks which switch), `_unpublish_cases_for_claim`
  (unpublish + §28.2.2 cascade of `author_showcase_opt_in`) and `_open_dispute_incident` (P1, `state=open`,
  `fingerprint` de-duplicated). **The old `usage_claims` aggregation wall is deleted** — no second wall.
- Routes: `GET /api/v1/showcase/{slug}`, `POST /api/v1/admin/showcase`, `PATCH /api/v1/admin/showcase/{id}`.
  `GET /api/v1/showcase` and `GET /api/v1/admin/analytics/showcase` now read cases.
- `withdraw` and `dispute` now unpublish referencing cases; `dispute` also writes the incident.

**Verification.** `verify_spec` on v6.25: P0 0 / P1 0, 166 RV. `check_alignment --strict`: **ALL ALIGNED**,
endpoints **65 / 65**, missing 0 / extra 0 — the 「缺 3」 window v6.25 declared is closed. Gate 29/29.
`tests/unit` 1205 passed / 1 xfailed / 9 subtests; `packages/shared_schemas/tests` 10 passed;
`unittest discover` 342 OK. An in-memory mutation check (eligibility gate, cascade and incident disabled)
turns the new tests red, so they are not vacuously green.

**Limits.** No migration or trigger was executed (no PostgreSQL), so `check_showcase_claims` and
`uq_claim_once` are not runtime-verified. No case exists, so the wall is empty. The
`GET /api/v1/admin/analytics/showcase` payload changes from aggregated claims to case rows; its §3.2 row
is unchanged because it is an operations view. The 「正在核查」 placeholder and the one-hour purge stay
【预留】; `notified_at` is still not written; `machine/registered-gaps.json` not synchronised; two
validators still read the v6.4 specification.

### v6.26 adopted on 2026-12-15: author inbox declared (rows not rewritten)

Owner decisions: the next batch is the **author inbox**; its path follows the existing `/users/me/*`
convention (`GET /api/v1/users/me/usage-inbox`); the §28.3 30-day auto-reject is **not** scheduled because
there is no outbound mail and `notified_at` stays unwritten; `ogbctl unlink` and `ogbctl claims` join the
batch while `inbox` waits for the endpoint.

**v6.26 landed** (`docs/SPEC_ERRATUM_2026-12-15-22.md`): §3.2 +1 row (65 → **66**); §28.5 promotes the inbox
from 【预留】, keeps the decision on the implemented `author-confirm`, adds the optional `?state=` filter
on `claims/mine`, and adds the MUST that the inbox returns only the caller's claims and never `evidence` /
`confidence` / `origin`; §28.4 clarifies that `/me/usage-inbox` there is a front-end route. Contract counts:
41 / **66** / 78 / 26 / 7 / 166. `tools/verify_spec.py` on v6.26 reports P0 0 / P1 0 and 166 RV;
`spec_endpoints()` returns 66 while the code still has 65, so the endpoint is **not implemented yet**.

Still open: governance view, anonymous registration (both 【预留】), §28.6 points, 30-day auto-reject,
author notification, P3 switch, the remaining §28.8 CLI and the front-end inbox / curation pages.
`machine/registered-gaps.json` not synchronised.

### Batch 5-P+I applied on 2026-12-15: v6.26 pointers, author inbox, claims state filter and CLI (rows not rewritten)

Landed as **one** batch. Pointers, scripts, three unit tests, `AGENTS.md`, `CONTRIBUTING.md`,
`GOVERNANCE.md`, both READMEs and `docs/SPECIFICATION-en.md` point at v6.26; `build_agent_layer.py`
asserts 66 endpoints; the README rows and the English guide move from 65 to 66. Dated status notes are
not rewritten; a new dated note is appended in `AGENTS.md` and both READMEs.

**Implementation.**

- `showcase.author_inbox` returns only claims whose `author_id` equals the caller and never serialises
  `evidence`, `confidence` or `origin`; an unknown `state` is refused with `2004 INVALID_ENUM_VALUE`.
- `GET /api/v1/users/me/usage-inbox` is declared in `account.py` **before** the `/{username}` catch-all.
- `GET /api/v1/claims/mine` gains the optional `?state=` filter (unknown value → `2004`).
- CLI: `ogbctl unlink --claim <id>` (`DELETE /api/v1/claims/{claimId}`) and `ogbctl claims [--state ...]`
  (`GET /api/v1/claims/mine`), through new `_remote_get` / `_remote_delete` helpers that target
  `args.instance` only and never follow redirects with the bearer token.

**Regression.** `tests/unit/test_usage_inbox_batch5.py` (12 assertions, including a payload allowlist that
forbids the internal columns). `tests/unit/test_cli_remote_paths.py` was repointed from **v6.1** to v6.26 —
another stale pointer — and now covers all three remote verbs plus a non-vacuous path-registration check.

**Verification.** `verify_spec` on v6.26: P0 0 / P1 0, 166 RV. `check_alignment --strict`: **ALL ALIGNED**,
endpoints **66 / 66**, missing 0 / extra 0 — the 「缺 1」 window v6.26 declared is closed. Gate 29/29.

**Limits.** No migration or trigger was executed (no PostgreSQL). The inbox carries no item cards: there is
no claim → item projection, and `claimIds` are internal identifiers that must not be rendered. The front-end
inbox page, the governance view, anonymous registration, the §28.6 points, the 30-day auto-reject, the
author notification and the P3 switch remain open. `machine/registered-gaps.json` not synchronised.

### Batch 6 applied on 2026-12-15: inbox item resolution and CLI inbox / manifest init (rows not rewritten)

**No contract change**: no new endpoint, no specification version bump, §28.5 row unchanged.

- `author_inbox` now resolves each claim's item in **one query per item type** (`model.id.in_(ids)`, not
  per claim) and adds `itemName` / `itemSlug` / `itemUrl`. An item that cannot be resolved (deleted or
  missing) falls back to `null` instead of failing, and `addon` gets no `itemUrl` because `details.py`
  registers no addon detail route — no dead link is emitted.
- CLI: `ogbctl inbox [--pending]` calls `GET /api/v1/users/me/usage-inbox`; `ogbctl manifest init` writes
  an `ogb-manifest.json` v1 template locally (§28.8), refuses to overwrite without `--force`, and never
  invents an `itemId` (`uses: []`).
- Regression: `tests/unit/test_usage_inbox_batch5.py` extended with the payload allowlist, resolution,
  fallback, the addon no-link case, a batch-query assertion and the CLI registration / template shape.

**Limits.** No migration or trigger was executed (no PostgreSQL). Only the manifest **template generator**
landed — the P2 parser (RV-28.11) is still unimplemented. The front-end inbox page was explicitly not
scheduled. `machine/registered-gaps.json` not synchronised.

### Batch 7 applied on 2026-12-15: front-end pages for the claim and case surfaces (rows not rewritten)

**No contract change**: no API, no endpoint, no specification version. The three pages consume endpoints
that already exist.

- `/me/usage-inbox` — author inbox: list, confirm / reject the fact, the author-side showcase switch and
  dispute. The fact and the authorisation are separate controls with separate copy (§28.4 MUST).
- `/me/usage-claims` — my claims: downstream showcase switch and withdrawal.
- `/admin/showcase` — curation desk: the page reads `/auth/me` for the role and shows an explanation to
  non-admins; the real authorisation stays in the API's single entry `showcase:curate`. Creating a case
  requires pasting claim UUIDs because the governance view is still 【预留】; a `3012` answer is rendered
  per claim (which claim, which switch is missing) as §28.4.1 requires.
- `/me` links to both author pages; `SearchFilters` is wrapped in `Suspense` in `/search` so the page
  cannot fail the build if it ever becomes static.

**Verification.** `tsc --noEmit` 0 errors, `next lint` clean, `next build` green with all three routes
in the route table. Build artefacts were removed afterwards and `next-env.d.ts` restored.

**Limits.** The front end has no unit tests and no real API was started (no PostgreSQL on this machine),
so browser behaviour is **not** verified — only types, lint and the production build. `machine/registered-gaps.json`
not synchronised.

### Batch 8 applied on 2026-12-15: red-line fix (read-time re-check) and case item cards (rows not rewritten)

**No contract change**: no new endpoint, no specification version; the §28.5 row already promised item
cards on the case detail.

**A red-line defect was found while planning this batch and is fixed here.** `set_showcase_opt_in`
flipped a switch without unpublishing the cases that reference the claim, and the public read path
filtered only on `published_at`. The database trigger `check_showcase_claims` fires on
`showcase_cases` writes only, so it cannot see an `usage_claims` switch change. Result: after an author
or claimer turned their showcase switch **off**, a published case could stay public — a direct
violation of §28.4 (the public page must stop showing it) and of the §28.0 「默认不展示」 red line.

- **Write path**: turning either switch off now unpublishes every published case referencing the claim,
  and deliberately does **not** flip the other party's switch.
- **Read path (fail-closed)**: `list_cases` and `get_case` re-verify at read time that **every** claim of
  a case still exists, is `confirmed` and has both opt-ins; otherwise the case is not public at all
  (404 on the detail, filtered out of the wall with an accurate `total`).
- **Item cards**: `get_case` now resolves `claim_ids` into item cards (one batch query per item type),
  showing only `approved` and non-deleted items — checked in SQL **and** again in Python — with no link
  for `addon` (no detail route). The wall list deliberately stays light.
- Front end: `/showcase/[slug]` renders the cards and the 「条目卡片尚未提供」 note is gone.

**Verification.** New `tests/unit/test_case_items_batch8.py` (12 assertions: cards, unapproved omitted,
addon without link, 404 on lost consent / withdrawn / disputed / missing claim, wall filtering and
accurate total, switch-off cascade without flipping the other side). Front end: `tsc` 0 errors,
`next lint` clean, `next build` green; artefacts removed and `next-env.d.ts` restored.

**Limits.** No migration or trigger was executed (no PostgreSQL), so the read-time re-check is verified
statically only. Browser behaviour is not verified. `machine/registered-gaps.json` not synchronised.

### v6.27 adopted on 2026-12-15: full governance view declared (rows not rewritten)

Owner decisions: the next batch is the **full governance view**; it reuses `showcase:curate` (already
admin-only, so the §4.3 matrix is unchanged); the curation desk's claim picker joins the same batch;
the points batch is deferred, with `users.points` synchronised inside the service transaction and the
§28.3 `submission_events` side effect implemented together with it.

**v6.27 landed** (`docs/SPEC_ERRATUM_2026-12-15-23.md`): §3.2 +1 row (66 → **67**); §28.5 promotes the
governance view with `?state=` / `?origin=` filters, pagination and `evidence`; a new MUST makes it the
only outward surface allowed to return `evidence` and only for admin, which also settles what RV-28.1's
「对外响应」 means; the 【预留】 list narrows to anonymous registration. Contract counts: 41 / **67** / 78 /
26 / 7 / 166. `tools/verify_spec.py` on v6.27 reports P0 0 / P1 0 and 166 RV; `spec_endpoints()` returns 67
while the code still has 66, so the endpoint is **not implemented yet**.

Still open: anonymous registration (【预留】), §28.6 points (two gaps recorded for that batch: the
`uq_points_dedup` unique index of §2.11 is absent from `0001_baseline.py`, and the §28.3
`submission_events` side effect on author confirmation is not implemented), the P2 parser, the P3 switch,
the 30-day auto-reject and the author notification. `machine/registered-gaps.json` not synchronised.

### Batch 9-P+I applied on 2026-12-15: v6.27 pointers, governance view and the curation claim picker (rows not rewritten)

Landed as **one** batch. Pointers, scripts, three unit tests, `AGENTS.md`, `CONTRIBUTING.md`,
`GOVERNANCE.md`, both READMEs and `docs/SPECIFICATION-en.md` point at v6.27; `build_agent_layer.py`
asserts 67 endpoints; the README rows and the English guide move from 66 to 67. Dated status notes are
not rewritten; a new dated note is appended in `AGENTS.md` and both READMEs.

**Implementation.**

- `showcase.admin_claims` lists every non-deleted claim with `?state=` / `?origin=` filters and pagination,
  guarded by `can(actor, "showcase:curate")`; a non-admin gets `1010`. Unknown filter values are `2004`.
  It is the **only** outward surface that returns `evidence`.
- `GET /api/v1/admin/usage-claims` is registered in `admin_ops.py`.
- The curation desk now loads eligible claims from the governance view and offers checkboxes instead of
  a free-text UUID field; the page still only lists `confirmed` claims with both opt-ins, and the API's
  `3012` remains the backstop.

**Verification.** `verify_spec` on v6.27: P0 0 / P1 0, 166 RV. `check_alignment --strict`: **ALL ALIGNED**,
endpoints **67 / 67**, missing 0 / extra 0 — the 「缺 1」 window is closed. Gate 29/29; `tests/unit` 1234
passed / 1 xfailed / 9 subtests; `packages/shared_schemas/tests` 10 passed; `unittest discover` 371 OK.
Front end: `tsc` 0 errors, `next lint` clean, `next build` green; artefacts removed and `next-env.d.ts`
restored. New `tests/unit/test_admin_claims_batch9.py` (8 assertions: 1010 for non-admin, `evidence`
present for admin, `2004` on unknown state / origin, filters accepted, route and desk wiring).

**Limits.** No migration or trigger was executed (no PostgreSQL), so nothing here is runtime-verified.
Browser behaviour is not verified. `machine/registered-gaps.json` not synchronised.

### v6.28 adopted on 2026-12-15: the points specification is now implementable (rows not rewritten)

Owner decisions: the decrement is fixed at +5/+4/+3/+2/+1 within one (project + item) pair with a
cumulative cap of +25 per item; the leaderboard carrier is 【预留】 (no new endpoint); the §28.3
`submission_events` side effect uses a new `action_type` value `claim_confirmed`; the `ref_type` column
is added on the implementation side (new migration + ORM) so the specification keeps it. `users.points`
is synchronised inside the service transaction (decided earlier).

**v6.28 landed** (`docs/SPEC_ERRATUM_2026-12-15-24.md`): §2.11 `reason` gains the four §28.6 values plus a
dated note that `uq_points_dedup` only dedupes when `ref_id` is set; `action_type` gains `claim_confirmed`
(enum **type** count stays 26, values 10 → 11); §28.3 spells out the `submission_events` row; §28.6 fixes
the decrement and adds three MUSTs. Contract counts: 41 / 67 / 78 / 26 / 7 / 166 — **no endpoint added**.
`tools/verify_spec.py` on v6.28 reports P0 0 / P1 0 and 166 RV; `spec_endpoints()` is unchanged at 67.

**Not done in this batch (next batch):** the points writer, the `ref_type` column and `uq_points_dedup`
index in a migration, `claim_confirmed` in `app/db/enums.py` and in the migration's enum registry, the
`submission_events` write, and the `users.points` synchronisation. Until the pointers move,
`scripts/check_enums.py` still reads v6.27 and stays green; the enum parity check must be re-run when
they do. `machine/registered-gaps.json` not synchronised.

### Batch 10-P+I applied on 2026-12-15: v6.28 pointers, points writer, enum parity (rows not rewritten)

Landed as **one** batch so that no commit leaves the gate red. Pointers, scripts, `AGENTS.md`,
`CONTRIBUTING.md`, `GOVERNANCE.md`, both READMEs and `docs/SPECIFICATION-en.md` point at v6.28;
`build_agent_layer.py`'s version string moves 6.27 → 6.28 and the six machine exports were regenerated
(`--check` then reports 9 manifest resources verified). Dated status notes are not rewritten; a new
dated note is appended in `AGENTS.md` and both READMEs.

**Implementation.**

- Migration `apps/api/alembic/versions/0015_points_ledger_ref_type.py` adds `points_ledger.ref_type`,
  creates `uq_points_dedup (user_id, reason, ref_id)` and adds the `claim_confirmed` value to the native
  `action_type` inside `op.get_context().autocommit_block()`. `0001_baseline.py`'s `ENUMS` registry is
  synchronised to 11 values, so a fresh database is built with the value and `ADD VALUE IF NOT EXISTS`
  is an idempotent no-op on it.
- `app/db/enums.py` gains `ActionType.CLAIM_CONFIRMED`; `PointsLedger` maps `ref_type`.
- New `app/services/points.py`: `award` is idempotent on `(user_id, reason, ref_id)` and synchronises
  `users.points` inside the same transaction; `award_claim_confirmed` applies the +5/+4/+3/+2/+1
  decrement and the +25 per-item cap (summed across projects) and gives the author +2;
  `award_case_published` gives +20 / +10 once per case with the case id as `ref_id`.
- `showcase.author_decide` writes the §28.3 `submission_events` row (`action=claim_confirmed`) and calls
  `award_claim_confirmed` on confirmation; `create_case` / `update_case` call `award_case_published` on
  publish.

**Defect found and fixed inside this batch (self-review, mutation-tested).** `create_case` originally
called `award_case_published` **before** `db.add(case)` / `flush`. `ShowcaseCase.id` uses a Python-side
`default=uuid.uuid4`, which is only applied at flush, so `ref_id` was written as `NULL` — and §2.11's
v6.28 note states that `uq_points_dedup` only dedupes while `ref_id` is set, because PostgreSQL treats
NULLs as distinct in a unique index. The fix adds the row first and flushes before awarding. Removing
the `flush()` again makes the new regression red with `ref_id` reported as `None`, so the guard is not
decorative.

**Verification.** `verify_spec` on v6.28: P0 0 / P1 0, 166 RV. `check_alignment --strict`: **ALL
ALIGNED**, endpoints **67 / 67**, PG tables 41 / migrations 43, `orm_enum` 26 StrEnum classes over 42
enum columns. `scripts/check_enums.py`: **PARITY OK** across the specification, the migration `ENUMS`
registry and the Python `StrEnum` (26 / 26 / 26) — the check the v6.28 note flagged as mandatory once the
pointers moved. Gate 29/29; `tests/unit` 1247 passed / 1 xfailed / 9 subtests;
`packages/shared_schemas/tests` 10 passed; `unittest discover` 384 OK. New
`tests/unit/test_points_batch10.py` (12 assertions) plus two extended regressions in
`test_cases_batch3.py` / `test_claims_batch_i.py` that now assert the ledger rows and the
`submission_events` row instead of only the returned state.

**Limits.** No migration, trigger or transaction was executed (no PostgreSQL on this host), so the
migration chain, `uq_points_dedup` and the in-transaction `users.points` synchronisation are verified
statically only. Two un-run risks are recorded rather than hidden: `CREATE UNIQUE INDEX uq_points_dedup`
will fail on a non-empty `points_ledger` that already contains duplicate `(user_id, reason, ref_id)`
triples, and §2.11's `CHECK (delta <> 0)` is not present in the `0001_baseline.py` table definition (the
service layer refuses non-positive deltas instead). One full-suite run showed
`test_benchmark_local_mcp_concurrency.py::test_two_independent_stdio_workers_execute_all_search_types`
failing under load; it passes alone and passed in the re-run, so it is recorded as flaky, not fixed. The `CHECK (delta <> 0)` divergence named above is now
registered as **G-66** in §4.12, and the public wall's 1000-row cap as **G-67**; both await an owner
decision.

**Correction recorded on 2026-12-15 (later the same day).** The sentence above records the state at
the moment it was written and is not rewritten. G-66 has since been decided and applied — see
「G-66 applied on 2026-12-15 (migration 0016)」 in §4.12 — so 「both await an owner decision」 no
longer holds for G-66. **G-67 still does.**
`machine/registered-gaps.json` not synchronised.

**Second correction recorded on 2026-12-15 (later the same day).** G-67 has since been decided and
applied as well — see 「G-67 applied on 2026-12-15 (eligibility filter pushed into SQL)」 in §4.12 —
so 「G-67 still does」 no longer holds either. Both corrections are appended; neither earlier
sentence is rewritten.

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

## 4.5 Licence-contract gaps registered on 2026-12-15 (not applied)

These items come from the stage-1 licence batch of 2026-12-15. The same day's batch 1 aligned
the implementation to the specification (`licenses` DDL and the 28-row seed in
`apps/api/alembic/versions/0001_baseline.py`, plus the `License` ORM model) and changed no
specification text. The items below are **specification-side** and stay
`PROPOSED / NOT APPLIED` until a specification batch adopts them.

| ID | Status | Gap | What the tree shows today | What this registration is not |
|---|---|---|---|---|
| G-50 | `PROPOSED / NOT APPLIED` | §16.3's decision order covers only four identifiers | §16.2 has listed 28 rows since v6.2, but §16.3 steps 4 and 5 still enumerate `GPL-3.0-only` / `AGPL-3.0-only` / `LGPL-3.0-only` / `MPL-2.0`, so `GPL-2.0-only`, `GPL-2.0-or-later`, `LGPL-2.0-*`, `LGPL-2.1-*` and `AGPL-3.0-or-later` fall to step 8 `unknown`. §16.3's own v6.2 transition note records this and says the adopting batch must expand the table, and §16.3 still states the full combination set as `16×16=256` | Not an edit to the v6.5 body; not a relaxation of step 8; not a decision on the exact branch wording |
| G-51 | `PROPOSED / NOT APPLIED` | §11.1's admission summary does not match the §16.2 28-row table | The code row lists 13 identifiers and omits `Zlib`, `LGPL-2.0-only`, `LGPL-2.0-or-later`, `LGPL-2.1-only`, `LGPL-3.0-only`, `GPL-2.0-only`, `GPL-3.0-only` and `AGPL-3.0-only`; the asset row omits `CC-BY-3.0`, `CC-BY-SA-3.0`, `MIT`, `BSD-2-Clause`, `BSD-3-Clause`, `ISC` and `Zlib`, writes `SIL OFL 1.1` instead of `OFL-1.1`, and lists `GPL/MPL（着色器/代码类素材）` although §16.2 marks every copyleft and weak-copyleft row as not acceptable for assets. G-08 already requires a real policy/table parity test; G-10 states that shaders are reviewed under a code licence | Not an edit to the v6.5 body; not an admission decision; not a change to §16.2 |
| G-52 | `PROPOSED / NOT APPLIED` | Two acceptance items still say the `licenses` baseline has 16 rows | The chapter 16 RV item and the Appendix F (continued) Go/No-Go item both read 16 rows while §16.2 has 28 | Not an edit to the v6.5 body; not a change to the RV count (158) |
| G-53 | `PROPOSED / NOT APPLIED` | §16.2 defines no per-row `is_fsf_free` value, and four rows have no positive source | The DDL declares `is_fsf_free BOOLEAN NOT NULL DEFAULT FALSE` but the 28-row table has no column for it. SPDX `license-list-data` carries no `isFsfLibre` field for `CC-BY-3.0`, `CC-BY-SA-3.0`, `LGPL-2.0-only` and `LGPL-2.0-or-later`, and the FSF licence list page read on 2026-12-15 contains no entry for them, so the 2026-12-15 seed writes the DDL default `FALSE` for those four rows while `LGPL-2.1-*` and `LGPL-3.0-*` are `TRUE` | Not a claim that those four licences are non-free; not a decision on which source to use; not an edit to the v6.5 body |
| G-54 | `PROPOSED / NOT APPLIED` | §16.2 marks `OFL-1.1` as not OSI-approved while SPDX marks it approved | The §16.2 OSI column is ❌ for `OFL-1.1`; SPDX `license-list-data` reports `isOsiApproved: true` for `OFL-1.1`. The 2026-12-15 seed follows the specification and writes `FALSE` | Not an edit to the v6.5 body; not a claim about OSI's list beyond the SPDX export read on 2026-12-15 |
| G-55 | `PROPOSED / NOT APPLIED` | `OGA-BY-3.0` and `OGA-BY-4.0` are used as `spdx_id` but are not SPDX identifiers | SPDX `license-list-data` has no `OGA-*` entry (`licenses.json` contains no OGA id and both detail files return 404), while §16.2 and the seed use them as `spdx_id`. The seed keeps the existing `full_name` values | Not an edit to the v6.5 body; not a decision to drop the two rows |
| G-56 | `PROPOSED / NOT APPLIED` | §16.3 names `app/services/license_compat.py::check()` as the single implementation, and neither that module nor its locking test exists | The implementation is `check_compat()` in `apps/api/app/core/licensing/__init__.py`; `apps/api/app/services/` has no `license_compat.py`. The module docstring says the decision order is locked by `tests/unit/test_license_compat.py`, and that file does not exist. The existing matrix covers or-later variants only | Not a second implementation; not an edit to the v6.5 body; not a claim that any compatibility endpoint exists |
| G-57 | `PROPOSED / NOT APPLIED` | The `license_compatibility` table cannot store the "unknown" state that §16.3 step 8 requires | §16.3's DDL declares `compatible BOOLEAN NOT NULL`, while step 8 requires `compat=null` and the chapter MUST keep unknown distinguishable from incompatible. The owner's 2026-12-15 decision is to leave the DDL unchanged in this batch and register the conflict | Not an edit to the v6.6 body; not a schema or migration change; not a decision on how unknown should be stored |
| G-58 | `PROPOSED / NOT APPLIED` | 五许可分面列在迁移里可空，与规格的 NOT NULL 不一致 | 迁移 0007 用 `ADD COLUMN license_code TEXT` 等（无 NOT NULL）建列，`addons` 表同样可空；规格 §2.4 / §2.5 / §2.6 / §2.6-bis 均声明 `license_code` / `license_media` / `data_freedom` 为 NOT NULL，ORM 也声明 `nullable=False`。`name_risk_note` 两侧一致（NOT NULL DEFAULT ''），`license_font` 两侧一致（可空）。2026-12-15 新增的列级校验 `tests/unit/test_orm_migration_columns.py` 已把 12 处差异逐条锁进显式允许清单 | Not an edit to the v6.6 body; not a migration in this batch; not a decision on the backfill strategy for existing rows |

### Evidence boundary for this registration

This registration changes only this file. All statements above were read from the tracked v6.5
body, the tracked migrations, ORM and `policy_v61.py`, plus the SPDX `license-list-data`
export and the FSF licence list page, both read on 2026-12-15. `machine/registered-gaps.json`
was **not** updated: it is a published Tier A file, so adding entries is a publication-visible
change that awaits an owner decision.

### Adoption note recorded on 2026-12-15 (specification text applied in v6.6)

G-50, G-51 and G-52 are applied in the **specification text** of v6.6
(`docs/SPEC_ERRATUM_2026-12-15-02.md`): §16.3's decision order covers all 28 rows with an
explicit reserved-pair rule, §11.1's summary matches §16.2 row by row, and both acceptance items
say 28 rows. Their status stays `PROPOSED / NOT APPLIED` until the validator and regression batch
lands, following the G-46 precedent. G-56 (the implementation still lives in
`app/core/licensing/__init__.py` and no locking test exists) is unchanged by this batch.
G-53, G-54, G-55 and G-57 are not applied.

### Validator and regression batch recorded on 2026-12-15 (landed)

The independent batch required by the v6.6 erratum has landed in the working tree:
`tools/verify_spec.py`, `tools/check_alignment.py`, `scripts/build_agent_layer.py`, the machine
exports and `machine/public-manifest.json` now point at v6.6; `app/services/license_compat.py::check()`
is the single §16.3 implementation, `app/core/licensing/__init__.py` keeps only the admission
delegate and a thin alias, and the stale `ACCEPT_CODE` / `ACCEPT_ASSET` / `COPYLEFT` /
`_COMPAT_MATRIX` constants are removed. `tests/unit/test_license_compat.py` locks the 8-step order,
the counter-example, the reserved pairs, the conditional share-alike rows and all 28 × 28 = 784
combinations; `tests/unit/test_licenses_seed_alignment.py` additionally locks the
§16.2 ↔ `policy_v61` ↔ seed flag parity and the §11.1 ↔ §16.2 parity (G-08). G-50, G-51, G-52 and
G-56 are therefore applied on both the specification and the validator side; their table rows above
keep the historical `PROPOSED / NOT APPLIED` text and are not rewritten. G-53, G-54, G-55 and G-57
remain open. `machine/registered-gaps.json` was not updated.

### G-58 landed on 2026-12-15 (migration 0012)

Migration `0012_facet_columns_not_null` sets `license_code` / `license_media` /
`data_freedom` to NOT NULL on `games` / `assets` / `skills` / `addons` (12 columns) and adds
the `skills.data_freedom DEFAULT 'open'` that §2.6 declares and 0007 never created. It is
**fail-closed**: if any NULL row exists, PostgreSQL aborts the migration — no placeholder value is
ever written, because a fabricated licence would be worse than a failed migration. The column gate's
nullability allowlist is now empty, so the twelve divergences are gone rather than hidden. G-58 is
therefore **DONE** under the §0 legend; the table row keeps its historical text.

---

## 4.6 Engine enum and template-rule gaps applied on 2026-12-15 (specification text only)

G-04 and G-05-e1 are applied in the **specification text** of v6.7
(`docs/SPEC_ERRATUM_2026-12-15-03.md`): `engine_type` grows from 13 to 19 values with a normative
application-level annotation rule (import / filter targets and source-available values must not
carry the "open-source engine" badge, and no table or column may be added for the annotation); the
§2.6-bis template ambiguity is fixed fail-closed on interactive-gameplay evidence; §3.2 gains
`GET /api/v1/search/addons` (endpoints 59 → 60); §16.1 requires the two template kinds to stay
distinguishable. Their status stays `PROPOSED / NOT APPLIED` until the validator and implementation
batch lands, following the G-46 precedent: `app/db/enums.py`, the migrations, the routes,
`scripts/build_agent_layer.py` (which asserts the endpoint count) and the parity test still describe
v6.6.

### Landed on 2026-12-15 (implementation and validator batch)

The implementation and validator batch has landed: `app/db/enums.py` gains the six values,
`0001_baseline.py`'s `ENUMS` registry is synchronised to 19 values, migration
`0010_engine_type_values` adds them to existing databases inside an autocommit block,
`GET /api/v1/search/addons` exists, every version pointer now points at v6.7 (including
`scripts/check_enums.py` and `scripts/check_error_codes.py`, which were still reading v6.4), and
`scripts/build_agent_layer.py` asserts 60 endpoints. Gate 29/29 and 1050 unit tests pass. G-04 and
G-05-e1 are therefore **DONE** under the §0 legend; the rows above keep their historical text.
Open follow-up: `/api/v1/search/all` still returns three buckets and does not include addons,
because adding a bucket changes the response contract and v6.7 did not authorise it.

---

## 4.7 Licence expression, dependency and distribution gaps applied on 2026-12-15 (specification text only)

G-24, G-25 and G-03 are applied in the **specification text** of v6.8
(`docs/SPEC_ERRATUM_2026-12-15-04.md`): §16.2.1 admits restricted licence expressions (exact §16.2
leaves joined by one connector, no nesting, no mixed connectors, no new error code, no new table or
column); `dependencies` / `engine_compat` / `distribution` are added to the entity tables (8 new
columns; every `distribution` value is an outbound link); §11.1 and §16.3 follow the leaf-by-leaf
rule. Their status stays `PROPOSED / NOT APPLIED` until the validator and implementation batch
lands, following the G-46 precedent.

**G-26 is deliberately not written into the body.** The distribution-unit and
required / optional / excluded component scopes need a component-level evidence model that no
current record produces; writing it now would create unverifiable semantics and, in the table
variant, a 42nd PG table. **Re-open trigger**: the first candidate that needs a component excluded
to be compliant (same repository, several licences, one component must be dropped). Until then the
register row is the record and no placeholder field is added.

### Landed on 2026-12-15 (implementation and validator batch)

The implementation and validator batch has landed: migration
`0011_entity_metadata_columns` adds the 8 columns (written as literal SQL so the column gate can
see them) and the ORM maps them; `policy_v61` gained `parse_expression` and a `_single_verdict`
refactor so expressions reuse the single-leaf rules instead of a second copy; `license_compat`
expands an expression into leaves and combines them per §16.2.1 (upstream any-leaf for `OR`,
all-leaf for `AND`, downstream strictest); `tests/unit/test_license_expression.py` locks 14 cases
including malformed shapes and unknown leaves. All version pointers moved to v6.8 and the contract
layer was regenerated. Gate 29/29 and 1064 unit tests pass. G-24, G-25 and G-03 are therefore
**DONE** under the §0 legend; the rows above keep their historical text. G-26 stays open with its
re-open trigger.

---

## 4.8 Facet-vector compatibility applied on 2026-12-15 (specification text only)

The v6.2 delivery note registered that §16.3 still compared a single licence pair while §2.4 had
split the licence into five facets. v6.9 adds §16.3.1 (`docs/SPEC_ERRATUM_2026-12-15-05.md`):
`check_facets()` with an unconditional non-free gate (`unlicensed` / `non-free` / `mixed` or
`data_freedom = commercial` → `unknown`, never `compatible`), undeclared upstream facets treated as
`unknown` rather than a silent pass, cross-facet pairing only when both sides declare a licence,
strictest-facet combination, and a locked counter-example for "open code + non-free media". The item
stays open until the implementation and validator batch lands: `license_compat` still exposes only
`check()` and `/api/v1/compose/precheck` still reads the legacy single licence.

### Landed on 2026-12-15 (implementation and validator batch)

`app/services/license_compat.py` now exposes `check_facets()`; `check()` keeps its pair semantics.
`/api/v1/compose/precheck` calls `check_facets(_facets_of(item), {"code": target})`, so the legacy
`license_spdx` is used only for the response field while the verdict comes from the facet vector.
`tests/unit/test_license_facets.py` locks seven cases including the counter-example "code in the
§16.2 whitelist + non-free media must never be compatible against any downstream". All version
pointers moved to v6.9 and the contract layer was regenerated; gate 29/29 and 1074 unit tests pass.
The v6.2 open item is therefore closed.

One consequence to keep in mind: an **undeclared** upstream facet is `unknown` by design, so a
record whose font facet is NULL instead of `not-applicable` makes the facet check return
`unknown`. That is the intended fail-closed behaviour, not a bug.

---

## 4.9 Search licence filter semantics applied on 2026-12-15 (specification text only)

§3.3 declared `license` as comma-separated with an `osi_only=true` shortcut but defined neither,
and all three search endpoints implemented a single equality. v6.10
(`docs/SPEC_ERRATUM_2026-12-15-06.md`) defines: OR semantics over a comma-separated list of exact
§16.2 ids or §16.2.1 expressions matched against the **whole stored value** (no per-leaf matching), **422**
(`2003 INVALID_FORMAT`) on empty / NC / ND / unparseable / not-listed values (never a silent
no-op), and `osi_only` filtering on the **code facet** against the runtime `licenses` table, with
`unlicensed` / `non-free` / `mixed` / `not-applicable` and restricted-expression entries never
matching (conservative, no over-report). The rule covers all four search endpoints, including the
v6.7 `/search/addons`. The item stays open until
the implementation batch lands. The `engine` parameter is declared comma-separated in the same
table and is likewise unimplemented; it is **not** covered by this erratum.

### Landed on 2026-12-15 (implementation and validator batch)

`app/services/license_filter.py` parses and validates the multi-value `license` parameter (exact
§16.2 ids or §16.2.1 expressions, canonicalised, illegal values raise and the routes turn them into
`2003 INVALID_FORMAT`) and decides `osi_only` against the runtime `licenses` table. All four search
routes (games / assets / skills / addons) accept `license` and `osi_only`; the index documents now
carry `licenseCode` and it is a filterable attribute, so the Meilisearch path filters on the same
field as PostgreSQL. `tests/unit/test_license_filter.py` locks parsing, rejection and the
conservative `osi_only` rule; `tests/unit/test_search_license_filter.py` locks that every route
accepts `osi_only` and that no route silently skips the filter. The item is closed; the `engine`
multi-value parameter remains unimplemented and is not covered.

---

## 4.10 Attribution rendering for restricted licence expressions applied on 2026-12-15 (specification text only)

§16.2.1 (v6.8) ends with a MUST: the attribution text renders leaf by leaf in the written order of the
expression, `OR` must convey "either may be chosen" and `AND` must list every leaf. §19.6 (v6.5) had
no branch for an expression facet at all — rule 2 gives every line a single `{SPDX}` slot, rule 3's
value table covers only `not-applicable` / `unlicensed` / `non-free` / `mixed`, rule 5's first-line
invariant does not say which line is first once the primary facet expands into several, and rule 6's
CC0 / Unlicense header note has no trigger condition under a mixed expression. v6.11
(`docs/SPEC_ERRATUM_2026-12-15-07.md`) closes the seam in the specification text.

| ID | Status | Gap | What v6.11 does | What this registration is not |
|---|---|---|---|---|
| G-59 | `PROPOSED / NOT APPLIED` | §16.2.1's per-leaf attribution MUST has no rule in §19.6 | §19.6 gains the expression branch: one line per leaf in written order; `OR` appends the fixed suffix `（可任选其一）` to every leaf line of that facet; `AND` appends nothing; a single leaf is unchanged; `suggestedCitation` and the `attribution.txt` first line are the first leaf line of the primary facet; the CC0 / Unlicense header note appears only when no leaf of any line-producing facet requires attribution | Not an implementation; not a change to §16.2.1, §16.3, §16.3.1 or §3.3; not a change to any table, column, enum type, error code, endpoint or MCP tool; not a change to the RV count (158) |

### Status note for G-48 / G-49 recorded on 2026-12-15 (description drift; rows not rewritten)

The §4.4 table rows for G-48 and G-49 describe the **v6.4** body and are kept verbatim. Since
`0f25628` (v6.5, 2026-12-15) §19.6 no longer carries a single `{SPDX}` slot: it is the per-facet rule
recorded in `docs/SPEC_ERRATUM_2026-12-15.md`. G-48's "v6.4 today" column therefore no longer
describes the operative text, and the same holds for G-49's carrier column, because the static
read-only catalogue carrier (`suggestedCitation` plus `attributionTxt`, with `attribution` as the
required `{copyrightHolder}` input) is already written into §19.6. Both rows keep their historical
`PROPOSED / NOT APPLIED` status on purpose: the v6.5 commit message records that they stay open until
the validator and regression batch lands, following the G-46 precedent. What remains open for both is
implementation, not specification text.

### Evidence boundary for this registration

Read from the tracked v6.10 body (§19.6 rules 1–6, §16.2.1, the chapter 19 RV item, the Appendix F
item and the §19.1 reserved row) and from `site/catalog.json`, whose four published entries all hold
single SPDX ids and no expression. `policy_v61._side` and `parse_expression` were read, not executed.
`suggestedCitation` / `attributionTxt` / `attribution.txt` / `def …attribution` have zero hits in
`apps/`, `scripts/` and `tests/`; the only hit for the string anywhere is a sentence in
`internal/web/app/legal/dmca/page.tsx`. No implementation, validator, regression test, publication,
push or deployment. `machine/registered-gaps.json` is **not** synchronised: it is a Tier A public
file and appending to it is a publication-visible change that awaits an owner decision.

### Landed on 2026-12-15 (implementation and validator batch)

`apps/api/app/services/attribution.py` is the single §19.6 implementation. It reuses
`policy_v61._side` for the primary facet, `parse_expression` and `normalize_spdx_16_2` for
expressions, and `REQUIRES_ATTRIBUTION_SPDX` for the header-note condition, so no second copy of
the §16.2 obligation table exists; `tests/unit/test_attribution.py` asserts that the module
hardcodes no SPDX identifier at all. Lines are generated per facet and, inside a facet, per leaf in
written order; `OR` appends the fixed suffix `（可任选其一）` to every leaf line, `AND` and single
leaves append nothing; illegal facet values raise instead of degrading silently.
`tests/unit/test_attribution.py` (24 assertions) locks the template, the facet order, the leaf
order, the suffix rules, the first-line invariant, the header-note condition, fail-closed
behaviour and determinism. All version pointers moved to v6.11 and the contract layer was
regenerated; the Tier A include list gained the v6.11 specification and erratum 07, which batch A
had left as dangling references. G-59 is applied on both the specification and the implementation
side; its table row keeps the historical `PROPOSED / NOT APPLIED` text and is not rewritten.

### G-48 closed on 2026-12-16; G-49 stays open (rows not rewritten)

**G-48 moves to `DONE`.** The 2026-12-15 status note above records that what remained open for
G-48 and G-49 was implementation, not specification text. For G-48 that implementation is in the
tree and green: `apps/api/app/services/attribution.py` renders one line per facet in
`code` → `media` → `font` with the primary facet first, writes `unlicensed` / `non-free` /
`mixed` verbatim without a suffix, omits a `not-applicable` facet, appends the fixed
`（可任选其一）` suffix to every `OR` leaf line and nothing to `AND` or single leaves, keeps
`data_freedom` and `name_risk_note` out of the text entirely (they are not parameters of
`build_attribution`), and takes `suggestedCitation` from the primary facet's first attribution
line. `tests/unit/test_attribution.py` locks each of those, plus fail-closed behaviour,
determinism, reuse of `policy_v61._side` and the absence of any hardcoded SPDX table. Every
clause of §4.4's proposed direction for G-48 is therefore implemented, and the specification
side was applied in v6.5, v6.11 (G-59) and v6.12 (G-60 / G-61). Under the §0 legend `DONE` means
「applied in a dated batch with validators and tests updated」, and both conditions hold.

**G-49 stays `PROPOSED / NOT APPLIED`.** §19.6 names the static-catalogue carrier — the entry
fields `suggestedCitation` and `attributionTxt` — but nothing carries them: `attributionTxt` has
**zero** hits in `apps/`, `scripts/`, `tests/`, `site/` and `packages/`, and `suggestedCitation`
appears only inside `attribution.py` itself. The four approved entries in
`internal/approved-catalog/entries.json` do carry every input the generator needs (`name`,
`attribution`, `license_code`, `license_media`, `license_font`), so the missing piece is the
**projection, not the data**. This is **not** advanced here because it needs an owner decision on
three points: whether `scripts/build_site.py` may import `apps/api` (it is standard-library-only
today and `apps/**` is Tier B), whether the attribution text is instead precomputed into the
approved-entry source at approval time, and whether changing the published `catalog.json` /
`catalog.jsonl` payload is authorised now. §19.6 rule 5 forbids a second copy of the §16.2
obligation table, so a third option is not available.

**Evidence boundary.** `attribution.py`, `tests/unit/test_attribution.py`,
`scripts/build_site.py`'s import list and the approved-entry source were **read**; the generator
was **not** executed against the four entries and no catalogue file was regenerated. No
specification text, migration, validator, endpoint or published payload was changed by this note.

### G-49 closed on 2026-12-16: the static-catalogue carrier is implemented (rows not rewritten)

**Owner decision on 2026-12-16.** Two decisions, both recorded here. (1) The published
`catalog.json` / `catalog.jsonl` payload is authorised to gain `suggestedCitation` and
`attributionTxt` per item — additive only, no field removed, no count change. (2) Between the two
carrier options the text is **computed in `scripts/build_site.py`** by lazily importing
`app.services.attribution`, rather than precomputed into the approved-entry source. The
alternative was rejected because a stored rendering is a second copy that nothing would reconcile
against the generator when §19.6 changes.

**What landed.** `build_site.py` gains `PUBLIC_ATTRIBUTION_FIELDS`, a lazy `_attribution_module()`
and `public_attribution()`; `public_item()` now adds both fields on top of the whitelisted
projection. The import sits **inside the function**, so the builder stays importable wherever
`apps/` is absent, and `scripts/dry_run_listing.py`'s throwaway copy now carries `apps/api/app`
because the dry run builds inside that copy. `year` and `canonical_url` are **not** passed: the
entry source has neither, §19.6 rule 7 omits a missing field, and mapping `sourceUrl` onto
`{canonicalUrl}` is a semantic decision that was not made.

**Guards.** New `tests/unit/test_build_site_imports.py` (5 assertions) locks: the builder's import
set is standard-library only apart from the single allowed `app.services.attribution` import; that
import exists exactly once and is **not** module level; a clean interpreter's **delta** after
projecting an item adds nothing but stdlib plus `app`; the two fields equal the generator's output;
and an entry whose primary facet produces no line fails closed.

**Mutation backtest.** Five mutations, each turning the new file red, with `build_site.py` restored
byte-identically (SHA-256 verified) every time: a non-stdlib module-level import; the generator
import moved to module level; a third-party module pulled through `__import__` — the AST guard
stays green there, which is exactly why the runtime delta guard exists; the carrier hardcoded
instead of computed; and the carrier dropped from the projection.

**Verification.** Gate 29/29. `tests/unit` 1381 passed / 1 xfailed / 9 subtests (1376 before this
batch). Public counts unchanged at 4. `check_public_web.py` and `check_site_ui.py` are unaffected
because neither pins the item field set, and `site/assets/app.js` does not read `catalog.json`.

**G-49 moves to `DONE`** under the §0 legend: the gap was that a static read-only catalogue had no
carrier for the `attribution.txt` artifact, and §19.6's equivalent carrier now exists in the
published payload. Its row keeps the historical `PROPOSED / NOT APPLIED` text.

**Still open, and not folded into this closure.** (a) `year` and `canonicalUrl` are absent from the
entry source, so the rendered line carries no year and no link to the work; the site has no
per-item page, so there is no canonical URL to cite. Whether entries should gain those fields, or
whether per-item pages should exist, is a separate decision. (b) The runbook's D13 still records
that the `attribution` field's semantics are undefined; the generator consumes it as
`{copyrightHolder}`. (c) The standalone `<slug>/attribution.txt` file stays reserved for the
package-publication stage, as §19.6 states.

**Correction of an earlier sentence.** The G-48 note above says the generator was **not** executed
against the four entries and that no catalogue file was regenerated. That describes the state when
that note was written; this batch did both. The sentence is not rewritten.

**Correction recorded on 2026-12-16 (same batch, after an independent re-run).** An independent
full-suite run without `PYTHONPATH` reported 1367 passed and 14 errors: `tests/unit/test_deploy_site.py`
builds a throwaway repo that copies `site/`, two scripts, `deploy/` and the entry source, but not
`apps/`, so the new lazy import could not resolve there. The fixture now carries `apps/api/app`,
exactly as the dry-run copy does. The verification recorded above was run **with** `PYTHONPATH`
pointing at `apps/api`, and `_attribution_module()` silently borrowed that package — which is why a
broken fixture passed a full-suite run. The builder now refuses that fallback: it fails when
`apps/api/app` is absent, and it fails when `app.services.attribution` resolves outside this tree.
Four mutations confirm both are load-bearing, including one that reproduces the original silent
masking (both checks off + fixture copy off + `PYTHONPATH` set → 14 passed). Both environments now
report 1381 passed / 1 xfailed / 9 subtests, with no error and no added skip.

---

## 4.11 Attribution rule conflicts found while implementing on 2026-12-15 (not applied)

Implementing §19.6 surfaced two contradictions inside the v6.11 rules. Neither is resolved here:
the implementation takes a documented reading and the conflicts are registered for a specification
decision.

| ID | Status | Gap | Reading taken by the implementation | What this registration is not |
|---|---|---|---|---|
| G-60 | `PROPOSED / NOT APPLIED` | Rule 6 requires the **first line** of `attribution.txt` to equal `suggestedCitation`, while rule 8 requires the CC0 / Unlicense note to sit at the **top** of the file and appear exactly once. When the note is present the two cannot both hold | The note is a preamble above all attribution lines; `suggestedCitation` always equals the first **attribution line**. The invariant holds for the first attribution line, not for the file's first line when the note is present | Not a change to the v6.11 body; not a decision that the note should move below the first line |
| G-61 | `PROPOSED / NOT APPLIED` | Rule 5 makes `media` the primary facet for an asset, rule 6 requires the first line to equal `suggestedCitation`, and rule 1 fixes the line order as `code` → `media` → `font`. For an asset the three cannot all hold, because `media` is the second line | Invariant first: the primary facet's line comes first and the remaining facets keep `code` → `media` → `font`. An asset therefore reads `media` → `code` → `font`; game / skill / addon are unaffected | Not a change to the v6.11 body; not a decision to relax rule 6 or to reorder rule 1 |

### Evidence boundary for this registration

Both conflicts were found by writing `tests/unit/test_attribution.py` against the committed v6.11
text; the first draft of that test asserted the rule-6 invariant and failed for an asset. The
implementation was read and its tests were executed; no endpoint, table, column, enum type, error
code or MCP tool was touched. `machine/registered-gaps.json` is **not** synchronised: it is a
Tier A public file and appending to it is a publication-visible change that awaits an owner
decision.

### Applied on 2026-12-15 (specification text, v6.12)

`docs/SPEC_ERRATUM_2026-12-15-08.md` adopts both readings in the specification text: rule 1 now
fixes the **generation** order while rule 6 fixes the **output** order as primary facet first with
the remaining facets keeping `code` → `media` → `font`, so an asset reads `media` → `code` →
`font`; and the first-line invariant now binds the **first attribution line**, with the CC0 /
Unlicense note defined as a preamble above every attribution line. Both acceptance items say the
same. The §19.1 row is corrected to state that the generation function exists and that only the
export half stays reserved. G-60 and G-61 are therefore applied in the specification text; their
table rows above keep the historical `PROPOSED / NOT APPLIED` text and are not rewritten. The
implementation and its tests already take this reading, so no validator or regression change
follows; the version pointers move in the next batch.

---

## 4.12 Points and showcase-wall divergences found on 2026-12-15 (not applied)

Both items were found while landing batch 10-P+I (the §28.6 points writer). Neither is resolved
here: they are registered for an owner decision. No specification text, migration, ORM model,
service or validator was changed by this registration.

| ID | Status | Gap | Evidence | What this registration is not |
|---|---|---|---|---|
| G-66 | `PROPOSED / NOT APPLIED` | §2.11's DDL declares `CHECK (delta <> 0)` on `points_ledger.delta`, and no migration or ORM model creates that constraint | §2.11 of the operative specification reads `delta INTEGER NOT NULL CHECK (delta <> 0)`; the same line is present in **every** specification version this repository tracks, from `v6.1_校验修订版` through v6.28 (28 files, read by pattern match on 2026-12-15). The implementation does not carry it: `apps/api/alembic/versions/0001_baseline.py:282` reads `delta INTEGER NOT NULL` with no `CHECK`, `apps/api/app/models/entities.py:343` maps `delta: Mapped[int] = mapped_column(Integer, nullable=False)` with no `CheckConstraint`, and no migration in `apps/api/alembic/versions/` adds one — a `CHECK` search over that directory returns constraints on other tables only, none of them `points_ledger`. `tools/check_alignment.py --strict` reports `ALL ALIGNED` because its schema check compares table and column **names** (41 tables / 43 migrations), not `CHECK` constraints, and `tests/unit/test_orm_migration_columns.py` locks column nullability only — no checker in the 29-item gate covers this | Not a change to §2.11; not a migration; not a decision between adding the constraint and narrowing the DDL; not a claim that a zero delta was ever written — `app/services/points.py::award` returns early on `delta <= 0`, and no code path was executed (no PostgreSQL on this host) |
| G-67 | `PROPOSED / NOT APPLIED` | The public case wall silently truncates its result set at 1000 rows, so `total` is understated and cases past the 1000th never appear | `apps/api/app/services/showcase.py:401-414` (`list_cases`) fetches `select(ShowcaseCase).where(published_at IS NOT NULL, deleted_at IS NULL).order_by(featured DESC, sort_weight DESC, published_at DESC).limit(1000)`, then filters those rows by claim eligibility, then derives `total = len(visible)` and slices the requested page. §28.5's wall row declares pagination with **no** cap (「公开案例墙（分页）：只返回 `showcase_cases` 中已发布的案例」), and §3.0's baseline MUST reads 「分页统一 `page`（≥1）+ `perPage`（1–100，默认 20）；超限时返回 `2001 VALIDATION_ERROR`，不静默裁剪」. Beyond 1000 published cases the cap truncates the set before the filter, so both `total` and the page contents are wrong and no error is returned | Not a change to §3.0 or §28.5; not a decision between pushing the eligibility filter into SQL, raising the cap, or declaring a cap in the specification; not a claim that more than 1000 published cases exist — the public catalogue size is 4 and no case has been curated, so the branch is currently unreachable |

### Evidence boundary for this registration

Both rows were read from tracked files on 2026-12-15: the specification by line and pattern match,
`0001_baseline.py`, `entities.py`, `showcase.py` and the `apps/api/alembic/versions/` directory by
content search. No migration, trigger or query was executed (no PostgreSQL on this host), so neither
item is runtime-verified. `0008_item_type_check.py` is the existing precedent for this class of
divergence — it adds exactly the `CHECK` constraints the specification declares and the baseline
omits, and its own docstring records further specification-versus-implementation `CHECK` gaps it
deliberately did not close. `machine/registered-gaps.json` is **not** synchronised: it is a Tier A
public file and appending to it is a publication-visible change that awaits an owner decision.

### G-66 applied on 2026-12-15 (migration 0016; row not rewritten)

**G-66 moves to `DONE`.** Under the §0 legend `DONE` means 「applied in a dated batch with
validators and tests updated」, and both conditions hold. The table row above keeps its historical
`PROPOSED / NOT APPLIED` text and is not rewritten.

Owner decision on 2026-12-15: close the gap on the **implementation** side. The specification
already declares the constraint in all 28 tracked versions, so there is nothing to narrow and no
specification change is involved.

**Migration.** `apps/api/alembic/versions/0016_points_ledger_delta_check.py`, chained after
`0015_points_ledger_ref_type`, adds `ck_points_ledger_delta CHECK (delta <> 0)` on `points_ledger`
inside a `DO $$ … IF NOT EXISTS (SELECT 1 FROM pg_constraint …) END $$;` guard and drops it with
`DROP CONSTRAINT IF EXISTS` on downgrade. It follows the `0008_item_type_check` pattern exactly:
no column, table, index, trigger or row is touched. The ORM is deliberately **not** given a
`CheckConstraint`, so there is exactly one declaration site — the same choice `0008` made.

**Regression.** New `tests/unit/test_points_ledger_delta_check.py` (9 assertions) reuses
`tests.unit.test_usage_claims_alignment._ddl_body` instead of adding a second specification
parser. It locks the §2.11 predicate, the chain position, the single `ADD CONSTRAINT`, the
idempotency guard, the downgrade, the 「no columns / tables / rows」 scope, the fact that the
baseline still lacks the constraint, that `0016` is the only migration declaring it, and that the
chain has exactly one head.

**Mutation backtest.** Six regressions were applied to the working tree and each turned the new
regression red: the predicate widened to `delta >= 0`; `down_revision` pointed at `0014`; the
`IF NOT EXISTS` guard replaced by `IF TRUE`; `DROP CONSTRAINT IF EXISTS` degraded to
`DROP CONSTRAINT`; an out-of-scope `ADD COLUMN` added to `upgrade()`; and the `CHECK` deleted from
the v6.28 §2.11 line. Both files were restored from byte backups and their sha256 verified before
the suite was re-run green, so no mutated text was left in the tree. One mutation in the first
draft was itself wrong: `str.replace(old, new, 1)` hit the docstring's `Revises:` line instead of
the `down_revision` assignment, so the chain was never actually broken and the suite stayed green.
The mutation was corrected to target the assignment and then turned red. A green result from a
mutation that did not change what it claims to change is not evidence, and is recorded here rather
than quietly dropped.

**Verification.** Gate 29/29. `check_alignment --strict`: **ALL ALIGNED**, PG tables 41 /
migrations 43 — the new migration creates no table, so the schema counts are unchanged.
`tests/unit` 1256 passed / 1 xfailed / 9 subtests; `packages/shared_schemas/tests` 10 passed;
`unittest discover` 393 OK.

**Limits.** The migration was **not executed**: there is no PostgreSQL on this host, so nothing
here proves that the chain upgrades, that `uq_points_dedup` and `ck_points_ledger_delta` coexist,
or that the constraint rejects a zero delta at runtime. The pre-check query for an existing
database (`SELECT count(*) FROM points_ledger WHERE delta = 0;`) is recorded in the migration
docstring and has not been run. `machine/registered-gaps.json` is **not** synchronised. **G-67
stays `PROPOSED / NOT APPLIED`** — this batch did not touch the public wall.

**Correction recorded on 2026-12-15 (later the same day).** The sentence above records the state of
the G-66 batch and is not rewritten. G-67 was decided and applied in its own batch the same day;
the section below supersedes it.

### G-67 applied on 2026-12-15 (eligibility filter pushed into SQL; row not rewritten)

**G-67 moves to `DONE`.** Under the §0 legend `DONE` means 「applied in a dated batch with
validators and tests updated」, and both conditions hold. The table row above keeps its historical
`PROPOSED / NOT APPLIED` text and is not rewritten.

Owner decision on 2026-12-15: of the three options the row listed — push the eligibility filter
into SQL, raise the cap, or declare a cap in the specification — the first is taken. The
specification already forbids silent truncation (§3.0 baseline MUST: 「超限时返回 `2001
VALIDATION_ERROR`，不静默裁剪」) and §28.5 declares the wall paginated with no cap, so nothing in
the specification needs to change.

**Implementation.** `apps/api/app/services/showcase.py` gains `_eligible_claim_where()` (the four
claim conditions, kept in step with `_eligible_claim_ids`) and `_visible_case_where()`, which
pushes the whole visibility test into one predicate: published, not deleted,
`cardinality(claim_ids) > 0`, and 「no element of `claim_ids` lacks an eligible claim」 expressed as
`NOT EXISTS (LATERAL unnest(claim_ids) … WHERE NOT EXISTS (eligible usage_claims row))`. `list_cases`
now takes `total` from a `COUNT` with that same predicate and paginates with `OFFSET` / `LIMIT`;
the `.limit(1000)` cap is gone. The offset and the limit both use one `size = min(per_page, 100)` —
the old code computed the offset from the raw `per_page` and the slice length from the clamped one,
which disagreed whenever `per_page > 100` (unreachable through the route, which validates 1–100, but
the inconsistency is removed). The batch-8 read-time re-check is **kept** as a second fail-closed
net over the returned page.

**A guard that was not relaxed.** The first attempt expressed 「every claim is eligible」 as
`claim_ids <@ (SELECT array_agg(usage_claims.id) …)`. That tripped
`test_usage_claims_alignment.py::test_old_claim_aggregation_wall_is_removed`, which bans the array
aggregate in `showcase.py` as a proxy marker for the deleted second wall (batch 3-P+I). The guard was
**not** weakened and the marker was not evaded by renaming: the predicate was rewritten as a
correlated `unnest` with a double `NOT EXISTS`, which is semantically exact (duplicate ids in
`claim_ids` are not misjudged, unlike a join-and-count formulation) and leaves that guard byte for
byte in place. The function name is also deliberately absent from the new docstring, because theguard matches on a string and a comment would trip it.

**Regression.** New `tests/unit/test_wall_filter_pushdown.py` (11 assertions) **compiles the
predicate to PostgreSQL SQL text** and locks its shape — `LATERAL unnest`, `cardinality`, the four
claim conditions, the double `NOT EXISTS`, `LIMIT` / `OFFSET` with the three-key ordering — plus the
absence of any row cap, that `total` comes from a `COUNT` over the **same** predicate as the page,
and that the batch-8 second net still runs. `tests/unit/test_case_items_batch8.py::TestListCases`
follows the new query order and gains a case proving the second net still drops a row SQL let
through.

**Mutation backtest.** Eight regressions were applied and each turned the suite red: the 1000-row
cap restored; `COUNT` moved to a different predicate; offset and limit given different page sizes;
the inner negation dropped (a case with one eligible and one ineligible claim would become public —
the red line); the outer negation dropped; the `cardinality` empty-array guard deleted; the
read-time second net replaced by a no-op; and the author opt-in removed from the SQL predicate. The
file was restored from a byte backup and its sha256 verified before the suite was re-run green.
Two mutations of mine were wrong and are recorded rather than dropped: in the first round the
`COUNT`-with-a-different-predicate mutation stayed **green**, which exposed a real gap — the test
locked 「uses `COUNT`」 but not 「uses the same predicate」 — and a new assertion closed it; and the
inner-negation mutation first produced a **syntax error** rather than an assertion failure, because
dropping `not_(` unbalances the parentheses, so it was rewritten as a parenthesis-balanced semantic
mutation before it counted as evidence.

**Verification.** Gate 29/29. `check_alignment --strict`: **ALL ALIGNED**. `tests/unit` 1269 passed
/ 1 xfailed / 9 subtests; `packages/shared_schemas/tests` 10 passed; `unittest discover` 406 OK.

**Limits.** No SQL was executed: there is no PostgreSQL on this host, so the correlated `LATERAL
unnest` with a double `NOT EXISTS` is verified by **compiling it to SQL text only** — nothing here
proves PostgreSQL accepts it, that it plans well, or that it agrees with the Python re-check on real
rows. No index was added for the new predicate. If the second net ever drops a row, `total` stays at
the SQL `COUNT` and is therefore larger than the number of rows returned; that is deliberate —
hiding a case outranks an exact count — and it is asserted in the regression. The public catalogue
size is still 4 and no case has been curated, so the corrected path is currently exercised by no
real data. `machine/registered-gaps.json` is **not** synchronised.

---

## 4.13 P2 manifest-parser gaps registered on 2026-12-16 (not applied)

Both rows were found while scoping the P2 「清单文件反查」 parser. Neither is resolved here, and no
endpoint, table, column or enum was changed by this registration.

| ID | Status | Gap | Evidence | What this registration is not |
|---|---|---|---|---|
| G-68 | `PROPOSED / NOT APPLIED` | §28.1 and §28.3 fix P2's parsing rules and its `pending_author` side effect, but no entry point exists anywhere | §28.1's MUST fixes the rules — parse only the agreed file names of the other party's **public** repository, `GET` only, honour `rate_limit`, abandon on `5030`. §28.3's transition table carries the row 「— → `pending_author` \| 系统（P1/P2 入口）」. §3.2's endpoint overview and §28.5's API contract table list **no** P2 endpoint: `spec_endpoints()` returns 67 and none of them is a P2 entry. The implementation has no parser either — `ClaimOrigin.MANIFEST` and the `manifest` value of the `claim_origin` PG enum exist, and `ogbctl manifest init` writes the §28.8 v1 template, but nothing reads it; `app/services/intake.py::validate_manifest` validates a different, authorised-intake manifest | Not a decision to add an endpoint — that would be a contract change (67 → 68) needing a dated specification erratum first; not a decision that P2 should be a background job, an admin action or a CLI verb; not a claim that any P2 claim has ever been created |
| G-69 | `PROPOSED / NOT APPLIED` | §28.1's 「默认状态」 column names three values that are not in the `claim_state` enum | The column reads `claimed` (P1), `detected` (P2) and `hint` (P3). §2.1's `claim_state` is `('pending_author','confirmed','rejected','withdrawn','disputed')` — none of the three appear. §28.3's state machine and RV-28.10 both put a P2 claim in `pending_author`, and the implementation creates claims in `pending_author` | Not a change to §28.1 or to the enum; not a decision that the three labels are wrong rather than conceptual; not a new state |

### Evidence boundary for this registration

Both rows were read on 2026-12-16 from the tracked v6.28 body, `apps/api/app/db/enums.py`,
`apps/api/app/services/`, `apps/cli/ogbctl.py` and `tools/check_alignment.py`'s endpoint list. No
network request was made and no file outside this register was written.
`machine/registered-gaps.json` is **not** synchronised: it is a Tier A public file and appending to
it is a publication-visible change that awaits an owner decision.

### P2 parser landed on 2026-12-16 (parser only; rows not rewritten)

The owner chose the **parser-only** scope: no network fetch, no endpoint. Both rows above keep
their `PROPOSED / NOT APPLIED` text and are not rewritten — **G-68 is exactly why this batch stops
at the parser**, and G-69 is untouched.

**Implementation.** New `apps/api/app/services/ogb_manifest.py` — a pure function with no
database, no network and no file I/O. `parse_manifest(text)` returns `ParsedManifest(project_name,
project_url, uses)` or raises `AppException`; it never returns a partial result, so RV-28.11's
「`itemId` 非法 UUID → `2003` 且不建 claim」 holds by construction. Unknown **fields** are ignored
(§28.8 MUST, forward compatibility); unknown **values** are not — a missing required field is
`2002`, an unknown `itemType` is `2004`, a structural type error is `2003`, all per the reading
note 4 fail-closed rule. `project.url` admission (https / host allowlist / mirror-blocklist) is
deliberately **not** done here; that belongs to the entry point and reuses `showcase.validate_repo`.

**Regression.** New `tests/unit/test_ogb_manifest_parser.py` (23 assertions), including one that
runs `ogbctl.cmd_manifest_init` into a temporary directory and feeds the file it writes to the
parser, so the batch-6 template generator and the parser cannot drift apart. The purity check reads
the module's imports with `ast` rather than scanning the source for substrings, so a comment cannot
trip it.

**Mutation backtest.** Six regressions were applied to the module and each turned the suite red:
an invalid UUID skipped instead of raised; the `itemId`-must-be-a-string check disabled; `itemType`
no longer validated; `uses` no longer required to be a list; a missing `project` no longer refused;
and a network import added. The module was restored from a byte backup and its sha256 verified
before the suite was re-run green. One test was **strengthened because of this backtest**: the
original `uses`-must-be-a-list case only asserted `2003`, which the per-entry check would also
produce, so removing the list guard left it green; it now asserts the error's `field` is `uses`.

**Verification.** Gate 29/29; `tests/unit` 1292 passed / 1 xfailed / 9 subtests;
`packages/shared_schemas/tests` 10 passed; `unittest discover` OK.

**Limits.** No network request was made and no claim was created — there is no entry point to
create one. RV-28.10 (429 / timeout → abandon the repository, no retry) is **not** covered: it needs
the fetch layer, which this batch deliberately excludes. No endpoint, table, column, enum or error
code was added, so the contract counts are unchanged (41 / 67 / 78 / 26 / 7 / 166).
`machine/registered-gaps.json` is **not** synchronised.

### v6.29 adopted on 2026-12-16: the P2 entry point is defined as 【预留】 (rows not rewritten)

Owner decision on 2026-12-16: define the entry point **without** a contract change — a 【预留】 row in
§28.5 that writes the shape down, rather than a real endpoint (which would move the count 67 → 68).
`OpenGameBase技术规格书_v6.29_公开版.md` and `docs/SPEC_ERRATUM_2026-12-16.md` are new; **no pointer
was moved**, so every validator still reads v6.28.

**What v6.29 fixes.** §28.5 gains one 【预留】 row — `POST /api/v1/admin/usage-scan`, admin
(`showcase:curate`), body `{projectUrl}` — writing down the whole shape: `validate_repo` first, `GET`
only, agreed file names only (`ogb-manifest.json` / `THIRD_PARTY.md`), `origin='manifest'` and
`state='pending_author'`, no retry on 429 / timeout / `5030`, one repository per request, no batching,
no site-wide scan. Two MUSTs are added (the 【预留】 non-claim, worded like the anonymous-registration
one; and the fetch boundary, including that no display switch may be opened as a side effect). §28.1
gains a dated pointer that says 【预留】 is not a promise. RV-28.10 is marked 【预留】; RV-28.11 gains a
dated note recording that its parsing half is implemented and regression-covered.

**Why this is not a contract change.** `tools/check_alignment.py::spec_endpoints()` reads only
`### 3.2 端点总览` (`check_alignment.py:176-182`), which this erratum does not touch. The §3.2 section
was compared line by line against v6.28 and is **identical**, 88 lines and 67 endpoint rows in both.
Contract counts are unchanged: 41 / 67 / 78 / 26 / 7 / 166.

**Verification.** `tools/verify_spec.py` on v6.29: P0 0 / P1 0, 29 chapters, 13 appendix identifiers,
`rv_defs = rv_unique = 166`. Gate 29/29 (still reading v6.28); `tests/unit` 1292 passed / 1 xfailed /
9 subtests.

**G-68 stays open.** The row keeps its `PROPOSED / NOT APPLIED` text and is not rewritten: the entry is
now *specified* but still not implemented, so nothing creates an `origin='manifest'` claim. **G-69 is
untouched.** Limits: no network request was made, no endpoint or code was added, and the version
pointers were deliberately not moved — that is the next batch.
`machine/registered-gaps.json` is **not** synchronised.

### v6.29 pointers moved on 2026-12-16 (rows not rewritten)

The pointer batch that the note above announced has landed. **No contract change**: the endpoint
count is still 67 and `check_alignment --strict` is still `ALL ALIGNED`.

**Pointers.** `tools/verify_spec.py`, `tools/check_alignment.py`, `scripts/check_enums.py`,
`scripts/check_error_codes.py`, `scripts/check_docs_i18n.py`, `scripts/check_brand_guard.py`,
`scripts/check_legal_guard.py` and `scripts/render_spec_html.py` now read v6.29. The renderer's
integrity landmark moved with them (`文档结束（v6.29 公开版）。`) — otherwise it would have gone red.
Six unit tests moved their `SPEC` path, and `test_v62_review_isolation.py`'s assertion on
`verify_spec.DEFAULT_DOC` follows. `AGENTS.md`, `CONTRIBUTING.md`, `GOVERNANCE.md`, both READMEs and
`docs/SPECIFICATION-en.md` carry v6.29; the three **historical** dated notes that mention v6.28
(`AGENTS.md`, `README.md`, `README.zh-CN.md`) are **not rewritten**, and a new dated note is appended
in each.

**Contract layer.** `scripts/build_agent_layer.py`'s `specVersion` is `6.29`, its three version
strings follow, and `GENERATED_ON` is `2026-12-16` because the exports were rebuilt. The six machine
exports were regenerated and `--check` reports 9 manifest resources verified.

**Tier A.** `machine/public-manifest.json` gains `OpenGameBase技术规格书_v6.29_公开版.md` and
`docs/SPEC_ERRATUM_2026-12-16.md`, with a dated note. This is a publication-visible change to a Tier A
file, made because every prior specification batch did the same and because `docs/README.md` links the
new erratum — leaving it out would publish a dangling link. `check_agent_layer.py` reports
`include=116 exclude=38 files=188 zero=[]`.

**Verification.** `verify_spec` on v6.29: P0 0 / P1 0, 166 RV. `check_alignment --strict`: **ALL
ALIGNED**, endpoints 67 / 67, PG tables 41 / migrations 43. Gate 29/29; `tests/unit` 1292 passed /
1 xfailed / 9 subtests; `packages/shared_schemas/tests` 10 passed; `unittest discover` OK; the
renderer exits 0.

**Limits.** Nothing was implemented: the P2 entry stays 【预留】 and **G-68 stays open**. The internal
prototype (`internal/web/assets/app.js`) and the X kit (`brand/tools/render-x-kit.mjs`) still say
v6.28 — they are content surfaces, not spec pointers, and were left alone.
`machine/registered-gaps.json` is **not** synchronised.

### G-70 registered on 2026-12-16: P2 raw-URL derivation is undefined (not applied)

| ID | Status | Gap | Evidence | What this registration is not |
|---|---|---|---|---|
| G-70 | `PROPOSED / NOT APPLIED` | §28.1 requires P2 to read the agreed file names from the other party's public repository, but the specification never defines how to derive the raw file URL from `project_url`, and §28.2.1's MUST forbids following redirects — which rules out the `HEAD` form | §28.1's MUST: 「P2 只解析**对方公开仓库**的**约定文件名**，且只发 `GET` 请求」. §28.2.1's MUST (v6.29 line 7056): 「`project_url` 只接受 `https://` 且域名不在 11.1 `mirror-blocklist.md` 的恶意名单；**不做 DNS 预取、不跟随重定向抓取**」. `validate_repo` admits `github.com` / `gitlab.com` / `codeberg.org`, whose raw-URL forms differ, and the branch-independent forms resolve through a redirect. Appendix M.4 additionally requires 「遵守对方 `robots.txt` 再抓 manifest」, which needs the same host mapping. The specification defines no per-host form and no robots.txt procedure | Not a decision on any host's raw-URL form; not a decision on how `robots.txt` should be honoured; not an endpoint; not a claim that any of the three hosts' forms was verified — none was, and no network request was made |

### P2 fetch layer landed on 2026-12-16 (rows not rewritten)

**Implementation.** New `apps/api/app/services/manifest_fetch.py` implements **only** what the
specification already defines: `showcase.validate_repo` runs **before** any request; `GET` only; only
the agreed file names (`ogb-manifest.json` / `THIRD_PARTY.md`); 401 / 403 / 429 / timeout / transport
error / any other non-200 abandons the repository immediately with **no retry**, no UA swap and no
rate-limit bypass (Appendix M.4); an abandoned run returns **no files at all** (fail closed); no
clone and no repository API (RV-28.14). The body is streamed with a byte cap so a third-party
repository cannot pull an unbounded file into memory.

**G-70 is why `resolve_raw_url` is injected.** The module does not guess a per-host form: the caller
must supply `resolve_raw_url(project_url, file_name)`, and returning `None` abandons the run before any
request. No host URL is hardcoded, which also keeps the module clear of
`scripts/check_upstream_repos.py`.

**Regression.** New `tests/unit/test_manifest_fetch.py` (16 assertions) drives everything through
`httpx.MockTransport` — **no network request is made**. It covers the happy path, `GET`-only and
agreed-names-only, 404 as a normal miss, 429 / 401 / 403 / timeout / transport error / 500 / 302
abandoning with exactly one request, an abandoned run discarding already-fetched files, an
unresolvable URL abandoning before any request, the byte cap, a non-UTF-8 body, `validate_repo`
rejecting before any request, and three red lines (no clone / repo API, no hardcoded upstream URL, and
**no `usage-scan` route exists** — the entry is still 【预留】).

**Verification.** Gate 29/29; `tests/unit` 1308 passed / 1 xfailed / 9 subtests.

**Limits.** The entry point stays 【预留】 and this module has **no caller**, so nothing creates an
`origin='manifest'` claim — **G-68 stays open**. RV-28.10's behaviour is implemented and
regression-covered, but the RV itself stays 【预留】 in §28.5's sense: there is no endpoint to exercise
it against. `robots.txt` compliance (Appendix M.4) is **not** implemented — it needs the same
undefined host mapping (G-70). The byte cap is an implementation default the specification does not
fix. `machine/registered-gaps.json` is **not** synchronised.

---

### G-70 defined by v6.30 on 2026-12-16 (rows above not rewritten)

**Status change.** G-70 was registered on 2026-12-16 as `PROPOSED / NOT APPLIED`. As of
`OpenGameBase技术规格书_v6.30_公开版.md` it is **defined in the specification** — §28.1.1 fixes the
raw-URL derivation and §28.1.2 fixes the `robots.txt` procedure — and **not implemented**. The
table row above is a historical row and was **not rewritten**; this note records the transition.
See [`SPEC_ERRATUM_2026-12-16-02.md`](SPEC_ERRATUM_2026-12-16-02.md).

**Correction to the G-70 row.** The row's Evidence cell states 「the branch-independent forms
resolve through a redirect」. That is **falsified by measurement**: on 2026-12-16
`https://raw.githubusercontent.com/opengamebase/public/HEAD/README.md` returned HTTP 200 with the
final URL unchanged, i.e. **no redirect**. `HEAD` is still rejected in §28.1.1, but for
reproducibility — a declaration must not read a different commit at different times — not because
of redirects.

**What was measured on 2026-12-16** (direct requests, no proxy inference):

| Target | Result |
|---|---|
| `raw.githubusercontent.com/.../HEAD/README.md` and `.../main/README.md` | 200, no redirect, 18074 bytes each |
| `raw.githubusercontent.com/robots.txt` | 404 — the raw authority publishes no robots file |
| `gitlab.com/robots.txt` | 200 — `User-Agent: *` includes `Disallow: /*/raw` and `Disallow: /api/v*`; its `Crawl-delay` is commented out and not in effect |
| `codeberg.org/robots.txt` | 200 — `User-agent: *` includes `Disallow: /*/*/raw/`, `Disallow: /api/` and an effective `Crawl-delay: 2`; a second group disallows the whole site for a list of AI-crawler user agents |
| `gitlab.com/gitlab-org/gitlab-foss/-/raw/master/README.md` | 200, no redirect — the form exists, the other party's robots forbids it |
| `codeberg.org/Codeberg/Codeberg/raw/branch/main/README.md` | 404 — **the Codeberg raw form was not verified**, so no Codeberg derivation is registered |

**Consequence.** Under Appendix M.4 only `github.com` is fetchable today. That is the other
parties' `robots.txt`, not a project choice, and §28.1.2 forbids recording "this host is
fetchable" in code or configuration — fetchability is a runtime judgement.

**Limits.** Nothing was implemented: §28.1.1 and §28.1.2 have no code, the P2 entry stays 【预留】,
the fetch layer still has **no caller**, and nothing creates an `origin='manifest'` claim — **G-68
stays open**. No RV was added (166 unchanged); RV-28.10 gained a dated note. **No version pointer
was moved**, so every validator still reads v6.29. `machine/public-manifest.json` and
`machine/registered-gaps.json` are **not** synchronised — both are Tier A, and adding v6.30 plus
`docs/SPEC_ERRATUM_2026-12-16-02.md` to the published whitelist is a publication-scope change
left to the owner.

---

### v6.30 pointers moved on 2026-12-16 (rows not rewritten)

The pointer batch for `OpenGameBase技术规格书_v6.30_公开版.md` has landed. **No contract change**: the
endpoint count is still 67, RV is still 166 and `check_alignment --strict` is still `ALL ALIGNED`.

**Pointers.** `tools/verify_spec.py`, `tools/check_alignment.py`, `scripts/check_enums.py`,
`scripts/check_error_codes.py`, `scripts/check_docs_i18n.py`, `scripts/check_brand_guard.py`,
`scripts/check_legal_guard.py` and `scripts/render_spec_html.py` now read v6.30. The renderer's
integrity landmark moved with them (`文档结束（v6.30 公开版）。`) — otherwise it would have gone red.
Six unit tests moved their `SPEC` path, and `test_v62_review_isolation.py`'s assertion on
`verify_spec.DEFAULT_DOC` follows. `AGENTS.md`, `CONTRIBUTING.md`, `GOVERNANCE.md`, both READMEs and
`docs/SPECIFICATION-en.md` carry v6.30; the three **historical** dated notes that mention v6.29
(`AGENTS.md`, `README.md`, `README.zh-CN.md`) are **not rewritten**, and a new dated note is appended
in each.

**Contract layer.** `scripts/build_agent_layer.py`'s `specVersion` is `6.30`, its three version
strings follow, and `GENERATED_ON` stays `2026-12-16` because the exports were rebuilt on the same
day. The six machine exports were regenerated and `--check` reports 9 manifest resources verified.

**Tier A.** `machine/public-manifest.json` gains `OpenGameBase技术规格书_v6.30_公开版.md` and
`docs/SPEC_ERRATUM_2026-12-16-02.md`, with a dated note. This is a publication-visible change to a
Tier A file, made on the owner's explicit instruction for this batch, and because `docs/README.md`
links the new erratum while the v6.29 historical note references both files — leaving them out would
publish dangling links. `check_agent_layer.py` reports `include=118 exclude=38 files=190 zero=[]`.

**Beyond the pointer scope (flagged, not silent).** `apps/api/app/services/manifest_fetch.py`'s module
docstring said 「规格没有定义各主机的 raw URL 形式」 and 「`HEAD` 形式的 raw URL 会重定向」. Both are
now false: §28.1.1 defines the derivation, and the 2026-12-16 measurement showed `HEAD` does **not**
redirect. The docstring was corrected to state that the specification defines both steps and that
this module still does not implement them. **No behaviour changed** and no host name was introduced —
`test_module_hardcodes_no_upstream_url` still forbids `github.com/` and friends in that file. Two
test docstrings that named v6.29 were moved to v6.30.

**Verification.** `verify_spec` on v6.30: P0 0 / P1 0, 166 RV. `check_alignment --strict`: **ALL
ALIGNED**, endpoints 67 / 67, PG tables 41 / migrations 43. Gate 29/29; `tests/unit` 1308 passed /
1 xfailed / 9 subtests; `packages/shared_schemas/tests` 10 passed; `unittest discover` OK; the
renderer exits 0. One honest note: the **first** full `tests/unit` run of this batch reported a
failure in `test_usage_audit.py::test_concurrent_writers_preserve_one_valid_chain` — a
`PermissionError` at `usage_audit.py:299`, inside the Windows file-lock helper of a *concurrent
writers* test. It passes on two isolated re-runs and the full-suite re-run is 1308 passed, so it is
a concurrency flake in a file this batch does not touch.

**Limits.** Nothing was implemented: the P2 entry stays 【预留】, §28.1.1 and §28.1.2 have no code,
the fetch layer still has **no caller**, and nothing creates an `origin='manifest'` claim — **G-68
stays open**. `machine/registered-gaps.json` is **not** synchronised. The repository-root `llms.txt`
still names **v6.4** as the authoritative specification and still carries stale counts (59 endpoints,
158 RV, 25 enums); it was **not** touched in this batch, because correcting it means correcting its
numbers too, which is a separate change. `internal/web/assets/app.js` and
`brand/tools/render-x-kit.mjs` still say v6.28 — content surfaces, not spec pointers.

---

### G-69 defined by v6.31 on 2026-12-16 (rows not rewritten)

**Status change.** G-69 was registered on 2026-12-16 as `PROPOSED / NOT APPLIED`. As of
`OpenGameBase技术规格书_v6.31_公开版.md` it is **defined in the specification**: §28.1's fourth column is
rewritten from 「默认状态」 to 「默认 `origin` / `state`」 and the three cells now carry the values that
actually exist. The table row above is a historical row and was **not rewritten**; this note records the
transition. See [`SPEC_ERRATUM_2026-12-16-03.md`](SPEC_ERRATUM_2026-12-16-03.md).

**The row's own reservation is now decided.** The row said this registration was 「not a decision that the
three labels are wrong rather than conceptual」. The owner decided on 2026-12-16: they are **conceptual
descriptions, not state values**. The wording was corrected; **no enum value was added, removed or
renamed**, so this is not a contract change.

**What the column now says.** P1 → `origin='self_declared'`、`state='pending_author'`; P2 →
`origin='manifest'`、`state='pending_author'`; P3 → `origin='fingerprint'` and **no externally visible
state** — §28.3 annotates fingerprint as 「仅入内部复核队列，不建对外可见状态」 and scopes the
`— → pending_author` transition row to 「系统（P1/P2 入口）」. A new MUST forbids using any word outside
`claim_origin` / `claim_state` as a state value in that table.

**Evidence.** §28.2.1's DDL, §28.3's state machine, §28.5's P2 row and `apps/api/app/db/enums.py` were
read on 2026-12-16; `ClaimOrigin` and `ClaimState` already match the DDL exactly, and a full-text scan of
the v6.30 body found the three words used as claim state values **only** in this one column (other hits are
`review_claimed_by` / `review_claimed_at`, the authorised-intake invitation table's own `state` CHECK, and
§26's lifecycle stage list). No code in `apps/` used them as a `usage_claims` state.

**Limits.** Nothing was implemented and **no pointer was moved**: every validator still reads v6.30, and
`llms.txt`, `docs/SPECIFICATION-en.md`, `AGENTS.md`, `CONTRIBUTING.md`, `GOVERNANCE.md`, both READMEs
and the contract layer still name v6.30 — moving them is the next batch.
`machine/public-manifest.json` is **not** synchronised, and `machine/registered-gaps.json` is **not**
synchronised either: the owner reserved that decision. **G-68 stays open.**

---

### v6.31 pointers moved on 2026-12-16 (rows not rewritten)

The pointer batch for `OpenGameBase技术规格书_v6.31_公开版.md` has landed. **No contract change**: the
endpoint count is still 67, RV is still 166, the enum-type count is still 26 and
`check_alignment --strict` is still `ALL ALIGNED`.

**Pointers.** `tools/verify_spec.py`, `tools/check_alignment.py`, `scripts/check_enums.py`,
`scripts/check_error_codes.py`, `scripts/check_docs_i18n.py`, `scripts/check_brand_guard.py`,
`scripts/check_legal_guard.py` and `scripts/render_spec_html.py` now read v6.31. The renderer's
integrity landmark moved with them (`文档结束（v6.31 公开版）。`) — otherwise it would have gone red.
Six unit tests moved their `SPEC` path and `test_v62_review_isolation.py`'s assertion on
`verify_spec.DEFAULT_DOC` follows. `AGENTS.md`, `CONTRIBUTING.md`, `GOVERNANCE.md`, both READMEs,
`docs/SPECIFICATION-en.md` **and `llms.txt`** carry v6.31; the three **historical** dated notes that
mention v6.30 (`AGENTS.md`, `README.md`, `README.zh-CN.md`) are **not rewritten**, and a new dated note
is appended in each. `llms.txt` is in the pointer set for the first time since the first-tier correction
batch; its counts (67 endpoints / 166 RV / 26 enums) were already right and were **not** touched.

**Contract layer.** `scripts/build_agent_layer.py`'s `specVersion` is `6.31`, its three version strings
follow, and `GENERATED_ON` stays `2026-12-16` because the exports were rebuilt on the same day. The six
machine exports were regenerated and `--check` reports 9 manifest resources verified.

**Tier A.** `machine/public-manifest.json` gains `OpenGameBase技术规格书_v6.31_公开版.md` and
`docs/SPEC_ERRATUM_2026-12-16-03.md`, with a dated note. This is a publication-visible change to a Tier A
file, made on the owner's explicit instruction for this batch, and because `docs/README.md` links the new
erratum while the v6.30 historical note references both files — leaving them out would publish dangling
links. `check_agent_layer.py` reports `include=120 exclude=38 files=192 zero=[]`.

**Stale version references corrected (flagged, not silent).** Three docstrings that named v6.30 were moved
to v6.31: `apps/api/app/services/manifest_fetch.py` (two lines), `tests/unit/test_manifest_fetch.py` and
`tests/unit/test_cases_batch3.py`. **No behaviour changed** and no host name was introduced —
`test_module_hardcodes_no_upstream_url` still forbids `github.com/` and friends in that module.

**Verification.** `verify_spec` on v6.31: P0 0 / P1 0, 166 RV, P2 37 — the same P2 count as v6.30, so the
batch added no new finding. `check_alignment --strict`: **ALL ALIGNED**, endpoints 67 / 67, PG tables
41 / migrations 43. Gate 29/29; `tests/unit` 1308 passed / 1 xfailed / 9 subtests;
`packages/shared_schemas/tests` 10 passed; the renderer exits 0. `llms.txt` links resolve
(`links=23 broken=[]`).

**Limits.** Nothing was implemented: §28.1.1, §28.1.2 and the corrected §28.1 column have no code, the P2
entry stays 【预留】, the fetch layer still has **no caller**, and nothing creates an
`origin='manifest'` claim — **G-68 stays open**. `machine/registered-gaps.json` is **not**
synchronised; the owner reserved that decision, and it carries no G-68 / G-69 / G-70 entry at all.
`internal/web/assets/app.js` and `brand/tools/render-x-kit.mjs` still carry older versions — content
surfaces, not spec pointers.

---

### G-70 implemented on 2026-12-16: §28.1.1 derivation and §28.1.2 robots gate (rows not rewritten)

**Status change.** G-70 was registered on 2026-12-16 as `PROPOSED / NOT APPLIED`, defined by
`OpenGameBase技术规格书_v6.30_公开版.md` (§28.1.1 / §28.1.2) and **implemented** by this batch. The
table row above is a historical row and was **not rewritten**; this note records the transition.

**What landed.**

- New `apps/api/app/services/ogb_raw_url.py` — pure §28.1.1 derivation. The host table registers
  **exactly one** row (`github.com` → `https://raw.githubusercontent.com/{owner}/{repo}/{project_ref}/{file}`);
  `gitlab.com` and `codeberg.org` are not derived. `project_ref` must be non-empty and must not be the
  `HEAD` literal; `owner` / `repo` / `project_ref` / `file` each pass the §28.1.1 charset rule
  (`[A-Za-z0-9._-]`, ≤ 100, not `.` / `..`, no `..` substring, no `/`); a trailing `.git` on `repo` is
  stripped and re-validated. Any failure returns `None` = abandon.
- New `apps/api/app/services/ogb_robots.py` — pure §28.1.2 parsing and evaluation: the status-code table
  (`200` evaluate, `404` / `410` allow, everything else abandon), RFC 9309 §2.2.2 matching (prefix from
  the first octet, `*` wildcard, trailing `$` anchor, longest match, `Allow` on a tie), group selection
  (most specific product token, `*` fallback, **any** group disallowing wins), `Crawl-delay` maximum,
  and the comparison normalisation. The parsing limit is 512 KiB (RFC 9309 §2.5 requires ≥ 500 KiB) and
  exceeding it abandons rather than truncating.
- `apps/api/app/services/manifest_fetch.py` — the order is now fixed by construction: `validate_repo` →
  derive **all** agreed file names (no request yet) → robots gate per authority actually requested →
  only then manifest `GET`s. `robots_max_bytes` and an injectable `sleep` (for `Crawl-delay`) were added.

**The two shape problems the batch had to resolve.**

1. `resolve_raw_url` carries no `project_ref`. The signature was **kept** at
   `(project_url, file_name)` because §28.1.1's dated note in v6.31 states that exact signature;
   changing it would have falsified a spec note and required a specification erratum. `project_ref` is
   bound by the caller with a closure over `ogb_raw_url.derive_raw_url`, and the composition
   regressions prove the wiring: an empty ref and the `HEAD` literal both abandon **before any
   request — including the robots request**.
2. `fetch_agreed_files` had no robots step. The gate was added **inside** the module, so the §28.1.2
   order is enforced by construction rather than by caller discipline.

**Regression.** New `tests/unit/test_ogb_raw_url.py` and `tests/unit/test_ogb_robots.py`;
`tests/unit/test_manifest_fetch.py` was extended and now also covers the robots status table,
wildcard / anchor / longest-match / tie-break matching, group selection, fail-closed merging of
repeated `User-agent: *` groups, `Crawl-delay`, and 3xx **with** a `Location` header on both the robots
and the manifest request. The three files run 84 tests, all on `httpx.MockTransport` — **no network
request is made**.

**Mutation back-test.** 18 single-line mutations across the three modules were each applied to **all**
occurrences and the three test files re-run: **18 / 18 turned red**, and all three files were restored
byte-identically (sha256 verified). Two mutations were initially not caught and the **suite was
strengthened rather than the guard loosened**: the `https://` scheme check (now covered by
`git://x/github.com/me/repo`, whose first eight characters slice to a valid host/owner/repo triple) and
the longest-match comparison (now covered with the rule order reversed). One defect the back-test
surfaced in the implementation itself was fixed before this note: `_compile` had percent-encoded the
`*` and `$` **path-pattern syntax characters**, which silently disabled every wildcard and anchor rule.

**Limits.** The P2 entry point stays 【预留】 and the fetch layer still has **no caller**, so nothing
creates an `origin='manifest'` claim — **G-68 stays open**. `resolve_raw_url` stays injected, so a
caller could in principle supply a non-compliant callable; the shipped `derive_raw_url` is the
compliant implementation and the composition regressions exercise it. No host name entered
`manifest_fetch.py` (`test_module_hardcodes_no_upstream_url` still forbids `github.com/` and friends
there) and no full upstream URL entered `apps/` (`scripts/check_upstream_repos.py` still passes).
`machine/registered-gaps.json` is **not** synchronised — the owner reserved that decision.

**Verification.** Gate 29/29; `tests/unit` 1376 passed / 1 xfailed / 9 subtests (previously 1308);
`packages/shared_schemas/tests` 10 passed; `unittest discover` OK.

---

### Content surfaces aligned to v6.31 on 2026-12-16 (rows not rewritten)

The v6.30 pointer-batch note recorded that `internal/web/assets/app.js` and
`brand/tools/render-x-kit.mjs` still carried older versions and were left alone as content surfaces.
Both are now aligned. **No contract change and no pointer move.**

**X kit.** `brand/tools/render-x-kit.mjs` carried **five** v6.28 strings, not two: three uppercase
`V6.28` occurrences (header eyebrow, post eyebrow, band top) that an earlier case-sensitive search
missed, plus the band note and the header alt text. All five now read v6.31. The kit was re-rendered to
`var/x-kit-verify` and the five PNGs plus `copy-paste.txt` were copied over `brand/x/`. The header and
post images were **visually verified**: the version strings read V6.31 / v6.31, the monospace face is
unchanged, nothing is clipped, and the counts (29 / 67 / 78 / 7) are unchanged. `01-avatar` and
`04-link-card` are byte-identical after the re-render — the avatar carries no version text and the link
card is a copy of `site/assets/ogb-social.png`, which did not change.
`brand/preview/05-brand-asset-sheet.png` was **not** re-rendered: `render-export-assets.mjs` composes
from `site/assets`, not from the X kit, and carries no version string.

**Internal prototype.** `internal/web/assets/app.js` was a mixed-version file carrying v6.1 and v6.28
references throughout, including two `《… v6.1（校验修订版）》` titles. All now read v6.31, the two
titles became `《… v6.31（公开版）》`, and the numbers were corrected against the authoritative
reports: `156 个 RV 验证点` → **166** in three places, and `sp.p3`'s
`59 个端点、40 张 PostgreSQL 表、23 个枚举` → **67 / 41 / 26**. `sp.p2`'s chapter map no longer says
「v6.1 范围守卫」.

**Dead links.** Two classes were found and fixed:

- `spec-zh.html` was referenced by the footer of three pages but **did not exist**. It is now generated
  by `scripts/render_spec_html.py` (v6.31, 7847 source lines, 29 chapters, 13 appendices), which is
  what that renderer's `OUT_PATH` has always pointed at.
- Four pages linked the specification and the engineering status to the **private reserve repository**
  `opengamebase/opengamebase` — a 404 for anyone without access, and in the specification's case to a
  **v6.1** file. All seven current pages now use the in-site `spec-zh.html` and `status.html`, matching
  what `console.html` and `login.html` already did.

`internal/web/pr5-unpublished-2026-12-08/` is a dated historical archive and was **not touched**; it
still carries its v6.3 references and its own private-repository links.

**Verification.** Gate 29/29; `tests/unit` 1376 passed / 1 xfailed / 9 subtests. `check_brand_guard`
still passes: it scans `site/` and `docs/` only, so the newly generated `internal/web/spec-zh.html` is
outside its page set, and every brand kit file it requires is present.

**Limits.** `internal/web` is local-only and unpublished, so this batch changes no public surface.
`app.js`'s `sp.*` and `lc.*` strings still name `spec.html`, `legal.html` and `license.html`, which
this prototype does not carry — those strings belong to pages that were never part of it, so they are
unreachable rather than dead, and no page was invented for them. `machine/registered-gaps.json` is
**not** synchronised — the owner reserved that decision.

---

### Published surfaces moved to v6.31 on 2026-12-16 (rows not rewritten)

The previous note recorded that `brand/x/04-link-card` was byte-identical after the X-kit re-render
"because `site/assets/ogb-social.png` did not change". That is no longer true: the OG card carried
`SPECIFICATION v6.28` and has now been re-rendered at v6.31, so `04-link-card` changed with it.
**No contract change and no pointer move.**

**Public site.** `site/` still said **v6.28** everywhere while the authoritative specification was
v6.31 — the same class of drift the first-tier `llms.txt` correction fixed. All 33 occurrences moved
to v6.31 across `site/index.html` (20, EN **and** ZH i18n), `site/legal.html` (2),
`site/license.html` (2), `site/spec.html` (2) and `site/assets/app.js` (5). **The counts were
already correct** (`166 REGRESSION POINTS`, `29 CHAPTERS`, `78 error codes`) and were **not**
touched. `scripts/build_site.py` regenerated the 26 byte-for-byte copies under `docs/`.

**OG card.** `site/assets/ogb-social.svg` moved to v6.31 and `ogb-social.png` was re-rendered with
headless Chrome at 1200×630 into `var/` and **visually compared** against the previous PNG before
overwriting: the only difference is `v6.28` → `v6.31`; fonts, grid, mark and colours are identical.
The X kit was then re-run so `brand/x/04-link-card-1200x630.png` is once again a byte-identical copy
of `ogb-social.png` (sha256 verified). `01-avatar`, `02-header`, `03-post`,
`05-profile-preview` and `copy-paste.txt` were byte-identical after the re-render.

**Two published Tier A documents.**

- `docs/ECOSYSTEM_TAXONOMY.md` linked `../OpenGameBase技术规格书_v6.4_公开版.md` — 27 versions
  stale. The link now points at v6.31. Its other `v6.1` / `v6.2` references are historical
  statements about the taxonomy's own origin and were **not** rewritten.
- `docs/ENGINEERING_STATUS.md` still named **v6.4** as 「当前基线」 and 「唯一事实来源」. Both live
  pointers now read v6.31. The `59 端点 / 25 枚举 / 158 RV` figures the owner flagged sit in the
  **v6.4 history row** (line 94) and in the paragraph explicitly scoped to 「批次 3-B → 5 后」 — both
  are dated historical records, so per the project's own rule they were **not rewritten**. A dated
  note was **appended** instead, stating the current counts (41 PG tables / 67 endpoints / 78 error
  codes / 26 enum types / 7 MCP tools / 166 RV) and `ALL ALIGNED`.

**Verification.** Gate 29/29; `tests/unit` 1376 passed / 1 xfailed / 9 subtests;
`scripts/build_site.py --check` and `scripts/check_brand_guard.py` both pass.

**Limits.** Nothing was published: the live VPS still serves whatever was last deployed, and
`scripts/build_site.py` states that publishing is a manual step. `machine/registered-gaps.json` is
**not** synchronised — the owner reserved that decision.

---

### Published-number guard added on 2026-12-16 (rows not rewritten)

The previous note recorded the v6.28 → v6.31 alignment of the published surfaces. A follow-up scan
found **two published errors that batch had missed**, and the root cause was that nothing checked
published numbers at all.

**Two published errors fixed.**

- `site/index.html`'s stat ribbon said **`59 endpoints`** while the authoritative count is **67** —
  and the same card claims 「statically aligned with **zero diff**」, so the page contradicted itself.
  The other three cards (29 chapters / 7 tools / 78 error codes) were verified correct and left alone.
  `scripts/build_site.py` regenerated the `docs/` copies.
- `docs/README.md` — the published English document index — still named
  `../OpenGameBase技术规格书_v6.4_公开版.md` as 「the **single source of truth**」, 27 versions stale.
  The link now points at v6.31.

**The guard (a tightening, not a loosening).** `scripts/check_docs_i18n.py` previously asserted only
that the guide's numbers *appear somewhere in the document*. That is how the enum row drifted from
v6.13 to v6.29 unnoticed. Two checks were added:

- **2c** asserts the guide's verified-number table **row by row** against
  `tools/alignment_report.json`, `tools/verify_report.json` and `machine/contracts/enums.json`:
  chapters / appendices / RV, error codes, endpoints, `StrEnum` ↔ PG enum names with the mapped-column
  count, MCP tools, and the third-party P0 regression items.
- **2d** asserts the public site's four stat cards and its EN **and** ZH summary lines against the
  same reports.

**One deliberate non-assertion.** The migration side of the guide's PostgreSQL row is **not** asserted:
its 口径 (41 vs 43 with two registered L2 extensions) is pending an owner ruling, and locking it would
freeze a possibly-wrong reading. Only the specification side (`spec_pg_count`) is checked.

**Mutation back-test.** 10 single-line mutations were applied to `docs/SPECIFICATION-en.md` and
`site/index.html` and the guard re-run each time: **10 / 10 turned red**, including the exact
historical enum-row drift (`26 / 26 (42 mapped columns)` → `25 / 25 (36 mapped columns)`) and the
`59 endpoints` card this batch fixed. A **negative control** — changing the PostgreSQL row's
migration side from `41` to `43` — stayed **green**, confirming the deliberate non-assertion. Both
files were restored byte-identically (sha256 verified).

**Verification.** Gate 29/29; `tests/unit` 1376 passed / 1 xfailed / 9 subtests;
`scripts/check_docs_i18n.py` now runs 18 checks, 0 failures.

**Limits.** Nothing was published: the live VPS still serves the last approved deploy.
`machine/registered-gaps.json` is **not** synchronised and the `41 / 41` 口径 is still pending — both
reserved by the owner. **The guard covers numbers, not version strings**: the v6.28 → v6.31 drift
would still not have been caught by it, and a version-string assertion is a separate decision.

---

### Version-string guard added on 2026-12-16 (rows not rewritten)

The previous note recorded the published-number guard and said plainly that it does **not** cover
version strings. A full Tier A sweep then found published documents that still named an older
specification, so this batch closes that gap.

**Two published files corrected, one deliberately left.**

- `NOTICE` (Tier A) still read 「the Chinese **v6.4** body is the single source of truth for the
  contract」. Per the owner's ruling the original sentence is **not rewritten**; a dated status note
  was **appended** stating that it records the 2026-12-13 state and that the current single source of
  truth is `OpenGameBase技术规格书_v6.31_公开版.md`.
- `docs/LEGAL.md` (Tier A) said 「the *scope of specification **v6.1***」 in a live legal-baseline
  bullet. Changed to v6.31.
- `docs/TRADEMARK.md` (Tier A) mentions 「specification v6.1」 inside a **quoted example** of
  permissible third-party nominative use, under 「Nominative / factual use — allowed without asking」
  and qualified by 「provided the statement is true」. The owner ruled that usage examples are not
  rewritten, so it was **left unchanged**.

**The guard (a tightening).** `scripts/check_docs_i18n.py` gained check **2e**: every document in an
explicit `TIER_A_LIVE` list that names any `v6.NN` must also name the current version. The current
version is **derived from `tools/verify_report.json`'s `doc` field**, not hardcoded, so the guard
follows the pointer batch instead of drifting with it. Dated records are excluded on purpose — the
decision records, every erratum, the gap register, the historical Chinese reports and the
specification bodies themselves are not rewritten, so they legitimately name only older versions.
The list is explicit rather than a glob so a newly added file cannot slip in unchecked, and a missing
file is a failure rather than a silent skip.

**One documented exclusion and its residual hole.** `docs/TRADEMARK.md` is deliberately **not** in
`TIER_A_LIVE`, with the reason written into the code: its only version mention is a third-party usage
example, not an authority claim. The hole is real and is recorded here rather than hidden — a genuine
stale authority claim added to that file later would **not** be caught by this guard.

**Mutation back-test.** 11 single-line mutations (each replacing **all** occurrences of `v6.31` with
an older version) were applied across `NOTICE`, `docs/LEGAL.md`, `site/index.html`,
`site/assets/app.js`, `docs/README.md`, `docs/SPECIFICATION-en.md`, `docs/ECOSYSTEM_TAXONOMY.md`,
`docs/ENGINEERING_STATUS.md`, `llms.txt`, `AGENTS.md` and `README.md`: **11 / 11 turned red**. A
**negative control** on the excluded `docs/TRADEMARK.md` stayed **green**, confirming the exclusion
behaves as documented. All twelve files were restored byte-identically (sha256 verified).

**Verification.** Gate 29/29; `tests/unit` 1376 passed / 1 xfailed / 9 subtests;
`scripts/check_docs_i18n.py` now runs 19 checks, 0 failures.

**Limits.** Nothing was published. `machine/registered-gaps.json` and the `41 / 41` 口径 remain
owner-reserved and were not touched. The guard matches `v6.\d+` only, so a future major version
would need the pattern updated.

---

### Historical-version notes completed for v6.23–v6.28 on 2026-12-16 (rows not rewritten)

`machine/public-manifest.json`'s note states 28 times that superseded specification versions are
「retained as historical versions **carrying a dated status note**」. A sweep found that claim was
false for six published files: **v6.23, v6.24, v6.25, v6.26, v6.27 and v6.28 carried no such note**,
while v6.3–v6.22, v6.29 and v6.30 all did. Each of the six now carries one, appended at line 3 with
the body untouched (6 files, 12 insertions, **0 deletions**).

**Wording — deliberately not copied from the older notes.** The v6.3–v6.22 notes read 「现行唯一事实
来源是 vX」 where X is the immediate successor. That clause is **false today** (the current source of
truth is v6.31), and writing a false present-tense statement into six published files would repeat the
drift this batch exists to remove. The six new notes therefore name the successor and the erratum as
the owner specified, and state the current source of truth as **v6.31**. The notes are dated
**2026-12-16**, the day they were written, not backdated to the successor's adoption date.

| File | Successor | Erratum |
|---|---|---|
| v6.23 | v6.24 | `docs/SPEC_ERRATUM_2026-12-15-20.md` |
| v6.24 | v6.25 | `docs/SPEC_ERRATUM_2026-12-15-21.md` |
| v6.25 | v6.26 | `docs/SPEC_ERRATUM_2026-12-15-22.md` |
| v6.26 | v6.27 | `docs/SPEC_ERRATUM_2026-12-15-23.md` |
| v6.27 | v6.28 | `docs/SPEC_ERRATUM_2026-12-15-24.md` |
| v6.28 | v6.29 | `docs/SPEC_ERRATUM_2026-12-16.md` |

**v6.1 deliberately untouched.** `OpenGameBase技术规格书_v6.1_校验修订版.md` also lacks a note, but its
successor v6.2 is **not** in the Tier A include list, so a note pointing at v6.2 would publish a
dangling link in the snapshot. Which published successor it should point at is an open decision.

**A new inconsistency this batch surfaces.** The 21 older notes — v6.3–v6.22 and v6.29 — still say
「现行唯一事实来源是 vX」 with a stale X. They are dated notes, so per the project's rule they were
**not rewritten** here; correcting them means appending a further dated note to each, which is a
separate batch and a separate decision.

**Verification.** Gate 29/29. The version-string guard is unaffected: specification bodies are
excluded from `TIER_A_LIVE` by design, and the six notes only add links to files that are already in
the Tier A include list.

**Limits.** `machine/registered-gaps.json` and the `41 / 41` 口径 remain owner-reserved and were not
touched. Nothing was published.

---

### v6.32 adopted on 2026-12-16: §28.1.1's implementation note is now current (rows not rewritten)

**Why a version bump.** §28.1.1's v6.30 dated note ends with 「实现属后续批次」. That batch has
landed (the G-70 implementation). The clause sits inside a **dated note**, and the project's rule is
that dated notes are appended to, never rewritten — so the correction had to be a new dated note, and
a new dated note in the body is a specification change, which is a versioned erratum. See
[`SPEC_ERRATUM_2026-12-16-04.md`](SPEC_ERRATUM_2026-12-16-04.md).

**What the appended note records.** The derivation is implemented in `app/services/ogb_raw_url.py`
(`derive_raw_url(project_url, project_ref, file_name)`, pure, host table registers only §28.1.1's row);
`resolve_raw_url` stays caller-injected with `project_ref` bound by a closure — the signature was
deliberately **not** changed, because §28.1.1's own dated note states it; §28.1.2's evaluation is in
`app/services/ogb_robots.py` and is wired into `app/services/manifest_fetch.py` as a gate, so the
order is fixed by construction. The §28.5 entry point is still 【预留】 and the fetch layer still has
**no caller**, so nothing creates an `origin='manifest'` claim — **G-68 stays open**.

**Limits.** **No pointer was moved**: every validator, both READMEs, `AGENTS.md`, `CONTRIBUTING.md`,
`GOVERNANCE.md`, `docs/SPECIFICATION-en.md`, `llms.txt` and the contract layer still read v6.31 —
that is the next batch. `machine/public-manifest.json` is **not** synchronised, and
`machine/registered-gaps.json` is **not** synchronised either; the owner reserved the latter.

---

### v6.32 pointers moved on 2026-12-16 (rows not rewritten)

The pointer batch for `OpenGameBase技术规格书_v6.32_公开版.md` has landed. **No contract change**: the
endpoint count is still 67, RV is still 166, the enum-type count is still 26 and
`check_alignment --strict` is still `ALL ALIGNED`.

**Pointers.** `tools/verify_spec.py`, `tools/check_alignment.py`, `scripts/check_enums.py`,
`scripts/check_error_codes.py`, `scripts/check_docs_i18n.py`, `scripts/check_brand_guard.py`,
`scripts/check_legal_guard.py` and `scripts/render_spec_html.py` now read v6.32; the renderer's
integrity landmark moved with them (`文档结束（v6.32 公开版）。`). Six unit tests moved their `SPEC`
path and `test_v62_review_isolation.py`'s assertion follows. `AGENTS.md`, `CONTRIBUTING.md`,
`GOVERNANCE.md`, both READMEs, `docs/SPECIFICATION-en.md`, `docs/README.md`,
`docs/ECOSYSTEM_TAXONOMY.md`, `docs/ENGINEERING_STATUS.md`, `docs/LEGAL.md` and `llms.txt` carry
v6.32; the historical dated notes are **not rewritten**, and a new dated note is appended where the
live claim needed one.

**The version guard made this batch larger than a pointer switch.** Check 2e derives the current
version from `tools/verify_report.json`'s `doc` field, so the moment the pointers moved the guard
required every live Tier A document to name **v6.32**. The published surface therefore moved with the
pointers: `site/index.html` (20), `site/legal.html` (2), `site/license.html` (2),
`site/spec.html` (2), `site/assets/app.js` (5) and `site/assets/ogb-social.svg` (2). The counts on
the site were already correct and were not touched. `NOTICE` gained a second dated note rather than a
rewrite of the first. This is the guard working as designed — and it is also its running cost: **every
future version bump now requires a published-surface sweep**, which is a deliberate trade the owner
accepted when the guard was approved.

**Brand and derived artefacts.** `site/assets/ogb-social.png` was re-rendered from the updated SVG and
**visually compared** against the previous render before overwriting — the only difference is
`v6.31` → `v6.32`; fonts, grid, mark and colours are identical. The X kit was re-run so
`brand/x/04-link-card-1200x630.png` is again a byte-identical copy of `ogb-social.png`.
`scripts/build_site.py` regenerated the 26 `docs/` copies, and `scripts/render_spec_html.py`
regenerated `internal/web/spec-zh.html` (v6.32, 7849 source lines).

**Contract layer.** `specVersion` is `6.32`, the three version strings follow, and `GENERATED_ON`
stays `2026-12-16`. The six machine exports were regenerated and `--check` reports 9 manifest
resources verified.

**Tier A.** `machine/public-manifest.json` gains `OpenGameBase技术规格书_v6.32_公开版.md` and
`docs/SPEC_ERRATUM_2026-12-16-04.md`, with a dated note. `check_agent_layer.py` reports
`include=122 exclude=38 files=194 zero=[]`.

**Verification.** `verify_spec` on v6.32: P0 0 / P1 0, 166 RV, P2 37 — the same P2 count as v6.31.
Gate 29/29; `tests/unit` 1376 passed / 1 xfailed / 9 subtests; `llms.txt` links resolve
(`links=23 broken=[]`); `site/` has no v6.31 left.

**Limits.** Nothing was implemented: the P2 entry stays 【预留】, the fetch layer still has **no
caller**, and nothing creates an `origin='manifest'` claim — **G-68 stays open**.
`machine/registered-gaps.json` is **not** synchronised; the owner reserved that decision. The
`41 / 41` 口径 in `docs/SPECIFICATION-en.md` is still pending and still deliberately unasserted.

---

### Published-number guard widened on 2026-12-16 (rows not rewritten)

The owner approved widening the published-number guard. **No contract change and no pointer move.**

**Why.** Checks 2c and 2d covered only the English guide's verified-number table and the public
site's stat cards / EN+ZH summary lines. Three more Tier A live files carry the same contract
numbers and were unguarded:

- `llms.txt` — the machine-readable entry point: 78 error codes, 26 enums, 7 MCP tools, and the
  `contract-summary` line (67 endpoints, 41 PG tables, 17 protocol checks, 9 boundary checks,
  166 RV, 12/12 regression);
- `README.md` and `README.zh-CN.md` — the whole contract table (lines 57–64 / 58–65);
- `docs/ENGINEERING_STATUS.md` — the current-counts note appended in an earlier batch.

**A published wrong number the widening exposed.** `README.md` line 63 and
`README.zh-CN.md` line 64 both read 「Enum parity | **25** PG enum names | **25** Python
`StrEnum` classes | **25/25** · **36** mapped columns · 10/10 ORM checks」 while the authoritative
values are **26 / 26 / 42**. This is the **same drift** that was corrected in
`docs/SPECIFICATION-en.md` in an earlier batch — the README copy of that row had never been
checked. Both rows are corrected.

**Check 2f** asserts each of those strings against `tools/alignment_report.json`,
`tools/verify_report.json` and `machine/contracts/enums.json`, deriving every number rather than
hardcoding it. A missing file yields an empty read, which fails rather than silently skipping.

**Mutation back-test.** 12 single-line mutations across `llms.txt`, both READMEs and
`docs/ENGINEERING_STATUS.md`: **12 / 12 turned red**, including the exact historical enum drift
(`26/26 · 42` → `25/25 · 36`). A **negative control** on `README.md`'s 「134 in-bounds references」
stayed **green** — that figure has no derivable source in the reports and is deliberately **not**
asserted. All four files were restored byte-identically (sha256 verified).

**One defect introduced and fixed inside this batch.** The first version of check 2f bound a local
named `en`, which shadowed the module-level `en = read("README.md")`; the script crashed with
`TypeError` after 16 passing checks, so the gate was **red** for that state. The variable was renamed
to `enum_n` and the guard re-run: 20 checks, 0 failures.

**Verification.** Gate 29/29; `tests/unit` 1376 passed / 1 xfailed / 9 subtests;
`scripts/check_docs_i18n.py` now runs **20 checks**, 0 failures.

**Limits.** `machine/registered-gaps.json`, the `41 / 41` 口径 in `docs/SPECIFICATION-en.md`,
G-68, P3, the TRADEMARK.md version-guard exclusion and v6.1's missing historical note all remain
owner-reserved and were **not** touched. `README.md`'s 「134 in-bounds references」 and
「1 partition」 are still unguarded because no report field derives them.

---

### v6.33 adopted on 2026-12-16: G-68 refinement batch, endpoint still absent (rows not rewritten)

**What the owner chose.** Option C of the G-68 decision material: write the eight open items into
§28.5's 【预留】 row **without** promoting it. The endpoint stays absent, the count stays **67**,
**no migration** and **no code change**. See
[`SPEC_ERRATUM_2026-12-16-05.md`](SPEC_ERRATUM_2026-12-16-05.md).

**The two hard blockers, and why neither is an endpoint problem.**

- `usage_claims.claimer_id` is `NOT NULL` (migration 0009 records it as a retained
  implementation-side column). P2 has no authenticated declarant — it reads a file from someone
  else's repository — so the column cannot be satisfied without a migration or a sentinel value. The
  row now requires a promotion batch to make it nullable (constraint-only migration, no new table,
  no table-count change) and **forbids** a sentinel value. **This batch makes no migration.**
- §28.3 mandates 「发一次作者通知（`notified_at`）」 as the side effect of `— → pending_author`,
  and the project has **no outbound email** — which is exactly why anonymous registration is
  【预留】. `notified_at` exists in the DDL and the model and is read by `admin_claims`, but
  **nothing in the repository writes it**. The row now states that P2 writes none and that authors
  discover claims through `GET /api/v1/users/me/usage-inbox`; §28.3 gained a dated note, and its
  table and MUST are **not rewritten**.

**The other six.** Abandonment → HTTP 200 + empty result + machine-readable reason, no new error
code (invalid input still `2003`); idempotency → existing active claims counted in `skipped`,
`uq_claim_once` conflicts never 500; response body `{scanned, abandoned, created[], skipped[]}`;
`declarant_subject` NULL (not anonymous registration — the two are distinguished by `origin`);
**no** `submission_events` write (a new `action_type` value would be a contract change);
`project_repo_host` mandatory.

**Two further §28.3 findings recorded, not fixed.** The MUST above the table references
`auto_reason=expired`, but §28.2.1's DDL has **no `auto_reason` column** (it has
`author_decided_at` / `author_decision_reason` / `notified_at`). The same MUST makes the 30-day
auto-`rejected` a **MUST**, while this register records it as 「已裁决不排」. Both are pre-existing
and were **not** changed in this batch; they need their own decision.

**Limits.** **G-68 stays open**: the entry point is still 【预留】 and nothing creates an
`origin='manifest'` claim. **No pointer was moved** — every validator, both READMEs, `AGENTS.md`,
`CONTRIBUTING.md`, `GOVERNANCE.md`, `docs/SPECIFICATION-en.md`, `llms.txt` and the contract
layer still read v6.32. `machine/public-manifest.json` is **not** synchronised, and
`machine/registered-gaps.json` is **not** synchronised either; the owner reserved the latter.

---

### v6.33 pointers moved on 2026-12-16 (rows not rewritten)

The pointer batch for `OpenGameBase技术规格书_v6.33_公开版.md` has landed. **No contract change**:
41 tables / 67 endpoints / 78 error codes / 26 enum types / 7 MCP tools / 166 RV.

**Validators and tests.** `tools/verify_spec.py`, `tools/check_alignment.py`,
`scripts/check_enums.py`, `scripts/check_error_codes.py`, `scripts/check_docs_i18n.py`,
`scripts/check_legal_guard.py` and `scripts/check_brand_guard.py` now read v6.33;
`scripts/render_spec_html.py` moved with them (13 occurrences), so its integrity landmark is
`文档结束（v6.33 公开版）。`. Five unit tests moved their `SPEC` path and
`tests/unit/test_v62_review_isolation.py` moved its five references.
`scripts/build_agent_layer.py` now names v6.33 as source, authority and `specVersion`.

**Documents.** `AGENTS.md` (7 live pointers, plus an appended v6.33 adoption note),
`CONTRIBUTING.md`, `GOVERNANCE.md`, `docs/SPECIFICATION-en.md`, `docs/README.md`,
`docs/ECOSYSTEM_TAXONOMY.md`, `docs/ENGINEERING_STATUS.md`, `docs/LEGAL.md` and `llms.txt` carry
v6.33. The **historical** dated notes are **not rewritten**; `NOTICE` gained a **third** dated
note and both READMEs a new dated note.

**Published surface.** `site/index.html` (20, EN **and** ZH i18n), `site/legal.html` (2),
`site/license.html` (2), `site/spec.html` (2), `site/assets/app.js` (5) and
`site/assets/ogb-social.svg` (2) moved to v6.33, and `scripts/build_site.py` regenerated the 26
built copies in `docs/`.

**OG card.** `site/assets/ogb-social.png` was re-rendered from the v6.33 SVG and **visually
compared** before overwriting: the only difference is `v6.32` → `v6.33`; fonts, grid, mark and
colours are identical. `docs/assets/ogb-social.png` and `brand/x/04-link-card-1200x630.png` carry
the same SHA-256.

**Internal prototype.** `internal/web/assets/app.js` (22 occurrences) and the seven page footers
moved to v6.33; `internal/web/spec-zh.html` was regenerated by the renderer (v6.33, 7851 source
lines, 29 chapters, 13 appendices).

**Brand.** `brand/tools/render-x-kit.mjs` moved (`V6.32` × 3, `v6.32` × 2) and the kit was
re-run: all 15 copy fields are within X limits and the three version-bearing images were
**visually verified** (`V6.33` / `v6.33`, monospace face intact, no overflow). `brand/x/`'s five
PNGs and `copy-paste.txt` were overwritten.

**Stale version references corrected (flagged, not silent).**
`apps/api/app/services/manifest_fetch.py` (two lines), `tests/unit/test_manifest_fetch.py` and
`tests/unit/test_cases_batch3.py` named v6.32 and were moved to v6.33.

**Tier A.** `machine/public-manifest.json` include grows 122 → **124**:
`OpenGameBase技术规格书_v6.33_公开版.md` and `docs/SPEC_ERRATUM_2026-12-16-05.md`, with a dated
note. Every include entry resolves. `machine/registered-gaps.json` is **still not** synchronised —
the owner reserved it.

**Verification.** `check_alignment --strict`: **ALL ALIGNED** (endpoints 67/67, errors 78/78, MCP
7/7, schema 41/43 with 2 registered L2 extensions, ORM enums 26, regression 12/12). `verify_spec`
on v6.33: P0 0 / P1 0, P2 37, INFO 3, 166 RV, 7851 lines. `build_agent_layer --check`: 6 files
current, 9 manifest resources verified. Full gate: **29/29 exit 0**. `tests/unit`: **1376 passed,
1 xfailed, 9 subtests**. `packages/shared_schemas`: 10 passed.

**Mutation back-test.** Five mutations (published version string reverted in `site/spec.html` and
`site/index.html`, built copy drifted in `docs/index.html`, Tier A include pointed at a missing
specification, contract layer left at v6.32) each turned at least one gate red, and every mutated
file was restored **byte-identically** (SHA-256 verified).

**Residual `v6.32` references are historical, not stale.** Dated notes in `AGENTS.md`, `NOTICE`,
both READMEs and the errata; this register's own rows; the retained v6.32 specification body;
`machine/public-manifest.json`'s accumulated note and its retained v6.32 include entry;
`tools/verify_report.json`'s `first_version` array; and
`tests/unit/test_v62_review_isolation.py`'s 「v6.33 … supersedes v6.32」.

**Limits.** `machine/registered-gaps.json`, the `41 / 41` 口径 in `docs/SPECIFICATION-en.md`,
G-68, P3, the TRADEMARK.md version-guard exclusion, v6.1's missing historical note and
`README.md`'s unguarded 「134 in-bounds references」 / 「1 partition」 all remain owner-reserved
and were **not** touched. Nothing was run against a database: this machine has no PostgreSQL, so
no migration, trigger or transaction was exercised.

---

## 4.14 §1.2 stack-table gaps registered on 2026-12-16 (not applied)

Found by the same read-only measurement that produced v6.43. **Registered only; nothing here is
decided, and no row of §1.2 is changed by this section.**

| ID | Status | Gap | What is in the tree today | What this registration is not |
|---|---|---|---|---|
| G-72 | `PROPOSED / NOT APPLIED` | §1.2 declares no Node.js version while the frontend image pins one | `apps/web/Dockerfile` builds on `node:20-alpine` (three stages: deps / builder / runner); §1.2 has rows for Python, TypeScript, Next.js, containers and CI, but **no Node row** | Not a decision to add a Node row, not a claim that Node 20 is wrong, and not a change to any image |
| G-73 | `PROPOSED / NOT APPLIED` | Service images are not all pinned, and one image is not declared in §1.2 at all | `deploy/docker-compose.yml` pins `postgres:16`, `redis:7-alpine`, `getmeili/meilisearch:v1.12` and `nginx:1.27-alpine`, but uses the **floating tag** `minio/minio:latest`; §1.2 names MinIO only as 「本地开发用 MinIO 替代」 with no version and does not mention nginx | Not a claim that MinIO or nginx is unsafe, not a decision to pin or drop either image, and not a change to §1.2 |
| G-74 | `PROPOSED / NOT APPLIED` | §1.2's 「`uv.lock` 为权威 pin」 does not reach the MCP service | `apps/mcp` has `pyproject.toml` (`mcp>=2.0,<3`) and a Dockerfile, but **no `uv.lock`**; `apps/api` has both. The MCP SDK therefore resolves at build time, so §1.2's MCP row has no authoritative resolved value to assert against | Not a decision to add a lockfile, not a claim that the MCP service is unpinned in practice, and not a change to §1.2's MUST |

### G-21 measured again on 2026-12-16 (row not rewritten)

The row above still carries its historical `PROPOSED / NOT APPLIED` text and is not rewritten. The
2026-12-16 measurement found that the specification side **applied in v6.18 was wrong on one row**:
§1.2 locked `Next.js 15.1.x`, a value v6.18 read from `apps/web/package.json`'s `^15.1.0` range,
while `apps/web/package-lock.json` has resolved **15.5.29** since its only commit `0688afb`
(2026-11-29). This is a **measurement-source error, not a later drift**. v6.43
(`docs/SPEC_ERRATUM_2026-12-16-15.md`) corrects that row to `15.x` with `package-lock.json` as the
authoritative pin, and adds a MUST that each declared pattern must match its authoritative source's
resolved value. **G-21's status is unchanged**: under the §0 legend `DONE` needs validators and
tests, and the validator for the new MUST is a separate later batch.

---

## 4.15 Error-log stack gaps registered on 2026-12-16 (not applied)

Found while measuring G-22's residuals. **Registered only; nothing here is decided, and no RV text
or §1.2 row is changed by this section.**

| ID | Status | Gap | What is in the tree today | What this registration is not |
|---|---|---|---|---|
| G-75 | `PROPOSED / NOT APPLIED` | The error-log stack the specification names is not the one in the tree | RV-6.3 names 「结构化应用日志（structlog 或其继任者）」 and chapter 15's P0-4 row names 「第六章、十二章 + structlog + Sentry」 as the means. `apps/api` contains **neither** `structlog` nor `sentry` anywhere, including `uv.lock`; the implementation uses the standard library `logging` and carries the required fields through `extra=`, so the **binding** requirement of RV-6.3 is satisfied while the named library is not adopted. RV-6.4 is **vacuous**: no error sink is configured, so its 「若配置了」 condition is false and there is nothing to assert. RV-6.5's first half now holds (every error line carries `trace_id` / `error_symbol` / `error_code`) but **no test locks the trace-back to the §6.2 row** | Not a decision to adopt structlog or Sentry, not a change to the five RV texts, not a change to chapter 15's P0-4 row, and not a claim that the log binding is missing — it is present |

### G-22 closed on 2026-12-16 (row not rewritten)

The row above keeps its historical `PROPOSED / NOT APPLIED` text. Measured on 2026-12-16:
chapter 6 of the operative body carries all five definitions (adopted in v6.20 through
`docs/SPEC_ERRATUM_2026-12-15-16.md`), `tools/verify_report.json` reports P0 0 / P1 0 and
contains **no** undefined-reference finding, and the validator/regression batch
`tests/unit/test_rv6_error_contract.py` now holds **12** assertions (the 2026-12-15 note recorded 9;
the G-65 fix added 3). G-65 itself was fixed on 2026-12-15 by **changing the implementation rather than
narrowing the RV wording**: `_http` now returns `REGISTRY[symbol].http`, and all four handlers write an
error line binding `trace_id` + `error_symbol` + `error_code` before responding. Under the §0 legend
`DONE` means a dated batch plus updated validators and tests, and both hold, so **G-22 转为 `DONE`**.
The residuals are **not** folded into G-22: they are registered above as **G-75**. The 2026-12-15 note
that says RV-6.3 / RV-6.5 are unsatisfied is historical text and is not rewritten; this note records
the later measurement.

---

## 4.16 §1.2 declaration-coverage gap registered on 2026-12-16 (not applied)

Found while closing G-21. **Registered only; nothing here is decided, and no §1.2 row, RV text or
checker rule is changed by this section.**

| ID | Status | Gap | What is in the tree today | What this registration is not |
|---|---|---|---|---|
| G-76 | `PROPOSED / NOT APPLIED` | The §1.2 gate's uncovered-row check reads only the 锁定版本 cell | `scripts/check_lockfiles.py` decides whether a row 「declares a version」 from the 锁定版本 cell alone. Measured on 2026-12-16: all 13 rows that declare a version in that cell are routed, and the three unrouted rows (对象存储 / 代码质量 / 容器) declare nothing in **either** cell, so **nothing is missed today**. But a future row that declares a version **only in the 说明 cell** would not be flagged as unrouted. The 说明 cells that carry version-like tokens today are prose (语言 `3.13`, 校验 / 序列化 `2`, ORM `2.0`, MCP SDK 的协议日期) except the Redis client `8.2.x`, which is routed explicitly | Not a decision to widen the check, not a change to any §1.2 row, and not a claim that a declaration is currently unverified — none is |

### G-21 closed on 2026-12-16 (row not rewritten)

The row above keeps its historical `PROPOSED / NOT APPLIED` text. The gap — §1.2's locked stack
versus the private reference implementation — is closed on both sides:

- **Specification side.** v6.18 applied the pin update, v6.19 narrowed §1.2 to components that exist
  (G-63) and the Dockerfile lockfile install was fixed (G-64); v6.43
  (`docs/SPEC_ERRATUM_2026-12-16-15.md`) corrected the frontend-framework row to `15.x` with
  `package-lock.json` as the authoritative pin — after the 2026-12-16 measurement showed v6.18 had read
  the manifest range rather than the lockfile's resolved value — and added the MUST that each declared
  pattern must match its authoritative source's resolved value.
- **Validator and regression side.** `scripts/check_lockfiles.py` grew from 12 to **45** checks and
  asserts every row that declares a version against its authoritative source; the MCP SDK row has no
  authoritative source and is listed as an explicit `REGISTERED GAP` (G-74), never a silent pass.
  `tests/unit/test_spec_stack_table.py` holds 5 assertions, and a six-group mutation back-test was run
  (five red, one negative control green, all restored byte-identically).

Under the §0 legend `DONE` means a dated batch plus updated validators and tests, and both hold, so
**G-21 转为 `DONE`**. The 2026-12-16 note above that records 「G-21's status is unchanged … the
validator for the new MUST is a separate later batch」 is historical text and is **not rewritten**; it
described the state before the gate batch landed, and this note records the later measurement. The
three adjacent observations stay registered as G-72 / G-73 / G-74, and the coverage boundary of the
new check is registered above as **G-76**.

---

## 4.17 §8.7 residuals registered on 2026-12-16 (not applied)

Found while closing G-30. **Registered only; nothing here is decided, and no §8.7 text, §8.1 section
or validator rule is changed by this section.**

| ID | Status | Gap | What is in the tree today | What this registration is not |
|---|---|---|---|---|
| G-77 | `PROPOSED / NOT APPLIED` | One §8.7 MUST is not implemented | §8.7's value table requires that `description` **must not contradict** `## What`. `packages/shared_schemas/shared_schemas/skill_frontmatter.py` records in its own docstring that this is 「不是机器可判定的，本批未实现，留作残留」. The two sibling clauses — `compatibility` must not contradict `## Engine`, and `allowed-tools` must not widen `## Security` — **are** implemented | Not a decision between narrowing the §8.7 wording and implementing the check, not a change to any §8.7 text, and not a claim that the other contradiction clauses are missing |
| G-78 | `PROPOSED / NOT APPLIED` | The §8.7 migration inventory is not under version control | `internal/g30-inventory/` (INVENTORY-2026-12-15.md, build_inventory.py, inventory.json) is required by §8.7 as a read-only inventory before any record enables frontmatter, but `git ls-files` returns nothing for that path, while the implementation and its tests are tracked | Not a decision to track the directory, not a claim that the inventory is wrong, and not a publication-scope decision |

### G-30 closed on 2026-12-16 (row not rewritten)

The row above keeps its historical `PROPOSED / NOT APPLIED` text. The gap — frontmatter and the
package-directory contract absent from the skill shape rules — is closed:

- **Specification side.** v6.14 added §8.7, v6.15 corrected the allowed-key set to seven, and v6.16
  fixed §8.1 at nine mandatory sections.
- **Implementation side.** `packages/shared_schemas/shared_schemas/skill_frontmatter.py` implements the
  seven allowed keys, `name` ≤ 64 and equal to the package directory name, `description` non-empty /
  ≤ 1024 / without `<` or `>`, `compatibility` ≤ 500 and checked against `## Engine`, `allowed-tools` as an
  inline list checked against `## Security`, `license` as a string, `metadata` as a one-level flat map,
  `schema_version` as a string that leaves `SCHEMA_VERSION_MISSING` a warning, the standard-library restricted
  subset, and `validate_skill_package` for the package contract (only `SKILL.md` plus `references/`
  `scripts/` `assets/`, referenced paths must exist, no escaping symlinks, no `.git`, no hidden files,
  index must agree with the tree).
- **Tests and inventory.** `tests/unit/test_skill_frontmatter.py` holds five test classes, and
  `internal/g30-inventory/INVENTORY-2026-12-15.md` is the read-only inventory §8.7 requires; its finding
  is that all six dimensions are not evaluable on the current candidate records, which matches the
  optional-layer rule (no record needs to migrate, and bulk generation stays forbidden).

Under the §0 legend `DONE` means a dated batch plus updated validators and tests, and both hold, so
**G-30 转为 `DONE`**. Two residuals are registered above as **G-77** and **G-78** and are not folded
into this closure. The 2026-12-15 notes that record 「the implementation and validators are still
outstanding」 are historical text and are not rewritten.

---

### G-33 closed on 2026-12-16 (row not rewritten)

The row above keeps its historical `PROPOSED / NOT APPLIED` text. The gap — no field distinguishing
human-authored, AI-assisted, partially AI-generated and AI-generated content — is closed:

- **Specification side.** v6.13 (`docs/SPEC_ERRATUM_2026-12-15-09.md`) added the native enum
  `ai_provenance_type` (five values), `ai_provenance` / `ai_provenance_scope` on the four entity
  tables (8 columns, no new table) and RV-2.9.
- **Implementation side.** `apps/api/app/schemas/ai_provenance.py` provides the discriminated
  validation at the submission schema layer; the three submit bodies carry the two fields;
  `app/api/v1/submit.py` normalises and persists the pair and re-validates the raw-dict batch path.
- **Tests.** `tests/unit/test_ai_provenance_semantics.py` holds 14 assertions, including the four
  negative ones (not part of §11.1 admission, not in sorting or filtering, not in the §19.6
  attribution text, not in the `items` projection); an eight-group mutation back-test was run.

Under the §0 legend `DONE` means a dated batch plus updated validators and tests, and both hold, so
**G-33 转为 `DONE`**. The limits recorded in the §7 note of the same date — addons have no submit
endpoint, the five licence facets in the same bodies are not carried into the payload, and no
migration or write was executed — stay recorded and are not folded into this closure.

---

### G-31 只读校验器批（2026-12-16，本节不构成结案）

**新增** `apps/api/app/schemas/verification_record.py`——**只读校验**：不写入、不推断、不改写、
**不产生任何 `passed` 记录**（本批不建写入路径）。校验内容：六层固定顺序且每层一条
（**省略即失败**，因为「没跑的层必须如实写 `not_run`」，省略会让更高层的通过替较低层补位）、
每层只允许其 `method`、`status` 五值、`blocked` 与 `failed` 互不映射、
`limitations` 必须非空（每条记录必须写明它不证明什么）、摘要变化后**断言过产物**的旧记录必须
`stale`、重跑时 `runId` 必须换新（不得把旧记录重贴标签当作新证据）。
**回归** `tests/unit/test_verification_record_rules.py` 15 条，含两条负向断言：
「本批未引入写入方」（`apps/api/app` 里 `verification_records` 仍只有 4 处 ORM 列声明）
与「校验器不执行任何代码」（无 subprocess / socket / urllib / requests / eval / exec）。
**九组变异回测全部变红、全部按字节还原**（去掉六层计数 / 去掉每层 method / 允许空 limitations /
去掉 stale 规则 / 去掉 runId 换新 / 校验器改写入参 / 引入写入方 / 契约引用退回 §16.x / 引入 subprocess）。
**同批修一处错误交叉引用**：`machine/contracts/verification-record.json` 的 `statusNote` 原写
「§16.x」，而点名该文件的 MUST 实际在 **§2.6-bis 的 v6.17 G-31 规则块**（§16 全文无此引用）；
已改为正确小节并加带日期更正句。**本节不结案**：G-31 仍为 `PROPOSED / NOT APPLIED`，两条未决——
① **无写入方**（今天只有 `static_shape` 产得出来，其余五层需沙箱/模拟/预览，而规格明令采集期不得
执行上游代码）；② `runtime_verification` 在契约表**无列**、在 `apps/api` **零命中**（只存在于内部
`agent_adoption` 模型），因此 v6.17 的 MUST 与 RV-2.10 中「`static_shape` 通过不得让
`runtime_verification` 离开 `not_run`」今天在契约层**无法执行**——该缺陷另行裁决。
**未改**任何规格行、契约字段、表数、端点、错误码、枚举类型、MCP 工具或 RV；契约计数不变。

---

### v6.44 规格批（2026-12-16，G-31 的 `runtime_verification` 缺陷收窄）

**实测**：v6.17 的 MUST 与 RV-2.10 都约束 `runtime_verification`，但该字段在**规格全文只出现这两处**、
在**四张实体表 DDL 里没有列**、在参考实现 `apps/api` 里**零命中**——它只存在于**内部**采用模型
（`agent_adoption` 的三态之一，且该模型未分层）。因此这条 MUST 在契约层**无法执行**。
**裁决**：按所有者裁决（同 G-63「收窄规格、不补实现」先例）收窄措辞。**规格改动**（`docs/SPEC_ERRATUM_2026-12-16-16.md`）：
§2.6-bis 的该 MUST 改为**条件句**——「**若记录携带 `runtime_verification`**（v6.44 更正：该字段当前**只存在于内部
采用模型**，契约表无此列），其语义不变且必须真实……」；RV-2.10 的对应措辞同步收窄，**RV 总数仍为 166**；
新增一条带日期采纳说明。**未新增任何表、列、枚举类型、错误码、端点、MCP 工具、权限项或 RV，不做迁移**；
契约计数 41 表 / 67 端点 / 78 错误码 / 26 枚举类型 / 7 MCP 工具 / 166 RV 不变。**不结案 G-31**（仍 `PROPOSED`：
无写入方、内部模型未分层）。**未移动版本指针**，指针批为下一批；`docs/README.md` 已补 `-16` 索引行
（`check_docs_i18n` 要求覆盖每个 `docs/*.md`）。**验证**：`tools/verify_spec.py` 对 v6.44 报
P0 0 / P1 0、166 RV、7959 行，`title` 与 `last_line` 均为 v6.44。
**本节如实记录一处门禁交互**：新增的 `scripts/check_superseded_spec_notes.py` 以
`build_agent_layer.SPEC_VERSION`（仍为 6.43）判定现行版本，因此**在指针批把 `SPEC_VERSION` 移到 6.44
之前，v6.44 会被判为「已被取代却无历史版本注记」而变红**。这是该守卫第一次遇到「规格批先于指针批」的
窗口；本批**未改该守卫**（改闸门需另行批准），也未擅自扩大为指针批。

---

### v6.44 指针批（2026-12-16）

**指针**——校验器与脚本（`tools/verify_spec.py`、`tools/check_alignment.py`、`scripts/check_error_codes.py`、`scripts/check_enums.py`、`scripts/check_brand_guard.py`、`scripts/check_docs_i18n.py`、`scripts/check_legal_guard.py`、`scripts/check_lockfiles.py`、`scripts/render_spec_html.py`）、`scripts/build_agent_layer.py` 的 `SPEC_VERSION`、9 个单测、`apps/api/app/services/manifest_fetch.py`、`llms.txt`、`AGENTS.md` / `CONTRIBUTING.md` / `GOVERNANCE.md` / 两份 README / `NOTICE` / `docs/README.md` / `docs/SPECIFICATION-en.md` / `docs/ECOSYSTEM_TAXONOMY.md` / `docs/ENGINEERING_STATUS.md` / `docs/LEGAL.md`、`docs/landscape/{peers,capabilities}.yaml`、`machine/contracts/{record-facets,verification-record}.json`、`site/` 6 个文件与 `internal/web/` 9 个文件、`brand/tools/render-x-kit.mjs` 与 `brand/x/copy-paste.txt` 全部指向 v6.44；**带日期历史注记一律未改写**（`AGENTS.md` / 两份 README / `NOTICE` 各追加一条 v6.44 注记，登记册与两份勘误里的 v6.43 引用全部保留为历史）。**v6.43 补历史版本注记**（指向 v6.44 与勘误 `-16`）。**Tier A** include 146 → **148**（v6.44 规格 + 勘误 `-16`），并追加带日期说明。**派生**：`build_site` 26 文件 → `render_spec_html`（v6.44 / 7959 行）→ `check_alignment --strict` **ALL ALIGNED** → `verify_spec`（P0 0 / P1 0）→ `build_agent_layer` + `--check`（13 资源）。**品牌**：OG 卡由更新后的 `site/assets/ogb-social.svg` 重新渲染并**目视比对**（与旧卡仅版本号不同，等宽字体完好、无溢出），随后重渲染 X 套件到 `brand/x`；`check_brand_guard` 13 项全绿，含「04 与 OG 卡逐字节一致」。**验证**：门禁 **31/31**；`tests/unit` **1515 passed / 1 xfailed / 9 subtests**；`packages/shared_schemas` 10 passed。**如实记录一处我的操作失误**：本批我**第二次**犯同一个错误——`machine/public-manifest.json` 的 note 追加多了一个引号，导致 JSON 解析失败、`check_agent_layer.py` 5 项变红；已修复并复核 JSON 合法、include = 148，随后重生成契约层。这是我的操作失误，不是仓库缺陷。**更正上一条 v6.44 规格批注记里的「门禁交互」段落**：该段记录的是规格批落地时的真实状态（守卫红），现已由本指针批解除（`SPEC_VERSION` 移到 6.44 + v6.43 补注记 → 守卫 214 项全绿）；该段按红线未改写，本条为追加更正。**未改**：任何规格行、契约字段、表数、端点、错误码、枚举类型、MCP 工具或 RV；契约计数不变。

---

### G-31 closed on 2026-12-16 (row not rewritten)

The row above keeps its historical `PROPOSED / NOT APPLIED` text. The gap — verification depth is
binary, so a record cannot say which checks ran — is closed on the contract side:

- **Specification side.** v6.17 added the six fixed layers, the per-layer record shape, the MUSTs and
  RV-2.10; v6.44 narrowed the `runtime_verification` MUST to a conditional after the measurement showed
  that field has no contract column.
- **Validator side.** `apps/api/app/schemas/verification_record.py` validates the six-layer rules
  read-only: fixed order, one record per layer, omission rejected, per-layer `method`, five `status`
  values, `blocked` and `failed` never mapped into each other, `limitations` required, `stale` required
  after a digest change, `runId` must change between runs.
- **Tests.** `tests/unit/test_verification_record_rules.py` holds 15 assertions, including two negative
  ones (no writer was introduced; the validator executes nothing), and a nine-group mutation
  back-test was run. The wrong cross-reference in
  `machine/contracts/verification-record.json` (§16.x) was corrected to §2.6-bis.

Under the §0 legend `DONE` means a dated batch plus updated validators and tests, and both hold, so
**G-31 转为 `DONE`**. Two limits stay recorded and are **not** folded into this closure: no writer
exists (only `static_shape` is producible today, and the specification forbids executing upstream code
during collection), and the internal adoption model is still not tiered. The
「G-31 只读校验器批（2026-12-16，本节不构成结案）」 section above is historical text and is not
rewritten; this note records the later decision.

---

### G-32 复测（2026-12-16，签署机制已在，缺口收窄）

只读实测——**登记册行「没有任何记录携带签名」这句作为整体判断已过期**：树里已有签署机制——
`submission_attestations` 表（迁移 `0001_baseline`、ORM 映射、**追加写触发器**
`trg_attest_no_update` / `trg_attest_no_delete`、`supersedes_id` 撤销、索引
`(item_type, item_id, signed_at DESC)`）、`attestation_kind` 枚举三值（`original_author` /
`authorized_agent` / `upstream_owner`）、错误码 3051–3054、
`apps/api/app/core/security.py` 的 Ed25519 `sign_payload` / `verify_payload`
（`key_id` 轮换、旧 key 仍可验、缺 `cryptography` 时**拒绝签名而非静默放行**），以及 §21.3 的
`endorsements` 表（签名 payload 含**条目 `content_sha256`** + 结论 + 清单哈希，列有
`signature` / `key_id` / `stale_at`）；规格 §29.2 已把「投稿人签名 + 时间戳溯源」标为 ✅
（19.3 / 19.5 / 21.2）。**真正缺的更窄**：① 发布者侧签名绑的是**声明字段**（`copyright_holder` + 五个许可分面，
见 `3052` 的说明），**没有绑产物摘要**；② 绑摘要的签名是**审核方背书**，不是发布者身份；③ 身份只是一个
`key_id`，**无 OIDC / keyless 绑定、无透明度日志**；④ 离线可验证今天只覆盖 ogb-archive v1，而其 fixture 是
**合成的**（G-16 注记已记）。**裁决**：G-32 维持 `PROPOSED / NOT APPLIED`，**剩余缺口收窄为这四点**；
台账 `doesNotAmend` 的 `v6.1 attestation fields…` 前提已改为现行口径。**边界（该行自述，本批未动）**：
机制必须保持离线可验证、不得被表述为授权或所有权转移、必须对暂时无法产出签名的记录保持可选、不得变成付费证书方案。
**阶段 3 分档**已把 G-32 判为「需 owner、暂不排期」，本批不排规格批。**未改**：任何规格行、契约字段、表数、
端点、错误码、枚举类型、MCP 工具或 RV；契约计数不变。

---

### G-35 复测（2026-12-16，闸门已实现、38 条已复审）

只读实测——**该行「采集器不要求直接游戏开发相关性」与「38 条既有记录仍待复审」均已过期**：
`internal/research-input/ai-category-pilot-2026-12-03/collect_scale.py`（**受版本控制**）已实现闸门——
`GAME_DOMAIN_TERMS`、`game_domain_evidence()`（docstring：Require explicit game-domain evidence,
never a substring or usefulness guess）、`apply_game_domain()`（把证据写进 `role_evidence.game_domain`，
仅当无 finding 时 `review_status = accepted`，否则 `held`）、`reaudit_existing_game_domains()`。
**保守复审已于 2026-12-05 完成**：`game-domain-reaudit.json`（schema
`ogb.internal.ai-native-game-domain-reaudit.v1`）报 **reviewed 45 / pass 7 / held 38 /
formal_candidate_export 37**，45 条全部是 `models`，顶层 `public` / `approved` / `listed` 全为
`False`，且**每条 item 都带同一条限制**：「Explicit static relevance only; not runtime, safety,
authorisation or public-listing approval.」。**隔离成立**：该行点名的 38 条正是这 38 条 `held`
（finding `game_domain_direct_evidence_missing`），它们**不在正式候选导出内**——
`internal/qc-catalog/candidates.import.ai-native-scale.json`（受版本控制）只有 **37 条**，其中
`ai-models` 恰为 **7 条**（即 pass 的 7 条）。试点报告（2026-12-03）显示 models accepted 0 / held 20、
datasets accepted 0 / held 20，与该行「datasets 运行在任何记录被接受前就停了」一致。
**裁决**：G-35 维持 `PROPOSED / NOT APPLIED`，**剩余缺口收窄为两点**——① **无门禁、无回归**覆盖该闸门
（31 条门禁不覆盖，也没有任何测试锁「显式证据、不得子串猜测」）；② **复审产物未受版本控制**
（`collect_scale.py` 与候选导出都已跟踪，但 `game-domain-reaudit.json` 未跟踪）。
台账 `doesNotAmend` 的 `v6.1 categories…` 前提已改为现行口径。**如实记录一处排期事实**：阶段 3 把
G-35 判为「重内部数据」，而那项重数据工作（38 条复审）**已经完成**，剩下的不是数据工作而是可验证性。
**未改**：任何规格行、契约字段、表数、端点、错误码、枚举类型、MCP 工具或 RV；契约计数不变。

---

### G-36 复测（2026-12-16，规范侧零命中，维持暂缓）

只读实测——**与前几条（内部已实现）相反，这条的规范侧仍未落地**：在现行 v6.44 全文搜
`免费验证` / `托管算力` / `批量导出` / `私有样本` / `metered` / `hosted compute` / `bulk export`
**零命中**，该边界**不在规范正文里**。候选措辞在 `docs/SPEC_V6.2_DRAFT.md` 的 **Appendix E**
（2026-12-05），其 Status 行写明 **DRAFT — PENDING OWNER ADOPTION — NOT IN FORCE**，Authority 行写明
「v6.1 remains the single source of truth. This appendix does not amend v6.1 reading notes 8 or 10, §17,
§18.9 or §21.7」，且该附录**同时覆盖 G-36 / G-37 / G-38 / G-39 四条**。E.1 的实质是：公开开源材料与
托管计算是两种承诺；拟议免费基线是普通公开读取加有限次数的验证操作（受已公布配额、资源预算与已授权
条目约束），**不承诺**无限沙箱算力、批量导出、完整私有语料、无限制抓取或未来所有功能免费；更高量级与
未来商业能力只能经正式带日期修订与公布条款定义；付费排序 / 付费信任徽章 / 付费审核结论 / 售卖未授权
样本一律禁止；信任等级必须来自证据而非付费。**公开面**：`docs/SPECIFICATION-en.md` 与 `README.md`
说的都是**当前状态**（no hosted catalog / no public API / no beta / no live service；There is no hosted
service for external use），**没有**陈述「有限免费验证意图」。**一处本轮未能证实的登记册断言**：G-36 行写
「The public guide states a limited free-verification intention…」——本轮在 `docs/SPECIFICATION-en.md`
**未找到**该句（该文件只匹配到「无托管服务」的现状陈述），可能在站点侧，本轮未核。**实现侧**：
`apps/api/app/core/entitlement.py` 已有分层机制（`DEFAULT_TIERS` / `EntitlementTier` / `ActorTier` /
`resolve()`），并写死「tier 决定多快/多大，role 决定能不能；禁止用 tier 判授权」与「除本文件与
`permissions.py` 外，任何文件出现 `tier_key` 比较即 CI 失败」。**裁决**：维持暂缓；台账 `doesNotAmend`
的 `v6.1 …; v6.2 remains unadopted` 两个前提已改为现行口径；**状态标签不动**（与 G-20 同裁决）。
**未采纳 Appendix E 的理由（如实记录）**：把「基础免费范围」写成规范承诺会与 §17.6 / V3-21「不得宣传
未实现能力」直接冲突——项目今天没有托管服务；该决定留待服务真正存在时再定。**未改**：任何规格行、
契约字段、表数、端点、错误码、枚举类型、MCP 工具或 RV；契约计数不变。

---

### G-37 复测（2026-12-16，实现已接线，机制未入正文）

只读实测——**实现与对抗性回归都已存在且已接线**：`apps/api/app/core/request_guard.py` 的 docstring 自述
「runs **before actor lookup and database work**… an L2 reference implementation pending the registered
v6.2 service-boundary revision, **not a claim that a public service is deployed**」；
`service_guard_middleware` 在 `call_next` 之前完成体量、并发与预算三道检查；
`_edge_budget()` 写明「A credential is unauthenticated at this stage, so **rotating bogus keys must
not evade the source-IP budget**」且 IP 被拒即短路第二次调用；`client_ip()` 写明「Return the first
untrusted hop, **never an attacker-controlled XFF value**」，畸形链**整体**忽略；`request_cost()` 对
`/submit` `/uploads` `/compose` `/reviews` `/sandbox` 加权；`LocalConcurrency` docstring 明写
「**deliberately not called fleet-wide**」；预算存储故障写明「A failed budget store must never become
unlimited access」→ `503` + `dependency: quota_store`。**对抗性回归**
`tests/unit/test_request_guard.py` 12 条，含：不可信对端无法伪造 XFF、可信代理从右取第一个不可信跳、
畸形链回落直连、**拒绝发生在路由与 actor 工作之前**（`call_next.assert_not_awaited()`）、配额存储故障
不是无限放行、并发熔断**先于**配额存储、体量上限先于配额存储、**轮换无效凭据无法绕过 IP 预算**、有效凭据
有独立第二预算、trace 包住 guard、并发计数不为负。**规范侧：原则已在、机制未在**——v6.44 §17（L1612）已写死
「超限：429 + `1020 RATE_LIMIT_EXCEEDED` + `Retry-After` + `X-RateLimit-*` 头。**MUST NOT 在限流分支里
执行任何数据库查询**」，RV-4.6 锁第 31 次请求 → 429 + `Retry-After`；但可信代理边界、IP/凭据双预算、
加权成本、每进程熔断、预算存储失败关闭这些**具体机制在 v6.44 全文零命中**，候选措辞与 G-36 同在
`docs/SPEC_V6.2_DRAFT.md` **Appendix E**（标 DRAFT — NOT IN FORCE）。**裁决**：卫生 + 收窄（同 G-36 口径）；
台账 `doesNotAmend` 的 `v6.1 endpoints…` 前提已改为现行口径；**状态标签不动**（与 G-20 同裁决）。
**剩余缺口收窄为「具体机制未入正文」**——比 G-36 窄，因为规范里已有「限流分支不得查库」这条 MUST。
**未改**：任何规格行、契约字段、表数、端点、错误码、枚举类型、MCP 工具或 RV；契约计数不变。

---

### G-39 复测（2026-12-16，实现完整，双向信任机制未入正文）

只读实测——**实现完整且自述边界诚实**：`apps/api/app/services/webhooks.py` 的 docstring 写明「Callback
activation, signed delivery and replay verification (L2 G-39). This is a **private reference service, not a
deployed public dispatcher**. URL control proves control of the callback endpoint only; **it never proves
authorship or licensing rights**. DNS checks reduce SSRF exposure but **do not replace an outbound
firewall/egress proxy** in a production deployment.」逐项机制：精确激活挑战（`hmac.compare_digest`、**从不记录
token**）；每次连接校验 DNS/IP，拒绝 non-global / multicast / loopback / private / link-local /
unspecified / reserved（注释：「is_global alone treats multicast as public」）；**只跟随同源 307/308**、
`MAX_REDIRECTS=2`、每次重定向重新校验目的地、响应体上限 16 KB；HMAC-SHA256 投递签名，域分隔
`OGB-WEBHOOK-V1` + event_id + timestamp + nonce + body sha256；接收侧校验含时间戳偏移窗口与
**Redis `set nx=True` 一次性消费 nonce**，重放缓存故障**失败关闭**；有界重试（3 次 + 退避，4xx 除 429
即停）且**不记录 secret / URL query / 响应体**；`decrypt_secret` 失败即 `secret_rotation_required`，非激活/已删端点
即 `ATTESTATION_REVOKED`。**对抗性回归 12 条**（`tests/unit/test_webhook_security.py`）：非公开目的地拒绝、
公开目的地接受、URL 形状拒绝、**激活要求精确回显**、**签名篡改与重放被拒**、**过期与缓存故障被拒**、有界重试后
成功、网络故障同样有界并重试、**非激活端点绝不发起网络调用**、旧哈希 secret 要求轮换、**同源重定向重新校验
目的地**、**跨源重定向在转发 token 之前被拒**。**旧行禁用已核实**：迁移 `0006_agent_trust_channels.py` L38–41
注释「Existing rows were registered without an ownership challenge…」后执行
`UPDATE webhook_endpoints SET is_active = false` 并把 `is_active` 默认改为 `false`（downgrade 恢复 `true`）。
**规范侧：表/路由/错误码已在，双向信任机制零命中**——§2.12 有 `secret_nonce BYTEA NOT NULL` 与
`next_retry_at` 及索引 `(status, next_retry_at)`，§3.2 有注册路由（返回一次性 secret），§4.3 有权限矩阵，
`5031 WEBHOOK_DELIVERY_FAILED`（202 异步），§18 内置消费者 ①，§17 用量计量含 `webhook_delivery`，导出禁止
`webhook_endpoints.secret_cipher`；但激活挑战、SSRF 目的地校验、同源有界重定向、HMAC 投递签名、重放保护在
v6.44 全文**零命中**（搜 `回调` / `HMAC` / `重放` / `replay` / `SSRF` 只命中 OAuth nonce、`secret_nonce`、CSP nonce
与 OAuth 的 `hmac.compare_digest`），候选措辞与 G-36 / G-37 同在 **Appendix E（DRAFT — NOT IN FORCE）**。
**裁决**：卫生 + 收窄（同 G-36 / G-37 口径）；台账 `doesNotAmend` 的 `v6.1 route count…` 前提已改为现行口径；
**状态标签不动**（与 G-20 同裁决）。**剩余缺口收窄为「双向信任机制未入正文」**——比 G-36 窄，因为规范已有表、
路由、错误码与加密 secret 的 `secret_nonce`，缺的只是**验证机制**。**未改**：任何规格行、契约字段、表数、端点、
错误码、枚举类型、MCP 工具或 RV；契约计数不变。

---

### G-45 closed on 2026-12-16 (row not rewritten)

The row above keeps its historical `PROPOSED / NOT APPLIED` text, and its numbers are superseded: it says the
manifest declares 9 resources while `machine/` tracks 14 files with six undeclared, that
`verification-record.json` is excluded as PROPOSED / NOT APPLIED, and that the Tier A layering is not
recorded in the contract layer. Measured on 2026-12-16:

- `machine/` tracks **15** files; `machine/contract-manifest.json` declares **13** resources (11 machine
  files plus `AGENTS.md` and `llms.txt`), so **four** machine files are not declared as resources — the
  manifest itself plus the three excluded below.
- Tier A includes **12** machine entries (the 11 declared machine resources plus the manifest itself)
  and excludes **three**: `machine/contracts/catalog-entry.json` (status `PROPOSED / NOT APPLIED`),
  `machine/guard-waivers.json` and `machine/historical-re-review-urls.json` — each listed in
  `machine/contract-manifest.json`'s `notDeclared` with its reason.
- `machine/public-manifest.json` **is itself a declared contract resource** and carries the include and
  exclude sets with a dated note, so the layering **is** recorded in the contract layer.
- `machine/contracts/verification-record.json` is now declared and included, and that file's own
  `status` field reads `SPECIFICATION-NORMATIVE / NOT MACHINE-ENFORCED`.
- `scripts/check_agent_layer.py` asserts both that `notDeclared` matches the machine files the public
  manifest excludes and that every file under `machine/` is declared, listed as `notDeclared`, or is the
  manifest itself (34 checks, all green).

Under the §0 legend `DONE` means a dated batch plus updated validators and tests, and both hold, so
**G-45 转为 `DONE`**. This closure **does not decide** whether the three excluded files should be declared
as contract resources — the row's own 「What this registration is not」 column places that outside this
gap — and it is not a publication-scope decision and not a change to the include / exclude sets.

---

## 4.18 G-47 residuals registered on 2026-12-16 (not applied)

Found while closing G-47. **Registered only; nothing here is decided, and no §28 text, migration,
ORM model or validator rule is changed by this section.**

| ID | Status | Gap | What is in the tree today | What this registration is not |
|---|---|---|---|---|
| G-79 | `PROPOSED / NOT APPLIED` | No migration from `0009` onward has ever been executed, so the §28.2.1 alignment is static evidence only | This machine has no PostgreSQL. The only execution of the chain on record is the 2026-12-12 run in a temporary database that was dropped afterwards, and that run is what produced G-47's original column comparison; `0009` (the G-47 direction-A batch) and every migration after it, `0010`–`0019`, have **never been executed**. The direction-A batch has static evidence only, and `tests/unit/test_usage_claims_alignment.py` says in its own docstring that it does static parsing and does not prove the migration upgrades. Whether `check_showcase_claims` actually rejects, whether the `uq_claim_once` partial unique index can be created, and whether the `NOT NULL` `origin` column without a default fails closed on existing rows are all unverified at runtime | Not a judgement that the migration chain is wrong, not a claim that any migration has been executed or verified, not a decision to relax any `NOT NULL`, constraint or trigger, and not a deployment or publication-scope decision |
| G-80 | `PROPOSED / NOT APPLIED` | The P3 fingerprint-scan switch does not exist, so RV-28.9 cannot be accepted | §28.1's P3 path requires `settings.USAGE_SCAN_ENABLED=true` before it runs and writes only `usage_claims.evidence`, and RV-28.9 requires that nothing runs when the flag is false and that requests go only to already-linked repositories. Measured on 2026-12-16: `USAGE_SCAN_ENABLED` has **zero** matches anywhere under `apps/api`, and `fingerprint_check()` in `app/services/showcase.py` has a definition but **no caller**. RV-28.9 is still an unchecked item in the specification's own list | Not a change to §28.1, §28.5 or RV-28.9, not a claim that `fingerprint_check`'s matching logic is correct or verified, not authorisation to crawl, scan or fetch anything, and not a new endpoint |
| G-81 | `PROPOSED / NOT APPLIED` | The `claim_status` enum type is still declared and created, but no column uses it | The specification still declares `CREATE TYPE claim_status AS ENUM ('pending_author_confirm','confirmed','rejected')`, it is still one of the 26 contract enum types, `0001_baseline` still creates it, `app/db/enums.py` still defines the `ClaimStatus` StrEnum, and `app/db/pg_enum.py` still maps it to the `claim_status` PG type. Measured on 2026-12-16: after `0009` moved `usage_claims.status` to `state` on `claim_state`, **no table column anywhere** uses `claim_status` — in `0001` the only user was `usage_claims.status`. The owner decided on 2026-12-15 that `claim_state` is authoritative and the `claim_status` type is kept | Not a decision to drop the type, not a contract-count change (enum types stay 26), not a reversal of the owner decision of 2026-12-15, and no column is added or removed |

### G-47 closed on 2026-12-16 (row not rewritten)

The §4.3 table row keeps its historical `PROPOSED / NOT APPLIED` text, and its numbers are superseded:
it says the implementation lacks 15 §28.2.1 columns and carries 10 implementation-only columns, that
`item_type` is `TEXT`, that `claim_status` and `claim_state` coexist with `usage_claims.status` on the
former, that `uq_usage_claim` is stricter than `uq_claim_once`, that `check_showcase_claims` does not
exist, that one boolean carries both switches, that `MODELS` maps only `game` / `asset` / `skill`, and
that direction A is not applied. Measured on 2026-12-16:

- `apps/api/alembic/versions/0009_usage_claims_spec_alignment.py` renames seven equivalent columns,
  moves `item_type` to the native `item_type` ENUM, moves `state` from `claim_status` to `claim_state`,
  adds the eight remaining specification columns, drops `fingerprint_matched` in favour of `evidence`,
  replaces the unique constraint with the partial unique index `uq_claim_once`, and creates the
  `check_showcase_claims` trigger as the `3012` database backstop.
- The final column set equals the §28.2.1 columns plus exactly **two** retained implementation columns
  (`claimer_id`, `author_id`), both owner-decided on 2026-12-15.
- The two opt-in switches are independent and each party can flip only its own; `author_confirm` is
  gone from `app/services/showcase.py`, and `MODELS` there maps `game` / `asset` / `addon` / `skill`.
- `tests/unit/test_usage_claims_alignment.py`, `tests/unit/test_wall_filter_pushdown.py` and
  `tests/unit/test_item_type_check.py` hold **50** assertions and pass; `tools/check_alignment.py`'s
  reverse ORM/ENUM check follows `RENAME COLUMN`, `ALTER COLUMN ... TYPE` and `DROP COLUMN`.

Under the §0 legend `DONE` means a dated batch plus updated validators and tests, and both hold, so
**G-47 转为 `DONE`**. The residuals are not folded into this closure: they are registered above as
G-79, G-80 and G-81. This closure is **not** a claim that any migration was executed, and it does not
change §28.2.1, any contract count, or the owner decisions of 2026-12-15.

**Two documentation drifts were observed and are recorded here rather than rewritten.** This
register's own last G-47 notes still list items as not implemented that measured on 2026-12-16 all
exist: the v6.24 note names the mirror-blocklist check, the case-withdrawal cascade and the wall data
source, and batch I names `incident`, §28.6 points, the §28.8 CLI and the §28.4 / §28.8 front-end
pages. And `0008_item_type_check.py`'s docstring still lists `usage_claims` among the tables whose
`item_type` has no CHECK; the sentence stays literally true, but `0009` replaced that column's type
with the native `item_type` ENUM, so it no longer marks a gap. Neither sentence was rewritten.

### G-79 measured on 2026-12-16: the chain was run and three defects were found and fixed (row not rewritten)

The row above keeps its text, and both of its premises are false. Measured on 2026-12-16:

- **The machine does have PostgreSQL.** The project's own loopback stack is running: container
  `opengamebase-v7-postgres-1`, `postgres:16`, `127.0.0.1:55432`, healthy for two days, with database
  `ogb` at `alembic_version = 0005_authorized_intake`, 43 tables, and 12 `games` / 12 `users` rows.
- **The chain was run.** A throwaway database and a throwaway role were created in that cluster;
  `ogb` itself was never touched, and both were dropped afterwards.

Three defects made `alembic upgrade head` impossible, and none of them was visible to the existing
static checks:

| Migration | Failure | Fix |
|---|---|---|
| `0009` | `DatatypeMismatch`: `state` still carried `DEFAULT 'pending_author_confirm'::claim_status`, which PG refuses to cast to `claim_state` | drop the old default before the type change, in both directions |
| `0014` | `StringDataRightTruncation`: the revision id was 33 characters against `alembic_version.version_num varchar(32)` | id shortened to `0014_verification_records` |
| `0017` | same, the id was 39 characters | id shortened to `0017_license_compat_nullable` |

**File names were left unchanged** so this register's dated notes do not become dangling references;
`down_revision` in `0015` / `0018` and three test assertions were updated.

**New gate.** `scripts/check_migration_chain.py` was added to `make check` and asserts both classes
offline: every revision id fits `varchar(32)`, and no `ALTER COLUMN ... TYPE` hits a column that
still carries a `DEFAULT` (the default state is simulated along the chain). It fails on an empty
parse, an unresolvable chain, an unrecognised `op.execute` argument carrying stateful SQL, and an
unresolved placeholder inside a stateful clause. `tests/unit/test_migration_chain.py` holds 7
assertions and **imports the script rather than reimplementing it**; the mutation cases (a 33-char
revision id, removing the `DROP DEFAULT`, an unresolved placeholder) each turn it red.

**Runtime evidence after the fixes.** The chain runs `0001` through `0019` on a throwaway database
(45 tables, 26 enum types); `usage_claims` has 22 columns (specification 17 + COMMON 3 + `claimer_id`
+ `author_id`), the four specification indexes and `trg_check_showcase_claims` are present, and five
behavioural probes confirm the specification — the trigger rejects a case referencing a missing claim
and a claim without the author opt-in, accepts an eligible claim, `uq_claim_once` rejects a duplicate
active claim, and a withdrawn claim frees the key.

**Still open.** The container's `POSTGRES_PASSWORD` differs from `deploy/.env`'s, so `make migrate`,
`make test-integration` and `make check-local` fail on TCP authentication; the `ogb` database is
still at `0005`; the downgrade path was not exercised. No credential was printed and none was
changed.

**AGENTS.md §3's command block was out of date** — it already lacked `scripts/landscape_check.py`
and `scripts/check_superseded_spec_notes.py`, which the Makefile runs. The block now lists all three
gates in Makefile order.

### G-79 closed on 2026-12-16 (row not rewritten)

The row above keeps its historical text. Under the §0 legend `DONE` means a dated batch plus
updated validators and tests, and both hold: the three defects were fixed in the batch above,
`scripts/check_migration_chain.py` and its 7 regressions joined the offline gate, and the chain was
verified end to end.

**The run that closes this entry used no workaround at all.** On a fresh throwaway database and
role, `alembic upgrade head` exited 0 and reached `0019_record_facets_columns`; the database has 45
tables and 26 enum types, `usage_claims` has 22 columns, `uq_claim_once` and
`trg_check_showcase_claims` are present, and all five behavioural probes passed again. The throwaway
database and role were dropped afterwards; `ogb` was never touched and is still at
`0005_authorized_intake`.

**Three residuals are not folded into this closure and are not registered as numbered gaps yet.**
The container's `POSTGRES_PASSWORD` still differs from `deploy/.env`'s, so `make migrate`,
`make test-integration` and `make check-local` fail on TCP authentication; the `ogb` database itself
is still at `0005`; and the downgrade path was not exercised. Whether to register them is an owner
decision.

### G-80 closed on 2026-12-16 (row not rewritten)

The row above keeps its historical text. Under the §0 legend `DONE` means a dated batch plus updated
validators and tests, and both hold: v6.45 (`docs/SPEC_ERRATUM_2026-12-16-17.md`) marks RV-28.9
【预留】 with the five missing pieces and the promotion condition, and §28.1 gained a dated note
recording that the P3 entry point does not exist. The RV count stays 166 and RV-28.9 is still one RV.

**The five missing pieces, restated.** `USAGE_SCAN_ENABLED` has zero matches under `apps/api` and
`Settings` is `extra="forbid"`; `fingerprint_check()` has the right shape but no caller, and the
project has no scheduler; `repo_files` is a parameter, so no code anywhere fetches repository files
for a claim; no code creates `origin='fingerprint'` (`declare()` always writes `self_declared`); and
there is no internal review queue.

**This closure is a narrowing, not an implementation.** P3 is not implemented, 【预留】 is not a
commitment, and nothing in this batch authorises fetching any third-party repository. The
specification no longer claims a P3 path that cannot be accepted.

### G-81 closed on 2026-12-16 (row not rewritten)

The row above keeps its historical text. Under the §0 legend `DONE` means a dated batch plus
updated validators and tests, and both hold: `tests/unit/test_claim_status_enum_retained.py` (8
assertions) locks both halves as an invariant.

**Retention side.** The specification still declares `CREATE TYPE claim_status`,
`0001_baseline.py` still creates it, `app/db/enums.py` still defines `ClaimStatus`, and
`app/db/pg_enum.py` still maps it to the `claim_status` PG type. This follows the owner decision of
2026-12-15: 「`claim_state` is authoritative and the `claim_status` type is kept」.

**Zero-column side.** The specification mentions `claim_status` exactly once — the `CREATE TYPE`
line. The only historical column user was `0001`'s `usage_claims.status`, which `0009` renamed to
`state` and moved to `claim_state`; no migration adds a `claim_status` column, only `0009`'s
**downgrade** casts back to it, and no ORM model maps a column to `ClaimStatus`.

**Mutation back-test.** A migration adding a `claim_status` column, an ORM column mapped to
`ClaimStatus`, and a second specification mention each turned the regression red; a negative control
that only mentions the type in a comment stayed green. Every mutated file was restored
byte-identically (SHA-256 verified).

**What this closure is not.** It is not a decision to drop the type, not a contract-count change
(enum types stay 26), and not a claim that the type will never be used: a future legitimate use
requires deliberately updating the regression.

---

## 4.19 G-79 residuals registered on 2026-12-16 (not applied)

Found while closing G-79. **Registered only; nothing here is decided, and no credential, database or
migration is changed by this section.**

| ID | Status | Gap | What is in the tree today | What this registration is not |
|---|---|---|---|---|
| G-82 | `PROPOSED / NOT APPLIED` | The loopback stack's Postgres password differs from the one `deploy/.env` declares, so the migration entry points cannot authenticate | Container `opengamebase-v7-postgres-1` (`postgres:16`, `127.0.0.1:55432`) is running, but its `POSTGRES_PASSWORD` differs from `deploy/.env`'s — the two were compared as a boolean only and neither value was printed. The root `.env`'s `DATABASE_URL_SYNC` embeds the `deploy/.env` password, so `alembic upgrade head`, `make migrate`, `make test-integration` and `make check-local` all fail with `FATAL: password authentication failed for user "ogb"`. On 2026-12-16 the chain was run against a throwaway role and database instead; the `ogb` role's password was not changed. This — not the absence of PostgreSQL — is why the migrations were never applied on this machine | Not a decision to change any credential, not a claim that the container's password is wrong, no secret is recorded in any file, and not a deployment or publication-scope decision |
| G-83 | `PROPOSED / NOT APPLIED` | The `ogb` database is still at `0005`, so 14 migrations are unapplied there | `ogb` is at `alembic_version = 0005_authorized_intake` with 43 tables, 12 `games` rows and 12 `users` rows. The chain was verified only on a throwaway database (`0001` through `0019`, exit code 0, 45 tables, 26 enum types, five behavioural probes). Applying `0006`–`0019` to `ogb` is a write to the development database and was not authorised. `0012` would fail closed on the 12 `games` rows: `0007` adds `license_code` / `license_media` / `data_freedom` as nullable and `0012` tightens them to `NOT NULL` — the designed fail-closed behaviour, not a defect | Not a claim that `ogb` has been migrated, not authorisation to migrate it, not a decision about backfilling or removing the 12 `games` rows, not a decision to relax any `NOT NULL`, and not a deployment decision |
| G-84 | `PROPOSED / NOT APPLIED` | `0009`'s `downgrade()` was never exercised | The 2026-12-16 batch edited `0009`'s `downgrade()` to drop the `claim_state` default before casting the column back to `claim_status`, mirroring the upgrade fix, but only the upgrade direction was run. The chain was verified from `0001` to `0019` on a throwaway database; no downgrade was executed against any database, and `ogb` was never touched | Not a claim that downgrade works, not a claim that it fails, not a decision to make downgrade runnable, and no migration was executed against `ogb` |

### G-82 closed on 2026-12-16 (row not rewritten)

The row above keeps its historical text. Under the §0 legend `DONE` means a dated batch plus
updated validators and tests, and the dated batch plus its verification both hold, so
**G-82 转为 `DONE`**.

**Root cause, measured.** The container was created 2026-11-29T15:08:43Z and `deploy/.env` was last
written 2026-12-08. The official `postgres` image applies `POSTGRES_PASSWORD` only at initdb, and
the named volume `opengamebase-v7_pgdata` persists, so the `ogb` role kept the 2026-11-29 password
while the repository declares the 2026-12-08 one. Recreating the container would not have fixed it.

**Fix.** `ALTER ROLE ogb PASSWORD …` was executed inside the container with the SQL on stdin, so the
value never reached argv and was never printed. No repository file was changed.

**Verification.** TCP authentication with the declared password succeeds; `alembic current` exits 0
and reports `0005_authorized_intake`; 43 tables and `games` 12 / `users` 12 / `usage_claims` 0 are
unchanged. The project's entry points (`make migrate`, `make test-integration`, `make check-local`)
now authenticate. The container's own environment still shows the old value; that value is only
used at initdb, so it does not affect connections.

**Not done here.** No migration was applied to `ogb`, and the entry point was exercised only through
the read-only `alembic current`. G-83 stays open: its entry point is no longer blocked, but
migrating `ogb` would meet `0012`'s fail-closed on the 12 `games` rows and needs a separate backfill
decision.

### G-83 closed on 2026-12-16 (row not rewritten)

The row above keeps its historical text, and so does the G-82 note above, whose last paragraph
recorded that this item was still open. Under the §0 legend `DONE` means a dated batch plus updated
validators and tests, and the dated batch plus its verification both hold, so
**G-83 转为 `DONE`**.

**Pre-check: no honest backfill existed.** The 12 `games` rows were synthetic fixtures — `name` `n`,
`description` `d`, `upstream_url` / `homepage_url` / `demo_url` / `license_file_ref` all NULL, `tags`
and `platforms` empty, `build_status` `untested`, `source_status` `unknown`, 12 distinct synthetic
submitters. `license_code` could have come from `license_spdx`, but the table carries no media-licence
column, `data_freedom_type` has no `unknown` value, and there was no upstream to read a licence page
from — so any value would have been fabricated, which the project forbids.

**What was done.** On the owner's decision the 12 rows were exported to
`var/ogb_games_backup_20261216.json` (gitignored) and deleted; no foreign key references `games`.
`alembic upgrade head` then exited 0.

**Verification.** `ogb` moved from `0005_authorized_intake` to `0019_record_facets_columns` with 45
tables. `games` is 0; `users` 12, `licenses` 18, `ingestion_candidates` 219, `analytics_events` 16,
`entitlement_tiers` 5 and `event_outbox` 10 are unchanged; `licenses.is_fsf_free` is still
`false=2 / true=16`, so `0018` changed 0 rows; `usage_claims` has 22 columns, `uq_claim_once` and the
`check_showcase_claims` trigger exist, and the `addons` table exists.

**Not done here.** The downgrade direction was not exercised, which is G-84. No other table's data was
touched, and no external URL was accessed.

### G-84 closed on 2026-12-16 (row not rewritten)

The row above keeps its historical text, and so does the G-83 note above, whose last paragraph
recorded that this item was still open. Under the §0 legend `DONE` means a dated batch plus updated
validators and tests, and the dated batch plus its verification both hold, so
**G-84 转为 `DONE`**.

**What the exercise found.** On a throwaway database, `alembic upgrade 0009` then
`alembic downgrade 0008` failed on the first statement with `column "downstream_url" does not exist`.
The downgrade's rename loop used `RENAME COLUMN {new} TO {old}` — the upgrade's direction — so it
tried to rename a column that does not exist at the 0009 shape. The direction was corrected to
`RENAME COLUMN {current} TO {original}`.

**Verification after the fix.** `downgrade 0008` exits 0; the 15-column set of `usage_claims` matches
the 0001 shape; `item_type` is TEXT, `status` is `claim_status` with default
`'pending_author_confirm'::claim_status`, `downstream_name` is NOT NULL, `uq_usage_claim` and the two
old indexes are restored, the three new indexes are gone, and the trigger and function are dropped.

**Two observations recorded, not folded in.** The downgrade maps `withdrawn` and `disputed` to
`rejected` — measured, not inferred: a `withdrawn` claim came back as `rejected`. And the column
**order** differs from the original 0001 DDL, because `fingerprint_matched` is re-added at the end;
the column **set** is identical and PostgreSQL column order carries no semantics.

**Not done here.** Only `0009`'s downgrade was exercised; the `0010`–`0019` downgrades were not.
`ogb` was never touched and is still at `0019_record_facets_columns`.

---

## 4.20 G-84 residuals registered on 2026-12-16 (not applied)

Found while closing G-84. **Registered only; nothing here is decided, and no migration or database is
changed by this section.**

| ID | Status | Gap | What is in the tree today | What this registration is not |
|---|---|---|---|---|
| G-85 | `PROPOSED / NOT APPLIED` | `0009`'s downgrade loses the `withdrawn` and `disputed` states | The downgrade maps `claim_state` back to `claim_status` with a `CASE` that sends `withdrawn` and `disputed` to `rejected`. Measured on 2026-12-16 on a throwaway database: a claim inserted with `state='withdrawn'` came back after `downgrade 0008` with `status='rejected'`. The loss is forced by the target type — `0001`'s `claim_status` has only three values (`pending_author_confirm`, `confirmed`, `rejected`), so `withdrawn` and `disputed` have no home in the old shape. The upgrade direction is lossless, the effect is confined to the rollback path, and `ogb`'s `usage_claims` has 0 rows, so nothing is affected today | Not a claim that the mapping is wrong for a three-value target type, not a decision to change the mapping, not a decision to make downgrade runnable, and no migration was executed against `ogb` |
| G-86 | `PROPOSED / NOT APPLIED` | The `0010`–`0019` downgrades have never been run | Only `0009`'s downgrade was exercised on 2026-12-16 — `upgrade 0009` then `downgrade 0008` on a throwaway database, after its rename direction was fixed. The downgrades of `0010` through `0019` have never been run, and neither has a full downgrade from head to base. Read statically: `0017`'s `compatible SET NOT NULL` and `0018`'s `is_fsf_free SET NOT NULL` fail closed on any NULL row; `0010`'s `engine_type ADD VALUE` is not rolled back at all, and `0007`'s docstring already declares the `item_type` `'addon'` value a known irreversible point. `ogb` is at `0019_record_facets_columns` with 45 tables and was never downgraded | Not a claim that those downgrades work, not a claim that they fail, not a decision to make downgrade runnable, and no migration was executed against `ogb` |

### G-85 closed on 2026-12-16 (row not rewritten)

The row above keeps its historical text. Under the §0 legend `DONE` means a dated batch plus
updated validators and tests, and the dated batch plus its verification both hold, so
**G-85 转为 `DONE`**.

**Why the silent mapping was unacceptable.** `0001`'s `claim_status` has only three values, so
`withdrawn` and `disputed` have no home in the old shape — the loss is forced by the target type.
But mapping them to `rejected` asserts an author rejection that never happened, while §28.3 separates
`rejected` (author refuses), `withdrawn` (declarant withdraws) and `disputed` (author alleges
infringement), and RV-28.5 makes `rejected` terminal.

**What was done.** `0009`'s `downgrade()` now fails closed: a `DO` block at the top counts
`usage_claims` rows in state `withdrawn` or `disputed` and raises
`USAGE_CLAIM_STATE_NOT_REVERTABLE` (`ERRCODE P0001`) before any work, following the `0012` / G-58 line
that a fabricated value is worse than a failed migration.

**Verification on two independent throwaway databases.** With only a `confirmed` row the downgrade
to `0008` still exits 0 and the row stays `confirmed`. With a `withdrawn` row the downgrade is
refused, the version stays at `0009`, the withdrawn row is untouched and the 22-column shape is
unchanged.

**The cost, stated deliberately.** On a database holding withdrawn or disputed claims the downgrade
is unavailable until those rows are resolved. `ogb`'s `usage_claims` has 0 rows, so nothing is
affected today.

### G-86 closed on 2026-12-16 (row not rewritten)

The row above keeps its historical text. This was a **pure verification batch**: no migration, no
validator and no test was changed, because nothing needed changing. Under the §0 legend `DONE`
means a dated batch plus updated validators and tests; the dated batch is the verification itself,
and the second clause is vacuous here — there was no defect to lock.

**What was run.** On a throwaway database and role, `alembic upgrade head` then
`alembic downgrade base`, both exiting 0. At head: `0019_record_facets_columns`, 45 tables, 26 enum
types, 28 `licenses` rows, 0 `license_compatibility` rows. After `downgrade base`: `alembic_version`
empty, one public table (`alembic_version`), 0 enum types, 0 triggers.

**The 67 remaining functions are not residue.** `0001` creates the `pgcrypto` and `pg_trgm`
extensions and no downgrade drops them. Only six functions are migration-created — `0001` ×4,
`0004` ×1, `0009` ×1 — and each has a matching `DROP FUNCTION`; `ogb` has 73 public functions at
head, and 73 − 6 = 67 matches the measurement exactly.

**The two known irreversible points did not block anything.** `0010`'s `engine_type` values and
`0007`'s `item_type` `'addon'` value are not rolled back individually, but `downgrade base` drops the
types with `CASCADE`, so the measurement shows 0 enum types.

**An observation outside this gap.** A fresh `0001`-seeded database has 28 `licenses` rows while
`ogb` has 18 — a pre-existing data difference that predates the `ogb` migration and does not affect
this verification.

**Not done here.** `ogb` was never downgraded and is still at `0019_record_facets_columns`; the
throwaway database and role were dropped.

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

2026-12-15 登记 **G-50**（§16.3 决策表第 4/5 条只枚举 `GPL-3.0-only` / `AGPL-3.0-only` / `LGPL-3.0-only` / `MPL-2.0`，其余 `-only` 与 2.0/2.1/or-later 变体落第 8 条 `unknown`，且 §16.3 仍写 `16×16=256`）、**G-51**（§11.1 摘要与 §16.2 的 28 行不一致：代码行缺 8 个标识符，素材行缺 7 个、把 `OFL-1.1` 写成 `SIL OFL 1.1`、并列入 §16.2 判定为不可用于素材的 GPL/MPL）、**G-52**（第十六章 RV 与附录 F（续）Go/No-Go 仍写 16 行）、**G-53**（§16.2 表未定义 `is_fsf_free` 逐行取值，且 `CC-BY-3.0` / `CC-BY-SA-3.0` / `LGPL-2.0-only` / `LGPL-2.0-or-later` 在 SPDX 无 `isFsfLibre` 字段、FSF 清单页无条目，种子按 DDL 默认记 FALSE）、**G-54**（§16.2 表把 `OFL-1.1` 的 OSI 标为 ❌，SPDX 为 true）、**G-55**（`OGA-BY-3.0` / `OGA-BY-4.0` 不在 SPDX 清单却被当作 `spdx_id`）、**G-56**（规格点名的 `app/services/license_compat.py::check()` 不存在，实际实现在 `app/core/licensing/__init__.py::check_compat()`；该模块 docstring 引用的 `tests/unit/test_license_compat.py` 也不存在）。七条均为 `PROPOSED / NOT APPLIED`：本次登记只改本文件，不改 v6.5 正文、不改实现、不改校验器、不改回归测试；`machine/registered-gaps.json` 未同步（该账本为 Tier A 公开文件，追加属发布可见变更，待所有者决定）。同日的第一批（G3/G4：`licenses` 表结构与 28 行种子对齐规格）属实现批次，不是规格修订。

2026-12-15 稍后（v6.6 采纳）：**G-50 / G-51 / G-52** 的规格正文已在 v6.6 落地（见 `docs/SPEC_ERRATUM_2026-12-15-02.md`）——§16.3 决策顺序覆盖 §16.2 全部 28 行并新增「保留组合」（`Apache-2.0 × GPL-2.0-only / GPL-2.0-or-later`，以及 upstream 与 downstream 同为 copyleft 家族且第 5 条未命中的组合，一律落第 8 条 `unknown`），§11.1 摘要与 §16.2 逐行对齐（代码 21 个、素材 14 个；着色器按代码侧审查，见 G-10），第十六章 RV 与附录 F（续）改为 28 行，§16.4 示例的 reason 依决策顺序改为 `sa-mismatch`。三条状态仍为 `PROPOSED / NOT APPLIED`，待校验器与回归批次（同 G-46 先例）。同日新登记 **G-57**（`license_compatibility.compatible BOOLEAN NOT NULL` 无法表达第 8 条要求的 `compat=null`），按所有者决定本批不改 DDL，仅登记。`machine/registered-gaps.json` 未同步。

2026-12-15 稍后（2b 实现与回归批次已落地）：v6.6 勘误要求的独立批次已在工作树落地——`tools/verify_spec.py`、`tools/check_alignment.py`、`scripts/build_agent_layer.py`、machine 导出与 `machine/public-manifest.json` 全部指向 v6.6；`app/services/license_compat.py::check()` 成为 §16.3 唯一实现，`app/core/licensing/__init__.py` 只保留准入委托与薄别名，漂移的 `ACCEPT_CODE` / `ACCEPT_ASSET` / `COPYLEFT` / `_COMPAT_MATRIX` 常量已移除；`tests/unit/test_license_compat.py` 锁 8 条决策顺序、反例锁死、保留组合、⚠️ 行与 784 全组合，`tests/unit/test_licenses_seed_alignment.py` 追加 §16.2 ↔ `policy_v61` ↔ 种子三向一致与 §11.1 ↔ §16.2 一致（G-08）。**G-50 / G-51 / G-52 / G-56** 因此在规格与校验器两侧均已实施，上表历史状态文字未改写；**G-53 / G-54 / G-55 / G-57** 仍未实施。`machine/registered-gaps.json` 未同步。门禁 29/29 绿，单测 1020 passed / 1 xfailed / 9 subtests。

2026-12-15 稍后（**G-47 方向 A 已落地**，不改规格正文）：新增迁移 `0009_usage_claims_spec_alignment`（重命名等价列、`item_type` 改原生枚举、`status`→`state`/`claim_state`、补 8 个规格列、删 `fingerprint_matched` 改由 `evidence` 承载、唯一约束改 `uq_claim_once`、新增 `check_showcase_claims` 触发器作为 3012 数据库兜底），ORM / `showcase.py` / `claims_mine.py` / `public_showcase.py` / `analytics_admin.py` / 请求体同步；两个 opt-in 开关独立，且各自只能由本方翻转。新增 `tests/unit/test_usage_claims_alignment.py` 锁最终列集合、触发器、ORM 映射与「evidence 永不出现在对外响应」。所有者同日裁决：`claim_state` 为准并保留 `claim_status` 类型；无默认的 NOT NULL 列直接加（有数据即失败关闭）；`author_id` 保留为冗余；`claimer_id` 保持 NOT NULL 并旁加可空 `declarant_subject`——因此规格 §28.4 的匿名登记**未实现**，需另立缺口。同批校验器改动：`tools/check_alignment.py` 的 ORM/ENUM 反向判定补认 `RENAME COLUMN` / `ALTER COLUMN ... TYPE` / `DROP COLUMN`，并按源码行号排序迁移语句。本批未做：撤案例级联、公开案例墙仍聚合 `usage_claims` 而非读 `showcase_cases`、§28.4 端点路径（`/api/v1/usage-claims/*`、`/api/v1/me/usage-inbox/*`）仍不存在、`project_url` 的 mirror-blocklist 校验未实现。门禁 29/29 绿，单测 1036 passed / 1 xfailed / 9 subtests。

2026-12-15 稍后（列级校验落地）登记 **G-58**：迁移 0007 建五许可分面列时未带 NOT NULL（`license_code` / `license_media` / `data_freedom`，games / assets / skills / addons 共 12 处），而规格 §2.4/§2.5/§2.6/§2.6-bis 与 ORM 都要求 NOT NULL；`name_risk_note`（NOT NULL DEFAULT ''）与 `license_font`（可空）两侧一致。状态 `PROPOSED / NOT APPLIED`：本批不改迁移、不改规格，只在新增的 `tests/unit/test_orm_migration_columns.py` 里把 12 处差异写进显式允许清单并附理由。修法应是新增迁移收紧 NOT NULL，需先决定既有行的回填策略。同一校验还修掉一处真实缺陷：`license_compatibility` 的 ORM 继承了 `CommonColsMixin`，映射了规格与迁移都没有的 created_at / updated_at / deleted_at（已按规格去掉该继承）。

2026-12-15 稍后（v6.7 采纳）：**G-04 / G-05-e1** 的规格正文已在 v6.7 落地（见 `docs/SPEC_ERRATUM_2026-12-15-03.md`）——`engine_type` 由 13 值扩为 19 值（新增 `fyrox` / `raylib` / `monogame` / `libgdx` / `stride` / `armory3d`），引擎标注落成应用层规范规则（`unity` / `unreal` / `rpgmaker` 为导入或筛选目标、`defold` 为 source-available / custom licence，这四个取值不得展示「开源引擎」徽章或筛选标签，且不得为标注新增表或列）；§2.6-bis 的模板歧义定死为「可交互玩法」判定并失败关闭；§3.2 新增 `GET /api/v1/search/addons`（端点 59→60）；§16.1 要求两类模板在投影与搜索中可区分；另修正 v6.6 末行版本号笔误。两条状态仍为 `PROPOSED / NOT APPLIED`，待校验器与实现批次（同 G-46 先例）：`app/db/enums.py`、迁移、路由、`scripts/build_agent_layer.py`（断言端点数）与 parity 测试仍描述 v6.6。

2026-12-15 稍后（实现与校验批次已落地）：`app/db/enums.py` 增 6 值、`0001_baseline.py` 的 `ENUMS` 注册表同步为 19 值、新迁移 `0010_engine_type_values`（autocommit_block）给既有库补值、`GET /api/v1/search/addons` 已实现、全部版本指针切到 v6.7（含此前仍读 v6.4 的 `scripts/check_enums.py` 与 `scripts/check_error_codes.py`）、`scripts/build_agent_layer.py` 端点断言改为 60。门禁 29/29、单测 1050 passed。**G-04 / G-05-e1 按 §0 图例转为 `DONE`**，上表历史文字未改写。遗留：`/api/v1/search/all` 仍是三桶、不含 addons——加桶会改响应契约，v6.7 未授权，需另行定案。

2026-12-15 稍后（v6.8 采纳）：**G-24 / G-25 / G-03** 的规格正文已在 v6.8 落地（见 `docs/SPEC_ERRATUM_2026-12-15-04.md`）——新增 §16.2.1 受限许可表达式（叶子必须是 §16.2 精确 id、同一分面只用一种连接词 OR 或 AND、禁止混用与括号嵌套、解析失败或未知叶子按既有未收录口径拒绝且不新造错误码、表达式不跨分面、§16.3 八条与保留组合不变、§19.6 按叶子逐行渲染、写在现有三列且不得新增表或列）；`games` / `assets` / `addons` 增 `dependencies`（skills 已有，扩 schema）、`games` / `skills` / `addons` 增 `engine_compat`、`games` / `assets` 增 `distribution`（共 8 列，全部外链、不得托管二进制）；§11.1 按叶子逐个校验、§16.3 补表达式说明。三条状态仍为 `PROPOSED / NOT APPLIED`，待校验器与实现批次。**G-26 按决定不写入正文**：分发单元与 required/optional/excluded 组件作用域需要组件级证据模型，当前没有任何记录能产出；现在写会造出无法验证的语义，表格方案还会多出第 42 张 PG 表。**重开触发条件**：出现首条「同仓多许可、必须排除某组件才合规」的候选。

2026-12-15 稍后（实现与校验批次已落地）：迁移 `0011_entity_metadata_columns` 加 8 列（写成字面 SQL，列级校验才能静态看见）并完成 ORM 映射；`policy_v61` 新增 `parse_expression` 并抽出 `_single_verdict`，表达式复用单叶规则而不是第二份实现；`license_compat` 按 §16.2.1 展开叶子后合并（upstream OR 取任一、AND 取全部、downstream 取最严）；新增 `tests/unit/test_license_expression.py`（14 条，含畸形写法与未知叶子）。全部版本指针切到 v6.8，契约层已重生成。门禁 29/29、单测 1064 passed。**G-24 / G-25 / G-03 按 §0 图例转为 `DONE`**，上表历史文字未改写；**G-26 仍开放**，重开触发条件不变。

2026-12-15 稍后（**G-58 已落地**）：新增迁移 `0012_facet_columns_not_null`，把 `games` / `assets` / `skills` / `addons` 的 `license_code` / `license_media` / `data_freedom` 共 12 列收紧为 NOT NULL，并补上规格 §2.6 有而 0007 未建的 `skills.data_freedom DEFAULT 'open'`。**失败关闭**：若存在 NULL 行，PG 直接中止迁移，绝不写入占位许可——假许可比迁移失败更糟。列级校验的可空性允许清单已清空，12 处差异是消除而不是隐藏。G-58 按 §0 图例转为 `DONE`。

2026-12-15 稍后（v6.9 采纳）：v6.2 交付说明登记的「§16.3 兼容性算法按分面判定」开放项已在规格正文落地（见 `docs/SPEC_ERRATUM_2026-12-15-05.md`）——新增 §16.3.1 `check_facets()`：非自由闸门无条件生效（`unlicensed` / `non-free` / `mixed` 或 `data_freedom = commercial` → `unknown`，MUST NOT 判为兼容）、未声明分面按 `unknown` 不得默认放行、跨分面配对只在两侧都声明时进行、各分面取最严、并锁死「代码开源 + media 非自由」反例。该项仍待实现与校验批次：`license_compat` 目前只有 `check()`，`/compose/precheck` 仍读单一许可。

2026-12-15 稍后（实现与校验批次已落地）：`app/services/license_compat.py` 新增 `check_facets()`，`check()` 单对语义不变；`/api/v1/compose/precheck` 改为 `check_facets(_facets_of(item), {"code": target})`——响应里的 `licenseSpdx` 仍是兼容形态，判定改走分面向量；`tests/unit/test_license_facets.py` 锁 7 条，含「代码命中白名单 + media 非自由对任何 downstream 都不得判为兼容」的反例。版本指针全部切到 v6.9，契约层已重生成；门禁 29/29、单测 1074 passed。v6.2 交付说明的该开放项就此关闭。需注意：upstream **未声明**的分面按设计判 `unknown`，因此 font 分面为 NULL 而非 `not-applicable` 的记录会让分面判定落 `unknown`——这是有意的失败关闭，不是缺陷。

2026-12-15 稍后（v6.10 采纳）：§3.3 的 `license` 多值与 `osi_only` 语义已在规格正文落地（见 `docs/SPEC_ERRATUM_2026-12-15-06.md`）——多值 OR、按**存储值整体**匹配（不做逐叶匹配）、非法值（空 / NC / ND / 无法解析 / 不在 §16.2）返回 422（`2003 INVALID_FORMAT`）且不得静默忽略；`osi_only` 判定对象是代码许可分面、数据源是运行期 `licenses` 表、非自由与 `not-applicable` 不命中、**受限表达式条目一律不命中**（保守，不得误报）；四个搜索接口（含 v6.7 的 addons）语义一致，Meilisearch 与 PostgreSQL 结果必须等价（索引须带 `licenseCode` 并可过滤）。该项仍待实现批次。同表里的 `engine` 多值参数同样未实现，不在本勘误范围内。

2026-12-15 稍后（v6.11 采纳）：§16.2.1 的「署名文案按叶子逐行渲染」MUST（v6.8 采纳）此前在 §19.6 没有对应规则，规格内部不自洽；v6.11 已补齐（见 `docs/SPEC_ERRATUM_2026-12-15-07.md`）——分面内按叶子逐行、顺序为表达式书写顺序；`OR` 在该分面每一个叶子行末尾追加固定后缀 `（可任选其一）`，`AND` 不追加后缀，单叶子不追加；主分面为表达式时 `suggestedCitation` 与 `attribution.txt` 首行 = 主分面第一个叶子行；CC0 / Unlicense 顶部注记是全局陈述，仅当产生行的每一个分面的全部叶子都不要求署名时出现一次。第十九章 RV 与附录 F 两处验收项措辞同步；§19.1 行保持【预留】并加注记。新登记 **G-59**（§16.2.1 ↔ §19.6 接缝），状态 `PROPOSED / NOT APPLIED`，待实现与校验批次。同日修正 `docs/README.md` 对 v6.10 勘误索引里残留的「400 on illegal values」（应为 422 `2003 INVALID_FORMAT`）。**G-48 / G-49 的表格行原文未改写**：其描述列写的是 v6.4 正文，v6.5 起已不描述现行 §19.6，两条按 v6.5 提交决定仍保持 `PROPOSED / NOT APPLIED`，剩余工作是实现而非规格正文。`machine/registered-gaps.json` 未同步。

2026-12-15 稍后（v6.11 实现与校验批次已落地）：`apps/api/app/services/attribution.py` 成为 §19.6 的唯一实现——主分面判定复用 `policy_v61._side`、表达式复用 `parse_expression` 与 `normalize_spdx_16_2`、署名义务复用 `REQUIRES_ATTRIBUTION_SPDX`，本模块**不硬编码任何 SPDX id**（单测静态断言）；分面内按叶子逐行、`OR` 每个叶子行追加固定后缀 `（可任选其一）`、`AND` 与单叶子不追加、非法分面值抛错失败关闭。新增 `tests/unit/test_attribution.py`（24 条）。全部版本指针切到 v6.11，契约层已重生成；Tier A `include` 补入 v6.11 规格与勘误 07（批 A 遗留的悬空引用）。**G-59** 因此在规格与实现两侧均已实施，上表历史状态文字未改写。同日新登记 **G-60**（规则 6 首行不变式与规则 8 顶部注记在注记出现时不能同时成立）与 **G-61**（规则 5 主分面、规则 6 首行不变式与规则 1 固定行序对 asset 不能同时成立），两条均为 `PROPOSED / NOT APPLIED`，需规格裁决；实现取「注记作前导行」与「主分面行在前」两种读法并已在模块 docstring 写明。`machine/registered-gaps.json` 未同步。

2026-12-15 稍后（v6.12 采纳）：**G-60 / G-61** 的读法已在规格正文定死（见 `docs/SPEC_ERRATUM_2026-12-15-08.md`）——规则 1 固定的是**生成顺序**，规则 6 固定的是**输出行序**：主分面在前、其余分面仍按 `code` → `media` → `font`，因此 asset 读作 `media` → `code` → `font`，game / skill / addon 不变；首行不变式改为约束**第一个署名行**，CC0 / Unlicense 注记定义为排在全部署名行之上的**前导行**，注记出现时文件首行是注记。两处验收项措辞同步。§19.1 行更正为「生成已实现 / 导出仍为【预留】」（v6.11 实现批已落地 `apps/api/app/services/attribution.py`，该行原先写的「零命中」已不成立）。两条因此在规格侧已实施，上表历史状态文字未改写；实现与单测本就取该读法，故无需改校验器或回归测试，版本指针在下一批切换。Tier A `include` 同批补入 v6.12 规格与勘误 08，避免再出现批 A 那样的悬空引用。`machine/registered-gaps.json` 未同步。

2026-12-15 稍后（阶段 3 文档收口批）：核实路线图 `internal/coordination/PROJECT-ADVANCEMENT-WORKFLOW.md` 后更正三处状态漂移——该文件「权威输入」仍写规格书 v6.6（现为 v6.12），阶段 2 仍标「进行中」（G-47 / G-24 / G-25 / G-03 / G-04 / G-05-e1 均已实施，仅 G-26 按决定不写入），阶段 3 未分档；该文件已同步并把阶段 3 拆成三档。**G-34 转为 `DONE`**：登记册原写 `PROPOSED / NOT APPLIED`，但 `packages/shared_schemas/shared_schemas/local_receipts.py`（`CHAIN_VERSION = "OGB-LOCAL-RECEIPT-V1"`）已实现该 sidecar——区分 `metadata_record` / `file_content` / `skill_markdown` / `archive_manifest` / `licence_text` / `catalog_entry` 六类哈希、逐条链到前一条摘要、**写入前**拒绝 IP / 邮箱 / 令牌 / 原始查询文本 / 多余本地路径、拒绝写入公开目录树、篡改 / 截断 / 重复 id / 断链一律失败关闭；`tests/unit/test_local_receipts.py` 覆盖链完整性与隐私最小化并随单测执行，`apps/cli/ogbctl.py` 与 `apps/mcp/tools/catalog.py` 均引用该模块。§0 图例的 `DONE` 要求「校验器与测试同步」，两个条件均已满足；表格行历史文字未改写。**G-35 行写「公开目录保持 0」已不成立**（2026-12-14 注记已记为 4 条），行原文保留，G-35 自身状态不变（游戏域证据闸门与 38 条模型记录保守复审未做）。**G-16 的工具链确认已存在**：`archive.py` 实现 ogb-archive v1 的创建与校验并带 Ed25519 签名（`manifest.json.sig`），`verify_cli.py` 暴露入口，`packages/shared_schemas/tests/test_conformance.py` 锁 observable verdict（含未签名默认失败关闭、错误公钥拒绝）；G-16 仍缺的是**真实内容**——现有 fixture 是合成的。阶段 3 按裁决分三档：可自解（G-33 → G-30 → G-31）、需 owner（G-14 / G-15 / G-16 / G-32，暂不排期，待 owner）、重内部数据（G-35）。`machine/registered-gaps.json` 未同步。

2026-12-15 稍后（v6.13 采纳）：**G-33** AI 生成溯源披露分面已在规格正文落地（见 `docs/SPEC_ERRATUM_2026-12-15-09.md`）——§2.1 新增原生枚举 `ai_provenance_type`（`human_authored` / `ai_assisted_human_refined` / `partially_ai_generated` / `ai_generated` / `undetermined`），`games` / `assets` / `skills` / `addons` 各增 `ai_provenance` 与 `ai_provenance_scope` 两列（共 8 列，不新增表）。**不是布尔**；能表达部分生成（`partially_ai_generated` 且 scope 必填）与人工精修（独立取值 `ai_assisted_human_refined`）；缺失声明记 `undetermined`，**不得**由系统推断，也**不得**被读作「非 AI 生成」；迁移回填既有行一律 `undetermined` + 空 scope（不适用 G-58 的失败关闭口径，本字段不是许可字段）。不改变 §11.1 准入判定、不进入 §19.6 署名文案、不进入 `items` 投影 / §3.3 过滤 / 排序、不表述为任何辖区的法律结论。**契约计数变化**：枚举类型 25 → **26**，RV 158 → **159**（新增 RV-2.9），新增 8 列；表 41 / 端点 60 / 错误码 78 / MCP 工具 7 不变。上表历史状态文字未改写；实现、迁移、ORM 映射与校验器在独立后续批次。Tier A `include` 同批补入 v6.13 规格与勘误 09。`machine/registered-gaps.json` 未同步。

2026-12-15 稍后（v6.14 采纳）：**G-30** Skill frontmatter 可选附加层与包目录契约已在规格正文落地为 §8.7（见 `docs/SPEC_ERRATUM_2026-12-15-10.md`）——frontmatter **永不替代** §8.1 的任何一节，恰好六个允许键（`name` / `description` / `license` / `compatibility` / `metadata` / `allowed-tools`），多余键即 `3024`；`name` 须 `^[a-z0-9-]+$`、≤ 64 且等于包目录名，`description` 非空 ≤ 1024 且禁 `<`/`>`，`compatibility` ≤ 500，`allowed-tools` 不得放宽 `## Security`；**标准库约束**下解析器为受限子集（不得引入 PyYAML），锚点 / 别名 / 块标量 / 嵌套映射 / 流式映射 / 标签一律拒绝；包根目录只允许 `SKILL.md` 与 `references/` / `scripts/` / `assets/`，引用路径必须存在，索引与目录树必须一致。**迁移范围**：可选层故既有记录无需迁移，且不得变成事实强制；2026-12-03 实测 643 条 `skill_md_validation = not_run`；启用前必须先出**只读盘点**，不得批量自动生成 frontmatter；不改变 `skill_md_validation` 语义。**契约计数变化**：RV 159 → **160**（新增 RV-8.10）；表 / 端点 / 错误码 / 枚举 / MCP 不变，无新增表或列。同日新登记 **G-62**：§8.1 正文写「七节必填」且 §8.2 骨架也是七节，但 `skill_md.py:13` 的 `REQUIRED_SECTIONs` 是九节（含 `Dependencies` 与 `Security`），登记册 G-30 行还声称 §8.1 固定九节——三方不一致，本批**不裁决**，需单独定案。`machine/registered-gaps.json` 未同步。

2026-12-15 稍后（v6.15 采纳）：更正 v6.14 §8.7 的一处**自身缺陷**——v6.14 把 frontmatter 允许键写死为恰好六个，排除了 `schema_version`，而该键是本项目既有约定（`validate_skill_md` 建议在前言写明、缺失只发 `SCHEMA_VERSION_MISSING` warning；仓库自带的 `skills/opengamebase/SKILL.md` 也确实带 `schema_version: 1.0`）。按 v6.14 实现会把项目自己的 Skill 判为 `FRONTMATTER_KEY_UNKNOWN`，与既有约定和既有 warning 自相矛盾。v6.15 把允许键更正为**七个**：`schema_version` 允许、**可选**、**必须为字符串**、不映射任何节、**不改变** `SCHEMA_VERSION_MISSING` 语义（缺失仍是 warning 而非 error）；其余六个键约束不变并明令不得放宽。RV-8.10 措辞同步为「七个允许键之外的键」。**不新增表、列、枚举类型、错误码、端点、MCP 工具或 RV**，契约计数不变（41 / 60 / 78 / 26 / 7 / 160）。被否决的两个方向：删掉自带 SKILL.md 的该键；反向把 warning 改成 error。`machine/registered-gaps.json` 未同步。

2026-12-15 稍后（v6.16 采纳）：**G-62 已裁决，以九节为准**（见 `docs/SPEC_ERRATUM_2026-12-15-12.md`）——§8.1 由「七节必填」改为「**九节必填**」，`## Dependencies` 与 `## Security` 进入必填表并写明实现已强制的约束：`Dependencies` 无依赖时整段写 `无` / `none` / `n/a` / `-`，否则每条写作 `` - `kind/name@版本范围` ``（反引号包裹），`kind` 只能是 `skill` 或 `asset`，版本范围须匹配 `^[<>~^=]*\d+(\.\d+){0,2}$`；`Security` 必须显式声明是否需要网络（`network` / `网络`）且必须声明文件/路径访问范围（`file` / `文件` / `path`）。可选节只剩 `## Limitations` 与 `## Examples`；§8.2 骨架改为九节；第七章请求 schema 的「七节」改为「九节」；§8.7 披露注记改为裁决说明。**这是收紧而非放宽**——`## Security` 是网络/文件范围声明的闸门，缺失一律 `3024`，**不得**降级为 warning。**实现不改**（`skill_md.py` 本就是九节），本批只让规格追上实现。**契约计数不变**（41 / 60 / 78 / 26 / 7 / 160），未新增表、列、枚举、错误码、端点、MCP 工具或 RV。`machine/registered-gaps.json` 未同步。

2026-12-15 稍后（v6.17 采纳）：**G-31** 验证深度分层已在规格正文落地（见 `docs/SPEC_ERRATUM_2026-12-15-13.md`）——六层独立记录（`static_shape` / `smoke_run` / `deterministic_simulation` / `sandbox_execution` / `preview_generation` / `pre_publish_recheck`），上游五步链把「静态检查 + 短冒烟运行」合为一步，本版**拆成两层**以便「静态检查不得被读作运行验证」可执行；每层记录遵循 `machine/contracts/verification-record.json`（`status` 五值含 `blocked` 与 `stale`、`runId`、`limitations[]`、`evidenceFiles[]`）；**更高层通过不得推断更低层通过**；`blocked` 不是 `failed`；摘要变化后旧记录必须 `stale` 且 `runId` 换新，**不得**重贴标签当作新证据；每条记录必须写明它不证明什么。`runtime_verification` 语义不变且必须真实——只有 `sandbox_execution` 层 `passed` 才能让它离开 `not_run`，静态层通过**不得**改变它。承载方式：四张实体表各一个 `verification_records JSONB NOT NULL DEFAULT '[]'`，**4 列、不新增表、不新增枚举类型**。**契约计数变化**：RV 160 → **161**（新增 RV-2.10）；表 41 / 端点 60 / 错误码 78 / 枚举 26 / MCP 7 不变。不是许可或质量门槛的放宽，不授权在采集期间执行上游代码。**本批未做**：`machine/contracts/verification-record.json` 自身的 `status`（仍 `PROPOSED / NOT APPLIED`）与 `authority`（仍写 v6.4）未更新，也未从 Tier A exclude 移入 include——该文件是手工维护、不在 `build_agent_layer.py` 生成范围内，提升属独立后续批次。`machine/registered-gaps.json` 未同步。

2026-12-15 稍后（v6.18 采纳）：**G-21** 已按「更新规格、不降级实现」裁决落地（见 `docs/SPEC_ERRATUM_2026-12-15-14.md`）——§1.2 锁定版本更新为实读值：Next.js 15.1.x、FastAPI 0.165.x、Pydantic 2.14.x、SQLAlchemy 2.1.x、Alembic 1.20.x、asyncpg 0.32.x、Meilisearch 1.12、pytest 9.2、PostgreSQL `postgres:16`；FastAPI 行原注「不跨 minor 升级」与实现不符（`pyproject` 声明 `>=` 下限、`uv.lock` 为权威 pin），已改为如实表述；第九章标题同步为 Next.js 15。**契约计数不变**（41 / 60 / 78 / 26 / 7 / 161），不改实现。同日新登记 **G-63**：§1.2 声明了实现中不存在的组件（`Tailwind CSS 3.4.x` 与 `Jest 29 / Playwright 1.48` 不在 `apps/web/package.json`，`rq 1.16` 不在 `pyproject.toml` 与 `uv.lock`），且 §1.2 的 MUST 要求提交 `requirements.txt` 并用 `pip install --require-hashes`、而实现用 `pyproject.toml` + `uv.lock`——补实现还是移除行、该 MUST 是否改，均为裁决，本批不做，已在 v6.18 正文披露并登记。同日另记 **G-17 / G-18 描述漂移**：G-17 的「7 MCP 工具」已实现且对齐（`missing: []`、`extra: []`、`aligned: true`），G-18 的「214 RV」现行是 **161**；两行状态仍为 `PROPOSED`（沙箱、18 条 L2 路由、RV 逐条验收确实未做），历史行文字未改写。`machine/registered-gaps.json` 未同步。

2026-12-15 稍后（v6.19 采纳）：**G-63** 按「收窄规格、不补实现」裁决落地（见 `docs/SPEC_ERRATUM_2026-12-15-15.md`）——删除 §1.2 的 `Tailwind CSS` 行与 `Jest + Playwright` 行（两者都不在 `apps/web/package.json` 的 `dependencies` 或 `devDependencies`），队列行去掉 `RQ`（`rq` 不在 `pyproject.toml` 与 `uv.lock`），依赖锁定 MUST 改为实际口径：`pyproject.toml` **与** `uv.lock` 必须提交、**`uv.lock` 为权威 pin**、**CI 必须按 lockfile 安装**而不得按 `>=` 下限重新解析、前端仍用 `npm ci`。**契约计数不变**（41 / 60 / 78 / 26 / 7 / 161），不改实现。同日新登记 **G-64**：`apps/api/Dockerfile` 第 11–12 行 `COPY apps/api/pyproject.toml` + `uv pip install --system -r apps/api/pyproject.toml`，**既不复制也不使用 `uv.lock`**，按下限现场解析，**违反** v6.19 刚写下的 MUST；改 Dockerfile 还是放宽 MUST 是一次裁决，本批不做。未构建镜像、未安装、未实跑任何构建。`machine/registered-gaps.json` 未同步。

2026-12-15 稍后（登记册卫生批）：按带日期注记更正三处**标签/实质漂移**，表格行原文一律未改写。**G-20** 与 **G-36…G-39** 的 `REGISTERED_IMPLEMENTED_PENDING_V62` 标签已过期——§0 图例把它定义为「不在 v6.1 正文、v6.2 尚未采纳」，而 v6.2 已于 2026-12-05 采纳；四条/五条的实质未变（`source_probes` 仍是已登记 L2 扩展；G-36 免费边界、G-37 边缘预算、G-38 `agent_grants`、G-39 双向回调各自的「不构成」列仍然成立，均非公开部署声明；候选措辞在 `SPEC_V6.2_DRAFT.md` 附录 E，仍是 DRAFT — NOT IN FORCE）。**G-10** 实质已满足：现行规格 §11.1 已写明「着色器等代码类素材按**代码侧**审查（`kind=code`，见 G-10），不在素材白名单内重复列出；GPL / LGPL / AGPL / MPL 在 §16.2 中 `acceptable_for_assets = false`」，v6.6 的 G-51 注记也以此为素材行不列 copyleft 的理由。本批只加注记，不改任何行、不改状态、不改规格、不改实现、不改校验器。`machine/registered-gaps.json` 未同步。

2026-12-15 稍后（v6.20 采纳）：**G-22** 按「补定义而非改引用」裁决落地（见 `docs/SPEC_ERRATUM_2026-12-15-16.md`）——第六章末新增 RV-6.1…6.5，采纳 `docs/SPEC_V6.2_DRAFT.md` 附录 D.2 于 2026-11-30 起草的候选措辞（**非本批发明**）；附录 D.1（§1.2 pin，G-21）已在 v6.18 采纳，至此该附录做完。**不放宽检查器**：`tools/verify_report.json` 此前报「被引用但无定义行: 1 个, 例 ['RV-6.1']」，该报告应因定义已存在而消失。**契约计数变化**：RV 161 → **166**；表 41 / 端点 60 / 错误码 78 / 枚举 26 / MCP 7 不变。不改实现、不改第十五章 P0-4 行（它现在指向真实定义）。`machine/registered-gaps.json` 未同步。

2026-12-15 稍后（v6.21 采纳）：**G-54 / G-55** 两条事实更正落地（见 `docs/SPEC_ERRATUM_2026-12-15-17.md`）。**G-54**：§16.2 的 `OFL-1.1` OSI 格由 ❌ 更正为 ✅——2026-12-15 实读 OSI 官方清单 `https://opensource.org/licenses`，其中列有 `SIL OPEN FONT LICENSE / OFL-1.1 / Special Purpose`，SPDX 的 `isOsiApproved: true` 一致；**该 ❌ 是规格的错误，不是 OSI 的立场**。**行为后果**：`is_osi_approved` 对 `OFL-1.1` 变为 `TRUE`，§3.3 的 `osi_only=true` 自此会命中 `OFL-1.1` 字体条目；`0001_baseline.py` 种子仍写 `FALSE`、parity 测试仍读 v6.20，两者一并在独立后续批次更新。**G-55**：`OGA-BY-3.0` / `OGA-BY-4.0` **不是 SPDX 标识符**（SPDX 无 `OGA-*` 条目、两个 detail 文件 404；OSI 清单中也没有），是项目自有 id，按 OpenGameArt 定义处理（§11.1 已如此写明）；本版**不删行、不改名、不改列名**，只把事实写进规格，并把 §16.2.1 背景、§16.2.1 叶子规则与 §3.3 v6.10 注记的「精确 SPDX id」改为「精确 id」。**MUST NOT**：不得因 `OGA-BY-*` 非 SPDX 就当作未收录而拒收。**契约计数不变**（41 / 60 / 78 / 26 / 7 / 166），不改实现。**证据边界**：OSI 清单通过检索结果内容读到（该结果复现了页面自身的表行）；对同一 URL 的直接抓取只返回 139 字节存根、**不可用**；旁证为 Gentoo `License groups/OSI-APPROVED` 与 Hermine 的 `OFL-1.1` 页；SPDX 的 `OGA-*` 缺失沿用登记册 2026-12-15 的读数，本轮未重新抓取。`machine/registered-gaps.json` 未同步。

2026-12-15 稍后（G-22 校验器/回归批）：新增 `tests/unit/test_rv6_error_contract.py`（9 条断言，实跑全绿），**只锁当前真实成立的行为**。RV-6.1 已断言（此前只有门禁强制、无单测锁）；RV-6.2 部分断言（`AppException` 拒未登记符号、注册表每项有 code/http/message、`INTERNAL_ERROR` 是有文档的 5xx、信封带符号且不含 traceback、404/413/429 三个映射状态码与 §6.2 一致）。**RV-6.3 不成立且未断言**（实现用标准库 `logging` 而非 structlog，只有未预期异常路径写日志，错误行**不绑定错误码符号**）；**RV-6.4 空转**（`apps/api/app` 未配置任何错误汇聚，「若配置了」条件为假，无可断言）；**RV-6.5 不成立且未断言**（§12.2 描述的三项校验与脚本实际不符——它写 `apps/web/src/lib/api-error.ts` 而脚本读 `apps/web/lib/errors.ts`，并声称有「本章表格与 REGISTRY 比对」而脚本没有；且日志不带符号导致回溯链断裂）。同日新登记 **G-65**：`_http` 兜底分支对未映射状态码返回 `(INTERNAL_ERROR, exc.status_code)`，该组合不在 §6.2 内；加上 RV-6.3 / RV-6.5 的链条缺口。**不改规格、不改实现、不放宽任何断言**。`machine/registered-gaps.json` 未同步。

2026-12-15 稍后（**G-65 已修复**，按「改实现、不放宽 RV 措辞」裁决）：实现侧 `apps/api/app/core/exceptions.py`——`_http` 改用 `REGISTRY[symbol].http` 而非 `exc.status_code`，未映射的 Starlette 状态码不再发出 §6.2 里不存在的 (符号, HTTP) 组合（404/413/429 三个已映射状态码行为不变）；新增 `_log_error`，**四个处理器全部**在返回前写一条日志行，绑定 `trace_id` + `error_symbol` + `error_code`（RV-6.3），未预期异常仍带 traceback。规格侧 v6.22 重写 §12.2——按脚本实际三项校验重写，不再点名不存在的 `apps/web/src/lib/api-error.ts`，并补上 RV-6.3 / RV-6.5 所需的日志链 MUST。测试侧 `test_rv6_error_contract.py` 新增 3 条经真实 FastAPI 应用 + TestClient 的断言（未映射状态码返回 `REGISTRY["INTERNAL_ERROR"].http`、`AppException` 返回其 §6.2 http、每条错误行绑定三个字段），该文件现共 12 条全绿。**残留如实记录**：RV-6.3 写「结构化应用日志（structlog 或其继任者）」，实现用标准库 `logging` 经 `extra=` 携带所需字段——**绑定要求已满足，RV 点名的库未采用**；引入 structlog 会改 `pyproject.toml` 与 `uv.lock`，不在本批。**五条 RV 文本一律未改**；契约计数不变（41 / 60 / 78 / 26 / 7 / 166）。`machine/registered-gaps.json` 未同步。

2026-12-15 稍后（v6.23，**版本标注更正批**）：外部只读审计发现版本标注漂移，v6.23 **不改变任何契约内容**，只更正标注（见 `docs/SPEC_ERRATUM_2026-12-15-19.md`）。**文末标记**：`v6.21` 与 `v6.22` 两份规格文件末行都写「文档结束（v6.20 公开版）」，已各自更正；v6.23 带自己的标记；v6.20 原本正确未触碰。**这修改了两份已提交的历史规格文件且只改末行**，正文与历史状态注记未改写。**README.md / README.zh-CN.md** 各 8 处现行 v6.5 引用改为 v6.23；带日期的状态注记（README L115/L117、README.zh-CN L116/L118、SPECIFICATION-en 的两条）**一律不改写**，改为追加新注记。**同批发现并更正过期计数**：两份 README 路线图行的「158 个回归验证点」改为 **166**。契约计数不变（41 / 60 / 78 / 26 / 7 / 166）；不改实现。`machine/registered-gaps.json` 未同步。

2026-12-15 稍后（**G-64 已修复**）：按裁决**改 `apps/api/Dockerfile`、不放宽 MUST**——现在 `COPY apps/api/uv.lock`，并以 `uv export --frozen --no-emit-project --no-dev --format requirements-txt` 导出带哈希的 requirements 后用 `uv pip install --system --require-hashes` 安装，不再按 `pyproject.toml` 的 `>=` 下限重新解析。`--frozen` 保证锁不被更新且锁与 pyproject 不一致时失败关闭；`--no-emit-project` 是必需的，因为 `ogb-api` 在锁里是 `source = { editable = "." }` 而应用源码要到后面的层才 COPY；`--no-dev` 与原 `-r pyproject.toml` 行为一致。本机用 `uv 0.11.19` 验证：导出 exit 0、1917 行、1727 条 `--hash=`；`uv pip install --system --require-hashes -r <该文件> --dry-run` exit 0 且解析出锁定版本（如 `sqlalchemy==2.1.9`、`uvicorn==0.55.0`）。**未构建镜像、未实际安装任何包**。不改规格版本、不改契约计数。`machine/registered-gaps.json` 未同步。

2026-12-15 稍后（**v6.24 采纳：§28.5 按实现收窄**，G-47 后续）：所有者四项裁决——①§3.2 与 §28.5 不一致时以 **§3.2 与实现为准（P-B）**，未实现端点标【预留】；②公开使用量载荷按 §28.5 收紧（删未经双方同意的计数、双 opt-in 不足 3 条返回 0）；③mirror-blocklist 匹配器下沉到 `packages/shared_schemas`、`scripts/mirror_blocklist.py` 反向 import（不写第二份）；④下一批范围为批 1 + 批 2，不需要 PostgreSQL，案例墙与策展台不排期。**规格改动**（`docs/SPEC_ERRATUM_2026-12-15-20.md`）：§3.2 新增 `DELETE /api/v1/claims/{claimId}`（撤回 → `withdrawn`）与 `POST /api/v1/claims/{claimId}/dispute`（`confirmed` → `disputed`），端点 60 → **62**；§28.5 照实现重写，案例详情 / 作者收件箱 / 策展台 / 全量治理视图 / 匿名登记 + 邮件确认标【预留】（**【预留】不是承诺**）；MUST 同步为「唯一公开使用量接口是 `GET /api/v1/items/{itemType}/{entityId}/usage`，只返回 `{downstreamCount}`，不足 3 条返回 0，禁止返回项目 URL、域名、未经双方同意的声明数或任何数量明细」「重复登记返回首次 `id` 与 `200`」「展示授权只能经 `/visibility` 打开」「【预留】期间不得对外宣称这些端点（§17.6 / V3-21 的具体化）」；RV-28.2 更正为实现路径、RV-28.7 标【预留】，RV 仍 166；§3.2 的 v6.1 注记（写 59）与交付说明的 v6.0 原文**一律未改写**，改为追加带日期状态注记。**验证**：`tools/verify_spec.py` 对 v6.24 报 P0 0 / P1 0、166 RV；`spec_endpoints()` 对 v6.24 返回 62、代码仍 60，新增恰为那两行、无删除。**契约计数**：41 表 / **62 端点** / 78 错误码 / 26 枚举类型 / 7 MCP 工具 / 166 RV。**本批未改任何代码**：两个新端点的实现与回归在独立后续批次，落地前 `tools/check_alignment.py --strict` 对 v6.24 报「缺 2」，属预期窗口。**G-47 仍开放**（表格行历史文字未改写）：blocklist 校验、撤案例级联、公开墙数据源未实现，匿名登记现为【预留】且仍需另立缺口。**本轮观察到但尚未登记为编号缺口的开放项**（待所有者决定）：公开墙仍聚合 `usage_claims` 而 §28.2.2 写人工策展 `showcase_cases`；§28.3 无 30 天自动 `rejected`、无作者一次性通知（仓库无出站邮件能力）；§28.6 积分从不写 `points_ledger`；§28.7 无 `incident`、无「正在核查」占位、无 1 小时 purge；§28.8 的 `ogbctl unlink` / `claims` / `inbox` / `manifest init` 不存在；`fingerprint_check()` 无调用方且 `USAGE_SCAN_ENABLED` 在 `apps/api` 不存在（RV-28.9）；§28.4 / §28.8 的前端页面不存在。`machine/registered-gaps.json` 未同步。

2026-12-15 稍后（**批 I 已落地**，所有者裁决合成一批：指针 + 契约层 + 实现 + 校验器/回归，不留红灯提交）：**指针**——`tools/verify_spec.py`、`tools/check_alignment.py`、`scripts/check_error_codes.py`、`scripts/check_enums.py`、`scripts/build_agent_layer.py`、三个单测、`AGENTS.md`、`CONTRIBUTING.md`、`GOVERNANCE.md`、两份 README 与 `docs/SPECIFICATION-en.md` 全部指向 v6.24；`build_agent_layer.py` 端点断言改 62；两份 README 的端点行（此前仍是 v6.7 之前的 59/59）与英文导览的 `60 / 60` 一并更正为 62；带日期状态注记一律未改写，改为追加。**实现**（不需要 PostgreSQL，也未使用）——①mirror-blocklist 匹配器下沉到 `packages/shared_schemas/shared_schemas/mirror_blocklist.py`，`scripts/mirror_blocklist.py` 变为反向 import 的薄壳（**单一实现、不写第二份**），`scripts/check_mirror_blocklist.py` 9 项与 `tests/unit/test_mirror_blocklist.py` 15 条原样通过；②`showcase.validate_repo` 接入名单——非 https、未知主机、命中名单一律 `2003 INVALID_FORMAT`（RV-28.13），名单读不到时**失败关闭**报 `5001`；③`item_usage` 只返回 `{downstreamCount}`，双 opt-in 不足 3 条返回 0，`confirmedTotal` / `myClaim` / note 字段删除（`confirmedTotal` 会泄露未经双方同意的声明数）；④`declare` 幂等——重复登记返回首次 `id` 与 200、不新建行（RV-28.4）；⑤`author_decide` 只接受 `pending_author`，`confirmed` / `rejected` / `withdrawn` / `disputed` 一律拒绝（RV-28.5）；⑥新增 `withdraw`（声明者本人；`pending_author` / `confirmed` → `withdrawn`）与 `dispute`（作者或 admin；`confirmed` → `disputed`）及两条路由 `DELETE /api/v1/claims/{claimId}`、`POST /api/v1/claims/{claimId}/dispute`；⑦`notified_at` **不写**——仓库无出站邮件能力，为一次从未发生的通知写时间戳等于伪造事实。**验证**：`verify_spec` 对 v6.24 报 P0 0 / P1 0、166 RV；`check_alignment --strict` **ALL ALIGNED**——v6.24 声明的「缺 2」窗口关闭（62 / 62）；门禁 29/29；`tests/unit` 1188 passed / 1 xfailed / 9 subtests；`packages/shared_schemas/tests` 10 passed；`unittest discover` 325 OK；内存态变异（阈值归零、匹配器返回 `None`、名单不可读）均使新回归变红，非恒绿。**契约计数**：41 表 / **62 端点** / 78 错误码 / 26 枚举类型 / 7 MCP 工具 / 166 RV。**边界**：未执行任何迁移或触发器（本机无 PostgreSQL），因此不证明 `check_showcase_claims` 触发器与迁移链的运行时行为；`apps/api/Dockerfile` 未 COPY `docs/mirror-blocklist.md`，容器内 `validate_repo` 会失败关闭（5001）直至名单可达，需另定方案；**仍开放**：撤案例级联、公开墙数据源、`incident`、「正在核查」占位、1 小时 purge、§28.6 积分、30 天自动 `rejected`、作者通知、P3 开关、§28.8 CLI、§28.4 / §28.8 前端；`machine/registered-gaps.json` 未同步；`scripts/check_docs_i18n.py` 与 `scripts/check_brand_guard.py` 仍读 v6.4 规格（既有漂移，本批未动）。

2026-12-15 稍后（**指针漂移与 v6.25 标注更正**）：①`scripts/check_docs_i18n.py` 与 `scripts/check_brand_guard.py` 的规格指针由 v6.4 改为 v6.25（既有漂移，本批修正；两者对规格的断言是「头部有英文读者注记」与「永久开源承诺存在」，v6.25 均满足）。②**更正批 3-S 引入的标注缺陷**：v6.25 首次提交（`58d5145`）时标题、文档状态、版本、兼容性、修订清单与文末标记仍写 v6.24——应用脚本把头部改动写丢了（与 `showcase.py` 同类错误），同批正文改动全部正确；本次只更正这 6 处标注，`tools/verify_spec.py` 报告 `title` 与 `last_line` 均为 v6.25、P0 0 / P1 0。③**同批新发现三处仍读 v6.4 的指针**（本批未改，待裁决）：`scripts/check_legal_guard.py`（第 150 行，在门禁内）、`scripts/render_spec_html.py`（第 29 行）、`tests/unit/test_item_type_check.py`（第 17 行）。`machine/registered-gaps.json` 未同步。

2026-12-15 稍后（**批 4：前端对齐 + 三处指针 + v6.25 事实更正**）：①前端对齐——`components/showcase/CaseWall.tsx` 重写为消费新载荷（API 的 `data` 是案例数组；旧代码取 `data.items` 必然落进错误分支，属既有缺陷，批 3 后行字段也变了），去掉 API 不支持的 `itemId` 参数；`app/showcase/page.tsx` 文案更正（原文写「少于 3 条声明的项目不会出现在墙上」，墙已改读案例）；新增 `app/showcase/[slug]/page.tsx`（未发布 / 下架 / disputed → 404；不渲染 `claimIds`）；`app/skills/[slug]/page.tsx` 的用量展示由已删除的 `confirmedTotal` / `publicCases` 改为 `downstreamCount`。②三处 v6.4 指针改 v6.25：`scripts/check_legal_guard.py`（门禁内）、`scripts/render_spec_html.py`、`tests/unit/test_item_type_check.py`。③**v6.25 事实更正**（契约状态不变，purge 与占位仍【预留】）：把「本仓库没有公开案例页也没有 CDN」改为如实描述——有公开案例页、ISR `revalidate=120` 秒（最长约 2 分钟自然失效，满足「1 小时内」），但没有 CDN 与主动 purge 钩子；改 §28.5 末条 MUST 与 RV-28.6 两处措辞，勘误 21 追加第二次更正注记。**未构建前端**：`apps/web/node_modules` 缺失，未擅自 `npm ci`，因此 TSX 改动**未经类型检查或构建验证**。`machine/registered-gaps.json` 未同步。

2026-12-15 稍后（**批 3-P+I 已落地**，合成一批不留红灯提交）：**指针**——校验器、脚本、三个单测、`AGENTS.md`、`CONTRIBUTING.md`、`GOVERNANCE.md`、两份 README 与 `docs/SPECIFICATION-en.md` 全部指向 v6.25，`build_agent_layer.py` 端点断言改 65，README 与英文导览的端点数字 62 → 65，带日期注记未改写、改为追加。**实现**——①`app/core/permissions.py` 新增 `showcase:curate`（仅 admin，判定仍走唯一入口 `can()`）；②`app/services/showcase.py` 新增 `list_cases` / `admin_cases` / `get_case` / `create_case` / `update_case` / `_assert_claims_eligible`（`3012`，逐条列出是哪条 claim 缺哪个开关）/ `_unpublish_cases_for_claim`（下架 + §28.2.2 级联 `author_showcase_opt_in`）/ `_open_dispute_incident`（P1、`state=open`、`fingerprint` 去重），**旧的 `usage_claims` 聚合墙已删除，不保留第二套墙**；③新增路由 `GET /api/v1/showcase/{slug}`、`POST /api/v1/admin/showcase`、`PATCH /api/v1/admin/showcase/{id}`，`GET /api/v1/showcase` 与 `GET /api/v1/admin/analytics/showcase` 改为读案例；④`withdraw` / `dispute` 现已级联下架，`dispute` 另写 incident。**验证**：`verify_spec` 对 v6.25 报 P0 0 / P1 0、166 RV；`check_alignment --strict` **ALL ALIGNED**，端点 **65 / 65**、缺 0 / 多 0——v6.25 声明的「缺 3」窗口关闭；门禁 29/29；`tests/unit` 1205 passed / 1 xfailed / 9 subtests；`packages/shared_schemas/tests` 10 passed；`unittest discover` 342 OK；内存态变异（关掉资格闸门 / 级联 / incident）使新回归变红，非恒绿。**契约计数**：41 表 / **65 端点** / 78 错误码 / 26 枚举类型 / 7 MCP 工具 / 166 RV。**边界**：未执行任何迁移或触发器（本机无 PostgreSQL），`check_showcase_claims` 与 `uq_claim_once` 未做运行时验证；没有任何案例，墙是空的；`GET /api/v1/admin/analytics/showcase` 的载荷由「聚合声明」变为「案例行」（§3.2 行未改，它是运营视图）；「正在核查」占位与 1 小时 purge 仍是【预留】；`notified_at` 仍不写；`machine/registered-gaps.json` 未同步；`check_docs_i18n.py` 与 `check_brand_guard.py` 仍读 v6.4 规格。

2026-12-15 稍后（**v6.25 采纳：案例墙与策展台**）：所有者四项裁决——①端点范围为「墙改读案例 + 策展台 3 条」（`GET /api/v1/showcase/{slug}`、`POST` / `PATCH /api/v1/admin/showcase*`，端点 62 → **65**，治理视图不在本批）；②策展授权新增权限项 `showcase:curate` 进 §4.3（仅 admin，判定仍走 `app/core/permissions.py::can`）；③「正在核查」占位与 1 小时 CDN purge 标【预留】（本仓库没有公开案例页也没有 CDN，本批只保证数据库层立即下架与公开 API 不再返回）；④`disputed` 写 `incidents`（`severity=P1`、`state=open`、`fingerprint` 去重）。**规格改动**（`docs/SPEC_ERRATUM_2026-12-15-21.md`）：§3.2 +3 行；§4.3 策展能力行与 MUST；§28.5 把案例详情与策展台由【预留】升级为实现行、公开墙改为只返回已发布的 `showcase_cases`（不再聚合 `usage_claims`）、案例详情对下架或 `disputed` 一律 `404`，并新增四条 MUST（只返回已发布、撤回/争议时级联下架并按 §28.2.2 级联 `author_showcase_opt_in=false`、`disputed` 写 `incident`、占位与 purge 为【预留】）；§28.2.2 加带日期状态注记；RV-28.6 标【预留】、RV-28.8 改为「`404` + `incident` P1 已建 + 占位【预留】」，RV 仍 166。**验证**：`tools/verify_spec.py` 对 v6.25 报 P0 0 / P1 0、166 RV；`spec_endpoints()` 对 v6.25 返回 65、代码仍 62，新增恰为那三行、无删除。**契约计数**：41 表 / **65 端点** / 78 错误码 / 26 枚举类型 / 7 MCP 工具 / 166 RV。**本批未改任何代码**：三条端点的实现与回归在独立后续批次，落地前 `tools/check_alignment.py --strict` 对 v6.25 报「缺 3」；旧聚合墙在实现批删除，不保留第二套墙。**未创建任何案例**——在有人策展之前墙是空的。**仍开放**：作者收件箱、全量治理视图、匿名登记（均【预留】）、§28.6 积分、30 天自动 `rejected`、作者一次性通知、P3 开关、§28.8 CLI、§28.4 / §28.8 前端；未执行任何迁移或触发器；`machine/registered-gaps.json` 未同步。

2026-12-15 稍后（**G-46 校验器/回归批已落地**，按 §0 图例转为 `DONE`）：不改规格正文、不改实现、不新增闸门。校验器 `tools/verify_spec.py` 新增第 8 项检查（类别 `SHOWCASE_OPT_IN`）——§28.0 红线表里每个反引号限定的 `table.column` 引用都必须是 `usage_claims.<§28.2.1 DDL 中真实存在的列>`，点名的展示授权列集合必须恰为 `downstream_showcase_opt_in` + `author_showcase_opt_in`，全文不得出现未限定为 `downstream_` / `author_` 的裸 `showcase_opt_in`（`items.showcase_opt_in` 由此被锁住）；§28.0 或 §28.2.1 标题缺失、DDL 解析为空、引用集合为空一律记 `P1`（解析为空即失败），通过时记 1 条 `INFO`。回归在既有 `tests/unit/test_usage_claims_alignment.py` 内新增 `TestSection280Wording`（7 条断言，**复用该文件已有的 DDL 解析器，不新建第二份**）——§28.0 只点名两个声明级列、两列都在 §28.2.1 DDL 中、反引号列引用全部可解析、「按声明逐条记录 / 不是条目级授权」措辞在位、全文无裸或条目级记号、迁移只在 `usage_claims` 上 ADD/RENAME opt-in 列、ORM 只有 `usage_claims` 声明该列。**变异回测**（临时脚本在 gitignore 的 `var/` 下，未入库）：把 §28.0 退回 v6.3 措辞、把开关改成不存在的列、删掉一个开关、删 §28.0 标题（校验器与回归同时变红）、删 §28.2.1 标题（校验器变红）、在 ORM 与迁移里各加一条条目级列——六类回退全部变红，未改动的文档保持绿。门禁 29/29 绿；`tests/unit` 1168 passed / 1 xfailed / 9 subtests；`packages/shared_schemas/tests` 10 passed；`python -m unittest discover -s tests/unit` 用项目测试虚拟环境 305 tests OK（系统 Python 因缺 `argon2` 且全局 `mcp` / `scripts` 包冲突报 12 个导入错误，与本批无关）。`tools/verify_report.json` 仅 `INFO` 2 → 3，`P0` / `P1` 仍为 0。**本锁的边界**：不带反引号且不以 `showcase_opt_in` 结尾的散文列名不做机器判定；实现侧为静态检查（ORM 属性与 `ALTER TABLE ... ADD/RENAME COLUMN` 语句），**未执行任何迁移**——本机无 PostgreSQL，本批不证明迁移链可升级、也不证明 `check_showcase_claims` 触发器在运行时拒绝。`machine/registered-gaps.json` 仍记 G-46 为 `PROPOSED_NOT_APPLIED`（Tier A 公开文件，状态变更属发布可见变更，待所有者决定）。

2026-12-15 稍后（**检查器变更：两个扫描型闸门排除 `.next`**）：`scripts/check_codegen_guard.py` 与 `scripts/check_upstream_repos.py` 的 `SKIP_PARTS` 各加 `".next"`。**理由**：`apps/web/.next` 是 Next.js 构建产物、由 `node_modules` 生成，不是源码，与两者早已排除的 `node_modules` 同类；一次前端构建会让两个闸门误报（生成的类型文件里含依赖的上游 URL 与计费域词）。**这不是放宽对源码的规则**：双向探针验证——同样内容（`subscription` + 一个上游 GitHub URL）放在 `apps/web/.next/` 时两个闸门 exit 0，放在 `apps/web/app/`（源码路径）时两个闸门 exit 1（上游扫描命中该文件与 URL、范围守卫报计费域词）。探针文件已用可恢复删除移入回收站。**未改** `machine/guard-waivers.json`，未新增任何豁免；两个脚本均在 Tier A 的 exclude 列表内，不影响公开快照。**范围**：只排除 `.next`，其它构建产物目录未处理。**同批顺带更正上一条状态**：批 4 注记写的「未构建前端」已被后续验证取代——`npm ci` 后 `tsc --noEmit` 0 错误、`next lint` 无警告、`next build` 全绿（19/19 静态页；`/showcase` 静态 + ISR 2m、`/showcase/[slug]` 动态）；为通过 Next 15 的类型阶段，另把 `assets` / `games` / `skills` 三个既有页的 `params` 与 `search` 的 `searchParams` 改为 Promise 形式，并把 `auth/callback` 的 `useSearchParams()` 包进 Suspense。`machine/registered-gaps.json` 未同步。

2026-12-15 稍后（**批 5-P+I 已落地**，合成一批）：**指针**——校验器、脚本、三个单测、`AGENTS.md`、`CONTRIBUTING.md`、`GOVERNANCE.md`、两份 README 与 `docs/SPECIFICATION-en.md` 全部指向 v6.26，`build_agent_layer.py` 端点断言改 66，README 与英文导览数字 65 → 66，带日期注记未改写、改为追加。**实现**——①`showcase.author_inbox` 只返回 `author_id` 等于调用者的声明，**不序列化** `evidence` / `confidence` / `origin`，未知 `state` 报 `2004`；②`GET /api/v1/users/me/usage-inbox` 在 `account.py` 中**定义在 `/{username}` 之前**；③`GET /api/v1/claims/mine` 补可选 `?state=`（未知值 `2004`）；④CLI 新增 `ogbctl unlink --claim <id>`（`DELETE /api/v1/claims/{claimId}`）与 `ogbctl claims [--state ...]`（`GET /api/v1/claims/mine`），走新的 `_remote_get` / `_remote_delete` 助手——只打 `args.instance`、不带 bearer 跟随重定向。**回归**——新增 `tests/unit/test_usage_inbox_batch5.py`（12 条，含禁止内部列的载荷允许清单）；`tests/unit/test_cli_remote_paths.py` 的规格指针由 **v6.1** 改为 v6.26（又一处漂移），并把覆盖扩到三个远端动词 + 非空的路径注册检查。**验证**——`verify_spec` 对 v6.26 报 P0 0 / P1 0、166 RV；`check_alignment --strict` **ALL ALIGNED**，端点 **66 / 66**、缺 0 / 多 0（v6.26 声明的「缺 1」窗口关闭）；门禁 29/29。**契约计数**：41 表 / **66 端点** / 78 错误码 / 26 枚举类型 / 7 MCP 工具 / 166 RV。**边界**——未执行任何迁移或触发器（本机无 PostgreSQL）；收件箱不含条目卡片（没有 claim → 条目的公开投影，`claimIds` 是内部标识符、不得渲染）；前端收件箱页面、全量治理视图、匿名登记、§28.6 积分、30 天自动 `rejected`、作者通知、P3 开关仍开放；`machine/registered-gaps.json` 未同步。

2026-12-15 稍后（**批 6：收件箱条目可读性 + CLI 收尾**，实现批、**无契约变更**）：不加端点、不升规格版本、§28.5 行未改。①`author_inbox` 按 `entity_id` **每个 item_type 一次批量查询**（`model.id.in_(ids)`，不逐条）解析条目，新增 `itemName` / `itemSlug` / `itemUrl`；条目已删除或查不到时回落为 `null` 而不报错；`addon` 因 `details.py` 未注册详情路由而**不给链接**（不发死链）。②CLI 新增 `ogbctl inbox [--pending]`（`GET /api/v1/users/me/usage-inbox`）与 `ogbctl manifest init`（按 §28.8 的 v1 冻结格式在本地写 `ogb-manifest.json` 模板，无 `--force` 不覆盖既有文件，`uses` 留空——**不编造 itemId**）。③回归：`tests/unit/test_usage_inbox_batch5.py` 扩到 12 条（与 `test_cli_remote_paths.py` 合计 16 条全绿），含载荷允许清单、解析、回落、addon 无链接、批量查询断言与 CLI 注册/模板形状。**边界**：未执行任何迁移或触发器（本机无 PostgreSQL）；只落地了 manifest **模板生成器**，P2 解析器（RV-28.11）仍未实现；前端收件箱页面按裁决不做；`machine/registered-gaps.json` 未同步。

2026-12-15 稍后（**批 7：声明与案例面的前端三页**，**无契约变更**——不改 API、不加端点、不升规格版本）：①`/me/usage-inbox` 作者收件箱：列表、确认/拒绝「用过」这一事实、作者侧展示开关、置为争议；事实与授权是两个独立控件且文案分开（§28.4 MUST）。②`/me/usage-claims` 我登记的声明：下游展示开关与撤回。③`/admin/showcase` 策展台：页面读 `/auth/me` 的 role 判定并对非 admin 显示说明，**真正的授权仍在 API 侧唯一入口 `showcase:curate`**；创建案例需手工粘贴 claim UUID（全量治理视图仍【预留】），`3012` 的答复按条渲染（哪条 claim、缺哪个开关，§28.4.1 MUST）。④`/me` 增加两个入口链接；`/search` 把 `SearchFilters` 包进 `Suspense`（防止该页将来变静态时构建失败）。**验证**：`tsc --noEmit` 0 错误、`next lint` 无警告、`next build` 全绿且路由表含三条新路由；构建后已删除 `apps/web/.next` 并还原 `next-env.d.ts`。**边界**：前端没有单测、本机无 PostgreSQL 未起真实 API，因此**浏览器行为未验证**，只验证了类型、lint 与生产构建；`machine/registered-gaps.json` 未同步。

2026-12-15 稍后（**批 8：红线修复（读时复核）+ 案例条目卡片**，**无契约变更**——不加端点、不升规格版本，§28.5 本就写着案例详情含条目卡片）：**本批在排期时发现并修复一处红线缺陷**——`set_showcase_opt_in` 只翻转开关、不下架引用该声明的案例，而公开读路径只按 `published_at` 过滤；数据库触发器 `check_showcase_claims` 只在 `showcase_cases` 写入时触发，管不到 `usage_claims` 的开关变化。结果是：**作者或声明人关掉展示开关后，已发布案例仍可能公开**，直接违反 §28.4（关闭后公开页必须失效）与 §28.0「默认不展示」红线。**修复**：①写路径——任一开关关闭时立即下架引用该声明的已发布案例，且**不替另一方翻转其开关**；②读路径（失败关闭）——`list_cases` 与 `get_case` 在读时复核案例的**每一条** claim 是否仍存在、`confirmed` 且双 opt-in，否则案例完全不公开（详情 404、列表过滤且 `total` 准确）；③条目卡片——`get_case` 按 `claim_ids` 批量解析条目卡片（每个 item_type 一次查询），只显示 `approved` 且未删除的条目（SQL 与 Python 双重核对），`addon` 不给链接（无详情路由），公开墙列表保持轻；④前端 `/showcase/[slug]` 渲染卡片并删除「条目卡片尚未提供」文案。**验证**：新增 `tests/unit/test_case_items_batch8.py`（12 条：卡片、未审核省略、addon 无链接、失去同意/撤回/争议/缺失 claim 一律 404、列表过滤与 total 准确、关开关级联且不翻转对方）；前端 `tsc` 0 错误、`next lint` 干净、`next build` 全绿，产物已删、`next-env.d.ts` 已还原。**边界**：未执行任何迁移或触发器（本机无 PostgreSQL），读时复核只做静态验证；浏览器行为未验证；`machine/registered-gaps.json` 未同步。

2026-12-15 稍后（**v6.28 采纳：积分规格定死到可实现**）：所有者裁决——递减算法定死为同一（`project_url` + 条目）下第 1…5 条被确认的声明分别 +5/+4/+3/+2/+1、同一用户对同一条目累计上限 +25（跨项目合计）；排行榜载体标【预留】（本版不新增端点）；§28.3 的 `submission_events` 用新增的 `action_type` 取值 `claim_confirmed`；`ref_type` 列在实现侧补（新迁移 + ORM），规格保留该列；`users.points` 走服务层事务内同步（先前裁决）。**规格改动**（`docs/SPEC_ERRATUM_2026-12-15-24.md`）：§2.11 的 `reason` 增加四个 §28.6 取值并加注记「`uq_points_dedup` 建在可空 `ref_id` 上，幂等只在 `ref_id` 始终有值时成立，四类事件一律写 `ref_type` / `ref_id`」；`action_type` 新增 `claim_confirmed`（**枚举类型数仍 26**，取值 10 → 11）；§28.3 写清作者确认时写的那条 `submission_events`（`action='claim_confirmed'`、`meta` 带 `claimId` / `itemType` / `entityId`）；§28.6 定死递减算法并新增三条 MUST。**验证**：`tools/verify_spec.py` 对 v6.28 报 P0 0 / P1 0、166 RV；`spec_endpoints()` 仍为 67（无新增端点）；`action_type` 取值由 10 增至 11。**契约计数**：41 表 / 67 端点 / 78 错误码 / 26 枚举类型 / 7 MCP 工具 / 166 RV。**本批未改任何代码**：积分写入、`ref_type` 列与 `uq_points_dedup` 索引的迁移、`enums.py` 与迁移里的 `claim_confirmed`、`submission_events` 写入、`users.points` 同步都在后续批次；在此之前 `scripts/check_enums.py` 仍读 v6.27 并保持绿，指针切换时必须重跑枚举 parity。`machine/registered-gaps.json` 未同步。

2026-12-15 稍后（**v6.27 采纳：全量治理视图**）：所有者裁决——下一批做全量治理视图；权限复用 `showcase:curate`（已是 admin-only，不改 §4.3 矩阵）；策展台的 claim 选择器同批做；积分批留待后续，`users.points` 走**服务层事务内同步**，§28.3 的 `submission_events` 副作用与积分批一并补。**规格改动**（`docs/SPEC_ERRATUM_2026-12-15-23.md`）：§3.2 +1 行（端点 66 → **67**）；§28.5 把治理视图由【预留】升级为实现行（`?state=` / `?origin=` 过滤、分页、含 `evidence`）；新增 MUST——治理视图是**唯一**允许返回 `evidence` 的对外面且仅 admin，非 admin 一律 `1010`，`evidence` 永不出现在任何非 admin 响应，并据此明确 RV-28.1 的「对外响应」指非 admin 面；【预留】清单收窄为匿名登记。**验证**：`tools/verify_spec.py` 对 v6.27 报 P0 0 / P1 0、166 RV；`spec_endpoints()` 返回 67、代码仍 66，新增恰为那一行、无删除。**契约计数**：41 表 / **67 端点** / 78 错误码 / 26 枚举类型 / 7 MCP 工具 / 166 RV。**本批未改任何代码**：该端点的实现与回归在独立后续批次，落地前 `tools/check_alignment.py --strict` 对 v6.27 报「缺 1」。**为积分批记录的两处缺口**：§2.11 的 `uq_points_dedup` 唯一索引在 `0001_baseline.py` 中不存在；§28.3 要求作者确认时写 `submission_events`，当前未实现。`machine/registered-gaps.json` 未同步。

2026-12-15 稍后（**批 9-P+I 已落地**，合成一批）：**指针**——校验器、脚本、三个单测、`AGENTS.md`、`CONTRIBUTING.md`、`GOVERNANCE.md`、两份 README 与 `docs/SPECIFICATION-en.md` 全部指向 v6.27，`build_agent_layer.py` 端点断言改 67，README 与英文导览数字 66 → 67，带日期注记未改写、改为追加。**实现**——①`showcase.admin_claims` 列出全部未删除声明，支持 `?state=` / `?origin=` 过滤与分页，权限走 `can(actor, "showcase:curate")`，非 admin 拿 `1010`，未知过滤值 `2004`；它是**唯一**返回 `evidence` 的对外面。②`GET /api/v1/admin/usage-claims` 注册在 `admin_ops.py`。③策展台改为从治理视图拉取合格声明并用复选框勾选，替代手工填 UUID；页面仍只列 `confirmed` 且双 opt-in 的声明，API 的 `3012` 仍是兜底。**验证**——`verify_spec` 对 v6.27 报 P0 0 / P1 0、166 RV；`check_alignment --strict` **ALL ALIGNED**，端点 **67 / 67**、缺 0 / 多 0（「缺 1」窗口关闭）；门禁 29/29；`tests/unit` 1234 passed / 1 xfailed / 9 subtests；`packages/shared_schemas/tests` 10 passed；`unittest discover` 371 OK；前端 `tsc` 0 错误、`next lint` 干净、`next build` 全绿，产物已删、`next-env.d.ts` 已还原；新增 `tests/unit/test_admin_claims_batch9.py`（8 条：非 admin 1010、admin 可见 `evidence`、未知 state/origin 2004、过滤可用、路由与页面接线）。**契约计数**：41 表 / **67 端点** / 78 错误码 / 26 枚举类型 / 7 MCP 工具 / 166 RV。**边界**：未执行任何迁移或触发器（本机无 PostgreSQL），均未做运行时验证；浏览器行为未验证；`machine/registered-gaps.json` 未同步。

2026-12-15 稍后（**v6.26 采纳：作者收件箱**）：所有者裁决——下一批做作者收件箱；路径按实现惯例取 `/api/v1/users/me/usage-inbox`（与既有 `/users/me/*` 一致）；§28.3 的 30 天自动 `rejected` **不排**（无出站邮件，`notified_at` 仍不写）；CLI 的 `unlink` 与 `claims` 并入本批，`inbox` 等该端点。**规格改动**（`docs/SPEC_ERRATUM_2026-12-15-22.md`）：§3.2 +1 行（端点 65 → **66**）；§28.5 把收件箱由【预留】升级为实现行、决定动作沿用已实现的 `POST /api/v1/claims/{claimId}/author-confirm`（不再单列 `/me/usage-inbox/{id}/decision`）、`claims/mine` 补可选 `?state=`、新增 MUST「收件箱只返回 `author_id` 等于调用者的声明，禁止返回 `evidence` / `confidence` / `origin`」；§28.4 加注记澄清 `/me/usage-inbox` 是前端页面路由。**验证**：`tools/verify_spec.py` 对 v6.26 报 P0 0 / P1 0、166 RV；`spec_endpoints()` 返回 66、代码仍 65，新增恰为那一行、无删除。**契约计数**：41 表 / **66 端点** / 78 错误码 / 26 枚举类型 / 7 MCP 工具 / 166 RV。**本批未改任何代码**：该端点的实现与回归在独立后续批次，落地前 `tools/check_alignment.py --strict` 对 v6.26 报「缺 1」。**仍开放**：全量治理视图、匿名登记（均【预留】）、§28.6 积分、30 天自动 `rejected`、作者通知、P3 开关、其余 §28.8 CLI、前端收件箱与策展台页面。`machine/registered-gaps.json` 未同步。

2026-12-16（**台账文字卫生批**，所有者裁决方向 ①：只改文字，**不动状态标签、不动判定、不动表数**）：`machine/registered-gaps.json` 的 `note` 此前写「v6.37 was adopted on 2026-12-16」并写「must not pretend the specification already lists 41 tables」；G-20 与 G-38 两条 `summary` 写「Pending v6.2 recognition」/「not a v6.1 contract table」。三处前提均已过期：现行唯一事实源是 v6.42，v6.2 已于 2026-12-05 采纳，v6.1 早已不是现行正文，而 `tools/check_alignment.py` 实测正文 `spec_pg_count = 41`（`migration_count = 43`，即 41 + `source_probes` + `agent_grants`）。本批把三处改为**不写死版本号**、且不再禁止声明实测表数的表述，并各加带日期注记；两条 `status` 仍为 `REGISTERED_IMPLEMENTED_PENDING_V62`（标签前提的漂移已由 2026-12-15 卫生批注记记录，本批按裁决**不改标签**）。同批 `tools/check_alignment.py` 的 `schema.note` 由「v6.1 正文仍是 40 张 PG 表……v6.2 尚未采纳」改为不写版本号与表数的表述并加带日期注记——该句与**同一对象自身**的 `spec_pg_count = 41` 自相矛盾；判定逻辑、7 项 `checks` 与对齐结论一律未改。**未改**：规格正文、任何状态值、任何表数、任何文件集合。**边界（如实记录）**：这四句文字**没有任何断言锁定**（`tests/` 下 0 命中），因此本批不构成机器强制——台账侧唯一的强制是 `machine/contract-manifest.json` 对该文件声明的 sha256（改字节而不重生成契约层，`scripts/build_agent_layer.py --check` 会变红）；`check_alignment.py` 的 note 改动则无任何门禁能发现。**验证（2026-12-16）**：`tools/check_alignment.py --strict` **ALL ALIGNED**（规格书 PG 表 41 / 迁移 43 / 已登记 L2 扩展 2 / 未登记多出 0）；`scripts/build_agent_layer.py` 重生成后 `--check` 通过（13 个资源，台账 bytes 25465 → 26837，sha256 随之更新）；门禁 30/30 绿；`tests/unit` 1469 passed / 1 xfailed / 9 subtests，`packages/shared_schemas/tests` 10 passed。**回测**：把台账三处文字退回旧写法 → `scripts/build_agent_layer.py --check` 与 `scripts/check_agent_layer.py` 双双变红（sha256、字节数、生成器同步 3 项失败），而 `scripts/check_gap_register_status.py`（44 signals）与 `tools/check_alignment.py --strict` 仍绿；把 `check_alignment.py` 的 note 退回旧写法 → 全部门禁仍绿，确认该句**无机器强制**。回测后两文件按字节还原并复核（SHA-256 一致）。

2026-12-16（**v6.43 规格批**，所有者裁决方向 ③=①+② 的**规格侧**）：只读实测发现 §1.2 的前端框架行与实现不符——§1.2 锁 `Next.js 15.1.x`，而 `apps/web/package.json` 声明 `^15.1.0`、`apps/web/package-lock.json` 解析 **15.5.29**；`git log` 显示该 lock 只有一次提交 `0688afb`（2026-11-29）且当时解析值已是 15.5.29，因此这是 **v6.18 取错来源**（`docs/SPEC_ERRATUM_2026-12-15-14.md` 自述读的是 `package.json` 的区间），不是后来的漂移，并已随 v6.19…v6.42 传了 24 个版本；其余 §1.2 各行实测全部一致。**规格改动**（`docs/SPEC_ERRATUM_2026-12-16-15.md`）：该行锁定版本改为 `15.x（App Router；package-lock.json 为权威 pin，当前 15.5.29）`；§1.2 新增一条 MUST——表内每个声明版本的行，其权威来源的解析值必须命中该行声明的**模式**（后端 `apps/api/uv.lock`、前端 `apps/web/package-lock.json`、服务镜像 `deploy/docker-compose.yml` 的 `image:`、基础镜像 Dockerfile 的 `FROM`），**不作精确相等比较**，权威来源缺失或解析为空**不得静默通过**。**契约计数不变**（41 表 / 67 端点 / 78 错误码 / 26 枚举类型 / 7 MCP 工具 / 166 RV），不新增 RV、不改代码、不做迁移、不移动版本指针。**G-21 状态未改**：§0 图例的 `DONE` 要求校验器与测试，新 MUST 的校验器属下一批；写「Next 15.1」的历史文字（v6.18 勘误、v6.2 交付说明第 6 行、本登记册 G-21 行）一律未改写。**同次实测的三处相邻问题只登记不裁决**，见 §4.14 的 **G-72**（§1.2 无 Node 行而 `apps/web/Dockerfile` 用 `node:20-alpine`）、**G-73**（`minio/minio:latest` 浮动 tag 且 `nginx:1.27-alpine` 未在 §1.2 声明）、**G-74**（`apps/mcp` 无 `uv.lock`，§1.2 的「`uv.lock` 为权威 pin」覆盖不到 MCP 服务）。**验证**：`tools/verify_spec.py` 对 v6.43 报 P0 0 / P1 0、166 RV、29 章 / 13 附录、7957 行，`title` 与 `last_line` 均为 v6.43。**未做**：指针批（校验器/文档/契约层/Tier A include 与 `docs/README.md` 索引行）与门禁批（新 MUST 的校验器与回归测试）均为独立后续批次；**在指针切到 v6.43 之前，门禁批若先落地会读 v6.42 的 §1.2（写着 15.1.x）而必然变红——这是正确行为，不是缺陷**。

2026-12-16（**v6.43 指针切换批 + 历史版本注记守卫**）：**指针**——校验器（`tools/verify_spec.py`、`tools/check_alignment.py`、`scripts/check_error_codes.py`、`scripts/check_enums.py`、`scripts/check_brand_guard.py`、`scripts/check_docs_i18n.py`、`scripts/check_legal_guard.py`、`scripts/render_spec_html.py`）、`scripts/build_agent_layer.py` 的 `SPEC_VERSION`、8 个单测、`apps/api/app/services/manifest_fetch.py`、`llms.txt`、`AGENTS.md` / `CONTRIBUTING.md` / `GOVERNANCE.md` / 两份 README / `NOTICE` / `docs/README.md` / `docs/SPECIFICATION-en.md` / `docs/ECOSYSTEM_TAXONOMY.md` / `docs/ENGINEERING_STATUS.md` / `docs/LEGAL.md`、`docs/landscape/{peers,capabilities}.yaml`、`machine/contracts/{record-facets,verification-record}.json`、`site/` 6 个文件与 `internal/web/` 8 个文件、`brand/tools/render-x-kit.mjs` 与 `brand/x/copy-paste.txt` 全部指向 v6.43；**带日期历史注记一律未改写，改为追加**（`AGENTS.md` / 两份 README / `NOTICE` 各追加一条 v6.43 注记，`docs/SPEC_GAP_REGISTER.md` 的 19 处 v6.42 引用全部保留为历史）。**Tier A** include 144 → **146**（新增 `OpenGameBase技术规格书_v6.43_公开版.md` 与 `docs/SPEC_ERRATUM_2026-12-16-15.md`，并追加带日期说明）。**派生**：`build_site` 26 文件 → `render_spec_html`（v6.43 / 7957 行）→ `check_alignment --strict` **ALL ALIGNED** → `verify_spec`（v6.43，P0 0 / P1 0，166 RV）→ `build_agent_layer` + `--check`（13 资源）。**品牌**：OG 卡由更新后的 `site/assets/ogb-social.svg` 重新渲染并**目视比对**（与旧卡仅版本号不同，等宽字体完好、无溢出），随后重渲染 X 套件到 `brand/x`；`check_brand_guard` 13 项全绿，含「04 与 OG 卡逐字节一致」。**新守卫（收紧，按所有者批准）**：新增 `scripts/check_superseded_spec_notes.py` 并挂入 `make check`（门禁 **30 → 31**）——仓库根目录每个**已被取代**的规格文件必须在前 12 行携带「历史版本注记」，**现行**文件必须不带；注记必须点名存在的后继规格文件，点名的勘误文件必须存在，且沿后继链必须走到现行版本；现行版本取自 `scripts/build_agent_layer.py` 的 `SPEC_VERSION`（importlib 导入，**不复制常量**）；解析为空即失败。实测 42 个规格文件中 40 个已带注记、现行 v6.43 不带，**唯一缺口是 v6.2**，本批按同一惯例补上其历史版本注记（如实写明 v6.2 → v6.3 **没有**对应勘误文件，勘误序列自 `docs/SPEC_ERRATUM_2026-12-13.md` 才开始）。回归 `tests/unit/test_superseded_spec_notes.py` 9 条（真实仓库通过 + 缺注记 / 现行带注记 / 后继不存在 / 勘误不存在 / 断链 / 空解析六类变红）。**未改**：任何状态标签、任何判定、任何表数、规格正文。**边界**：本机无 PostgreSQL，迁移 0017/0018/0019 仍未实跑；未部署，线上 VPS 仍服务旧 `site/`。**遗留观察（未改）**：v6.3…v6.41 的历史注记里「现行唯一事实来源是 v6.X」一句指向的是**后继**而非今天的现行版本，按「历史文字不改写」惯例保留；守卫只断言注记存在、后继与勘误可解析、链可达现行，不对该句做判定。

2026-12-16（**Tier A include 断言批**，按所有者裁决收紧）：上一批的隔离实验发现——把现行规格从 `machine/public-manifest.json` 的 include 去掉、**同时重生成契约层**后，全部门禁仍然全绿（M5），即「现行规格必须在 Tier A include 里」此前**没有语义断言**，只靠 contract-manifest 的 sha256 挡住未授权的字节改动。本批在 `scripts/check_agent_layer.py` 增加一条断言（34 项）：现行规格文件必须落在 Tier A include 的实际匹配集合内；现行版本沿用该脚本既有的推导（`tools/verify_report.json` 的 `doc` 字段），**不写第二份推导**；版本号解析不出时**失败关闭**（解析为空即失败）。新增纯函数 `operative_spec_rel` / `operative_is_included` 与回归 `tests/unit/test_agent_layer_operative_include.py`（4 条：文件名构造、命中/未命中、未解析失败关闭、真实仓库必须命中）。**变异回测四组（全部按字节还原并复核）**：M1 去掉 v6.43 include 且不重生成 → 红（sha256、字节数、生成器同步 **与新断言**）；M2 去掉 v6.43 include **并重生成契约层**（即 M5 隔离场景）→ **只由新断言变红**，缺口闭合；M3 阴性对照：去掉**历史** v6.42 include 并重生成 → **绿**（断言不过宽）；M4 让 `verify_report.json` 的 `doc` 解析不出版本号 → 红（失败关闭）。**未改**任何状态标签、判定、表数、规格正文、include/exclude 集合本身；`check_agent_layer` 由 33 项增至 34 项，门禁总数仍为 31。

2026-12-16（**G-21 门禁批 + G-22 记 DONE**）：**G-21 门禁批**——按 v6.43 §1.2 的 MUST 扩展 `scripts/check_lockfiles.py`（12 → **45** 项）：解析现行规格的 §1.2 表，**声明的模式一律从规格正文读取**（本文件只负责「行 → 权威来源」的路由，不复制声明），逐行断言权威来源的解析值命中该行声明的**模式**（`15.x` / `0.165.x` / `9.2` / `5.5+` 四种形态，**不作精确相等比较**）；规格单元格若记录了「当前 X.Y.Z」，该值必须与解析值一致（防过期）；双向失败关闭——声明了版本却未被路由的行报错、路由表里指向不存在行的条目报错；`MCP SDK` 行没有权威来源（`apps/mcp` 无 `uv.lock`），按 MUST 以 `REGISTERED GAP` 显式列出 G-74 理由，**不静默通过**。新增回归 `tests/unit/test_spec_stack_table.py`（5 条）。**变异回测六组（全部字节还原并复核）**：M1 `uv.lock` pydantic 2.14.4→2.13.0 红；M2 `package-lock` next 15.5.29→16.0.0 红（模式 + 记录值过期两项）；M3 compose `postgres:16`→`postgres:15` 红（声明镜像不存在 + 模式）；M4 删掉 MCP 行的登记缺口条目 红（不得静默通过）；M5 规格把 Next.js 模式改成 `16.x` 红；M6 阴性对照：FastAPI `0.165.x`→`0.165` **绿**（证明是模式匹配而非精确相等）。**G-22**——按所有者裁决 ①：缺口本身（「被引用但无定义」）已闭合（v6.20 补齐五条定义、`verify_report` 无未定义引用、回归 12 条、G-65 已按「改实现、不放宽 RV」修复），按 §0 图例**转为 `DONE`**；台账 G-22 的 status 与 summary 同步（summary 的 v6.1 前提一并改写）。**structlog / Sentry 残留另立 G-75**（§4.15）：RV-6.3 点名 structlog、§15 的 P0-4 行点名 structlog + Sentry，而 `apps/api` 全树（含 `uv.lock`）两者皆无；RV-6.4 因未配置错误汇聚而空转；RV-6.5 的「回溯到 §6.2 对应行」无测试锁定。**五条 RV 文本、§1.2 表与 §15 的 P0-4 行一律未改**。**未改**任何表数、端点、错误码、枚举类型、MCP 工具、RV；契约计数不变。

2026-12-16（**G-26 复测**，所有者裁决 ②：维持暂缓）：只读实测发现 2026-12-15 注记的断言「no current record produces 组件级证据模型」**今天已不成立**——`internal/qc-catalog` 的内部实验字段 `additional_license_evidence` 共 **432 处 / 56 个文件**，形态为 `{facet, expression, scope, url}`；候选 `bullet3` 记录 `facet: "third_party"`、`scope: "Extras and examples/ThirdPartyLibs excluded from the core Zlib grant"`，其上游许可原文已采集于 `internal/hash-library/_ingest-batch6/batch6-evidence/bullet3.txt`（「licensed under the zlib license, except for the files under 'Extras' and examples/ThirdPartyLibs」）；batch5 另有 `third_party_code`、batch14 另有 `third_party_notices`。**但触发条件只在证据层成立**：这些条目一律是内部实验字段（台账 G-24 已写明 internal experiment only），被排除组件的许可一律 `undetermined`（不是「另一种已知许可」），且**没有任何已授权记录**、无公开条目涉及此形态。**裁决**：维持暂缓，把重开条件从「首条候选」收紧为「首条**已授权**记录」；本批不改规格、不加占位字段、不动 `data_freedom` 与硬拒规则。**新记录一个选项**：`machine/contracts/record-facets.json`（v6.39，2026-12-16 引入，晚于 G-26 的暂缓裁决）的六个 facet 均不含组件作用域，但它证明「不新增表」的 JSONB 路径存在——原「表格方案会多出第 42 张 PG 表」的代价反对不再是唯一选项。**2026-12-15 的注记按红线未改写**，本条为追加更正；台账 G-26 的 `doesNotAmend` 仍写 `v6.1 data_freedom and hard-reject rules`，本批改为现行口径。**未改**：任何 §1.2 / §2.4 / §2.5 / §2.6 行、任何契约字段、表数、端点、错误码、枚举类型、MCP 工具或 RV；契约计数不变。

2026-12-16（**G-27 复测**，所有者裁决 ①：卫生 + 收窄剩余范围，不改规格）：只读实测——**内部模型已完整覆盖本缺口要求的九项**：`internal/qc-catalog` 的 `adoption()` 产出 schema `opengamebase.internal-agent-adoption.v1`，含 `resource_role`（九种角色：asset / library / server / engine / full_game / tool / addon / skill / mcp）、五类权限 `permissions`（network / filesystem / process_execution / secrets / external_accounts，取值含 `undetermined`）、`dependency_freedom`、`coverage_ids`，以及三态分离的 `skill_md_validation` / `mcp_manifest_validation` / `runtime_verification`；它自我声明为实验字段（`adoption_state: internal_candidate_only`、`experimental_fields_not_v61_contract`），且内部覆盖模型由 `internal/agent-trust/build_coverage.py --check` 纳入门禁。**契约侧**：`resource_role` / `coverage_id` / 权限维度在 v6.43 **零命中**，但已有三处相邻覆盖——v6.8 的 `dependencies` JSONB（G-25，依赖级 `accountRequired` / `externalName` / `externalLicense`）、v6.16 的 `## Security` 必填（G-62，网络与文件/路径范围，仅 skills、文档级）、v6.17 的验证深度分层（G-31，规格已落地、实现与校验器未落地）；v6.39 的 `record_facets` 六项均不含角色或权限。**因此剩余缺口收窄为「`resource_role` + 五类权限 + coverage ID 的契约承载」**，G-27 维持 `PROPOSED / NOT APPLIED`，本批不写规格、不加占位字段。**如实记录一条边界**：内部 `permission_evidence` 的 observation 写明「角色级文档复核；未做运行时网络观测」——权限是文档级判断，不是运行时观测；若将来进契约，这条必须写死。**过期前提**：台账 `doesNotAmend` 的 `v6.1 game/asset/skill types…` 已改为现行口径（公开类型自 v6.2 起为四类）；登记册行仍写「three v6.1 public types」与「not an adopted v6.2 schema」——**按红线不改写历史行**，本条为追加更正。**排期事实**：2026-12-15 的「阶段 3 分三档」注记未把 G-27（及 G-28 / G-29）列入任何一档，即当前无排期。**未改**：任何规格行、契约字段、表数、端点、错误码、枚举类型、MCP 工具或 RV；契约计数不变。

2026-12-16（**G-28 复测**，所有者裁决 ①：卫生 + 收窄，不改规格、不改采集器）：只读实测——**登记册行与台账 summary 描述的「只查窄主题集」已过期**：`internal/research-input/scale-wave1/collect_primary.py` 的 `QUERIES` 每类已达几十个主题，并带显式 **G-28** 注释（「The broad topic:audio 6244 and topic:music 6639 hold mostly audio tooling and libraries, which the role gate correctly re-routes, so they are queried after these … Wider topics remain discovery only: the same primary-text and adversarial role gates apply」）；同目录存在 `collect_primary.py.bak-before-b7-topic-expansion`，说明经过 B3 / B4 / **B7** 多轮放宽。**执行状态**（`state.json` 只读聚合）：起始 2026-12-01、最后观测 **2026-12-05**；查询 **11,648 全部完成**；见过仓库 **20,724**；接受 **6,018**（另有 617 重复、338 缺许可或 README、337 质量下限、400 许可文本不符）。**宽主题确被查询**：`audio|topic:music|*`（total_count 2327）、`fonts|topic:font|*`（490）、`fonts|topic:fonts|*`（294）、`fonts|topic:opentype|*`（55）等均 `done=True` 且有 `discovered`。**关键发现——约束已经转移**：拒绝长尾由角色/证据闸门主导（音频 `fewer_than_three_production_audio_files` 1717、`…;audio_content_intent_not_explicit` 2097、`…;audio_tool_or_library_not_audio_pack` 645/604；字体 `production_font_file_missing` 312；游戏 `playable_project_marker_missing` 682、`game_intent_not_explicit;playable_project_marker_missing` 607；库 `library_intent_not_explicit` / `game_domain_or_direct_game_development_evidence_missing` 数百），**该行「窄主题集是类别下限的约束」今天已不成立**——而闸门正是该行明令不得放宽的部分。**如实限定四点**：① 探针数字为 2026-12-02（14 天前），**未复测**（需联网）；`topic_probe.json` 覆盖 **5 类**（audio / fonts / assets / ui-vfx / templates），比该行提到的三类更广；② 采集器**未受版本控制**（`internal/research-input/scale-wave1/` 仅 1 个文件被跟踪，而 `internal/agent-trust/*` 653 个文件受跟踪）；③ **无任何校验器/测试**锁住「宽主题仅用于发现、护栏不变」，31 条门禁覆盖的是 `internal/agent-trust/*` 而非 `internal/research-input/*`；④ 采集器最后活动为 2026-12-05，本轮未运行任何采集。**因此 G-28 维持 `PROPOSED / NOT APPLIED`**（§0 图例的 `DONE` 要求校验器与测试，本项两者皆无），**剩余缺口收窄为「护栏无机器强制 + 采集器未纳入版本控制」**。台账 `doesNotAmend` 的 `v6.1 evidence thresholds…` 前提已改为现行口径。**未改**：任何规格行、契约字段、表数、端点、错误码、枚举类型、MCP 工具或 RV；契约计数不变。

2026-12-16（**G-29 复测**，所有者裁决 ①：卫生 + 收窄，不改规格、不改守卫）：只读实测——**登记册行与台账 summary 描述的两个误判与「README 没用」均已不成立**：`internal/research-input/scale-wave1/role_rules.py`（docstring：Adversarial resource-role rules shared by collection and offline re-audit）已发出本缺口要求的全部守卫——`game_domain_or_direct_game_development_evidence_missing`、`non_game_role_language`、`catalog_or_link_list_not_resource`、`external_account_or_token_requirement_unresolved`、`third_party_download_license_scope_unresolved`、`noncommercial_external_content_requires_explicit_exclusion`；**README 现在确实被使用**：`evaluate(category, paths, readme, meta)` 把 README 作为**有界主文本**（`readme[:64_000]`）并入域证据，注释写明「README is bounded primary text supplied by the collector; topics remain hints」。**两个点名案例的当前处置**（`state.json` 的 `seen`，20,724 条中）：`ilesinge/shabda` → `role_review:fewer_than_three_production_audio_files;external_account_or_token_requirement_unresolved;third_party_download_license_scope_unresolved;noncommercial_external_content_requires_explicit_exclusion`（外部账号、第三方下载许可范围、非商用外部内容三项分面全部命中）；`jkool702/forkrun` → `role_review:fewer_than_three_production_audio_files;audio_content_intent_not_explicit;audio_tool_or_library_not_audio_pack`（不再被当成 engine 通过，而是作为工具/库被拦下）。这些码在 20,724 条中出现数千次（仅 `external_account_or_token_requirement_unresolved` 单码 301 次）。**如实限定四点**：① `role_rules.py` **未受版本控制**（未跟踪，与 `collect_primary.py` 同况）；② **无任何校验器/测试**覆盖它，31 条门禁覆盖 `internal/agent-trust/*` 而非 `internal/research-input/*`；③ 证据来自 **2026-12-05** 结束的那次采集，本轮未重跑；④ 守卫是**拒绝码清单**，能证明拦下了什么、**不能证明没有假阴性**——目录内的离线复审（`deep_audit.py` / `inspect_adversarial.py`）本轮**未运行**。**因此 G-29 维持 `PROPOSED / NOT APPLIED`**（§0 图例的 `DONE` 要求校验器与测试，本项两者皆无），**剩余缺口收窄为「守卫无机器强制 + 未纳入版本控制 + 无假阴性证明」**。台账 `doesNotAmend` 的 `v6.1 types, licence whitelist…` 前提已改为现行口径。**未改**：任何规格行、契约字段、表数、端点、错误码、枚举类型、MCP 工具或 RV；契约计数不变。

2026-12-16（**G-30 记 DONE + 登记 G-77 / G-78**）：按所有者裁决 ①——**G-30 转为 `DONE`**：规格侧（v6.14 §8.7、v6.15 允许键更正为七个、v6.16 §8.1 定为九节必填）+ 实现侧（`packages/shared_schemas/shared_schemas/skill_frontmatter.py`：七个允许键、`name` ≤64 且必须等于包目录名、`description` 非空/≤1024/不得含 `<`/`>`、`compatibility` ≤500 且与 `## Engine` 矛盾即拒、`allowed-tools` 须为行内列表且不得放宽 `## Security`、`license` 须为字符串、`metadata` 扁平映射至多一层缩进、`schema_version` 须为字符串且不改变 `SCHEMA_VERSION_MISSING` warning 语义、标准库受限子集、`validate_skill_package` 包目录契约）+ 回归（`tests/unit/test_skill_frontmatter.py` 五个测试类）+ §8.7 强制的只读盘点（`internal/g30-inventory/INVENTORY-2026-12-15.md`，结论是六项维度对现有候选记录全部不可评估，与「可选层、无需迁移、不得批量生成」一致）全部齐备，§0 图例的两个条件都满足。**另立两个缺口**：**G-77**——§8.7 取值表要求 `description` **不得与 `## What` 矛盾**，模块 docstring 自述「不是机器可判定的，本批未实现，留作残留」（对照：`compatibility` vs `## Engine`、`allowed-tools` vs `## Security` 两条**已实现**）；**G-78**——§8.7 要求的迁移盘点目录 `internal/g30-inventory/` **未受版本控制**（`git ls-files` 无输出，而实现与回归均已跟踪）。**如实限定**：31 条门禁中的 `scripts/lint_internal_skills.py` 不引用 frontmatter，该校验器目前只被单测覆盖。**台账 `doesNotAmend` 的 `v6.1 section 8.1…` 前提已改为现行口径**；登记册 2026-12-15 记录「实现与校验器未落地」的注记按红线未改写。**未改**：任何 §8.7 / §8.1 文本、任何契约字段、表数、端点、错误码、枚举类型、MCP 工具或 RV；契约计数不变。

2026-12-16（**G-31 复测**，所有者裁决 ①：卫生 + 收窄，不改规格、不改实现）：只读实测——**规格侧与「列」都已落地，但六层语义本身既无实现也无校验器**：v6.43 保留 v6.17 的六层固定顺序（`static_shape` / `smoke_run` / `deterministic_simulation` / `sandbox_execution` / `preview_generation` / `pre_publish_recheck`，每层限定允许的 `method`）与全部 MUST（更高层不得推断更低层、`blocked` ≠ `failed`、摘要变化后必须 `stale` 且 `runId` 换新、每条必须写明不证明什么、`runtime_verification` 只有 `sandbox_execution` 通过才能离开 `not_run`、采集期不得执行上游代码、不新增表只加 4 个 JSONB 列、不新增枚举类型）；四张实体表 DDL 有 `verification_records JSONB NOT NULL DEFAULT '[]'`，迁移 `0014_verification_records_columns.py` 用字面 SQL 加 4 列，ORM 四个模型均映射，回归 `tests/unit/test_verification_records_columns.py` 锁五件事（四列字面 SQL、默认空数组且迁移不得写入 `passed` / `INSERT` / `UPDATE`、不新增表与枚举、ORM 恰好 4 次、列级允许清单保持为空）。**未落地的四条**：① 六层规则零实现——`apps/` 下搜六层名称与 `verification_tier` 零命中，列是空的 JSONB 列表，没有任何代码写入或校验分层记录；② 形状未被强制——`machine/contracts/verification-record.json` 自述 `SPECIFICATION-NORMATIVE / NOT MACHINE-ENFORCED`，并写明「No validator enforces it and no implementation reads this file」；③ **RV-2.10 未被任何测试断言**（现有回归只锁列，不锁六层语义）；④ 内部模型仍三态——`internal/qc-catalog` 的 `agent_adoption` 仍是 `runtime_verification` / `skill_md_validation` / `mcp_manifest_validation`，未分层。**因此 G-31 维持 `PROPOSED / NOT APPLIED`**，剩余缺口收窄为这四条。**过期前提**：台账 `doesNotAmend` 的 `v6.1 verification states…` 已改为现行口径；台账 summary 与登记册行都写「现有 enum 无法表达中间层」——**契约侧今天已能表达**（JSONB 列 + JSON 内受限值集），**内部侧仍不能**，措辞需按此区分（登记册历史行按红线不改写）。**排序**：按所有者裁决，排序冲突依 2026-12-15 阶段 3 链——下一条实现目标是 **G-33**，再 **G-31**。**未改**：任何规格行、契约字段、表数、端点、错误码、枚举类型、MCP 工具或 RV；契约计数不变。

2026-12-16（**G-33 实现批**，所有者裁决 ①：校验放提交 schema 层，Pydantic 判别式，同 record_facets 先例；四条「不得」做负向断言）：**新增** `apps/api/app/schemas/ai_provenance.py`——`coerce_provenance`（缺失即 `undetermined`、**显式拒绝布尔**、非五值即拒）与 `validate_ai_provenance_pair`（`partially_ai_generated` 须 scope 非空且不得为纯空白；`human_authored` / `undetermined` 须 scope 为空；其余两值任意）。**接线**：`SubmitGameBody` / `SubmitAssetBody` / `SubmitSkillBody` 各加 `aiProvenance` / `aiProvenanceScope` 两字段与 `model_validator`；`app/api/v1/submit.py` 新增 `_provenance()`，把规范化后的二元组带进 `data`（`create_submission` 以 `model(**data)` 落库），**批量入口传裸 dict 不走 Pydantic，因此同函数再校验一次**并以 `VALIDATION_ERROR` 拒绝。**四条「不得」的负向断言**：§11.1 准入（五个取值下 `is_admitted` 判定完全一致，且 `policy_v61.py` 不引用 provenance）、§3.3 排序与过滤（`search.py` 不引用 provenance）、§19.6 署名（`build_attribution` 无 provenance 参数且输出不含该词）、`items` 投影（`Item` 表列不含 provenance）。**回归** `tests/unit/test_ai_provenance_semantics.py` 14 条。**变异回测八组全部变红、全部按字节还原**（M1 去掉 partially 的 scope 必填 / M2 去掉 human·undetermined 的 scope 禁填 / M3 缺失默认改 human_authored / M4 去掉布尔拒绝 / M5 搜索引入 provenance / M6 署名新增参数 / M7 items 新增列 / M8 准入策略读取 provenance）。**如实记录两处过程缺陷**：首轮 M4 与 M7 显示「无牙齿」——M4 是因为字段类型 `AiProvenanceType | None` 已先拒绝布尔、掩盖了显式守卫，**已把断言改为要求错误消息含 boolean**，复测变红；M7 是**我的变异锚点打错了类**（`last_accessed_at` 在多个模型出现），改用 `__tablename__ = "items"` 作锚点后复测变红。**边界**：四张实体表里 `addons` **没有提交端点**，因此 schema 层校验只覆盖 games / assets / skills（addons 有列但无投稿入口）；同一批提交体里声明的五许可分面（`licenseCode` 等）**同样未被带进 `data`**，属既有缺口，本批未动；本机无 PostgreSQL，未实跑任何迁移或写入。**未改**：任何规格行、契约字段、表数、端点、错误码、枚举类型、MCP 工具或 RV；契约计数不变。

2026-12-16（**G-21 记 DONE + 登记 G-76**）：按所有者裁决 ①——**G-21 转为 `DONE`**：规格侧（v6.18 pin 更新、v6.19 收窄 G-63、G-64 修复、v6.43 更正前端框架行并新增权威来源 MUST）与校验器/回归侧（`scripts/check_lockfiles.py` 12 → 45 项、`tests/unit/test_spec_stack_table.py` 5 条、六组变异回测）均已落地，§0 图例的两个条件都满足。**同批更正三处过期表述**：①台账 G-21 summary 末句「Validators and tests for that MUST are a separate later batch, so this entry is not DONE」——门禁批已落地，改为如实记录该批已落地，并保留「此前状态注记记录的是门禁批之前」；②台账 `doesNotAmend` 的 `v6.1 §1.2` 前提——v6.1 早已不是现行正文；③登记册 2026-12-16 的「G-21's status is unchanged」注记——**按「带日期注记不改写」红线不直接改写**，改为追加闭合声明并在其中指明该注记描述的是门禁批之前的状态。**新增 G-76**（§4.16）：§1.2 门禁的「未覆盖行」检查只读「锁定版本」单元格；实测今天没有漏检（13 个声明行全部已路由，3 个未路由行两格皆无声明），但将来只在「说明」单元格声明版本的行不会被判为未路由。**② 的收紧口径（是否让该检查同时扫描「说明」单元格）另行再议，本批不做**——代价是说明里的散文版本号（`v2 API` / `2.0 风格` / 协议日期）会让未路由行变成「已声明」，可能产生假红。**未改**任何 §1.2 行、RV 文本、表数、端点、错误码、枚举类型、MCP 工具或 RV；契约计数不变。

2026-12-19（**登记 G-87**，所有者裁决 `OGB-DR-2026-12-19-01`）：**可信带条目进入公开目录后，「内部信任清单身份不得与公开身份重合」的回归不变式与新规则冲突**。
现状：`tests/unit/test_trust_pipeline.py::test_committed_review_is_internal_only_and_matches_script` 断言 `trust-list.json` 的 `public` / `approved` / `listed` / `written_to_public_catalog` 全为 `False`、每条 `source_url` 不得出现在 `site/catalog.json`，并调用 `invariants.assert_disjoint_from_published(ids, "internal trust list")`；`scripts/run_trust_pipeline.py --check` 是 34 门禁之一。**本批（规格与文档）不改这些断言**——按 `OGB-DR-2026-12-13-01` 第 5 节「两批不得合并」的要求，校验器与回归的新口径属独立批次，且必须同时给出「新口径」的回归测试，不得只删旧断言。
同时登记数据现实：样本库 7,306 条中约 1,349 条许可证不在 §16.2 白名单（GPL-3.0 736、GPL-2.0 104、AGPL 101、MPL 55、LGPL 41 等），不能用 `public_licence` basis；样例条目的 `facets.media` 为「认领时再确认各资源说明」、`font` 为 `undetermined`，按现行 `schema_valid` 门会直接失败；非 GitHub 来源（gitlab 109、kenney 52、opengameart 18 等）需另行判定取证路径；GitHub API 限额 5,000/小时，逐条重新取证必须分批。
状态：`PROPOSED / NOT APPLIED`（规格侧已由 2026-12-19 勘误采纳；校验器与回归侧未做）。

2026-12-19（**登记 G-88**，所有者裁决 R51：B 与 C 按「实现向规格对齐」做，A 如实报 blocked）：**实现缺口三项**——
① 许可门未分侧：`scripts/trust_public.py` 用 `flywheel_collect.DEFAULT_WHITELIST`（14 值）判所有分面，而该集合**恰好等于 §11.1 白名单表的素材列**（实测两集合相等），
于是代码分面被按素材侧判（`Unlicense` 与全部 copyleft 被误拒）、`OFL-1.1` 在代码与媒体分面被误收（§16.2 该行 `font_only`）；
② §16.2.1 受限表达式整串被拒（实测样本库 code 分面 29 条表达式、media 2 条，其中 `MIT OR Apache-2.0` 17 条）；
③ 已声明但不可收录的分面值会被根 LICENSE 推导**静默覆盖**。
**本批改为委托 `apps/api/app/core/licensing/policy_v61.py`**（28 行含 `applicable` 侧 + §16.2.1 语法），按分面所在侧判定，并规定「已声明即严判、只有不可判定才推导」；新增回归 `tests/unit/test_trust_licence_gate.py`。
**A) `data_freedom` = blocked**：§2.1 `data_freedom_type` 只有 `open` / `free` / `swappable` / `commercial` 四值且列 `NOT NULL`（`0001_baseline` 同）；
§11.1 明写「本例外明确不解决 `data_freedom` 判定——那需要读取仓库树与素材清单」；§16.3 第 2 条「未声明的分面按 unknown 处理，不得默认放行」。
样本库 7,306 条中只有 **558** 条取值在枚举内：`undetermined` **6,701**、`mixed` 26、`restricted` 11、`user-generated` 5、`excluded` 2、`engine-only` 2、`open-with-restricted-optional-tileset` 1。
**现行门只判「非空」，等于放行数据库枚举里根本不存在的值**——已在 `trust_public` 与 `build_site.approved_entries()` 两侧收紧为四值。
**未新增能力**：不读仓库树、不读素材清单、不推导 `data_freedom`；该能力需所有者另行裁决。
**两项未做、需裁决**：① 已上架 49 条中有 **2 条**（`pixel-ui-starter`、`ui-tone-pack`，均为 asset）的 `license_code` 为 `CC-BY-SA-4.0`，
按「代码分面按代码侧判」属不可收录；本批**不动线上 49 条**，仅登记；
② `OGB-DR-2026-12-19-02` 推导的前提「该 LICENSE 覆盖全仓」**从未被验证**，而样本库约 6,700 条 media 分面自述「根许可不自动闭合第三方素材」——推导是否仍成立需裁决。
**未改**：任何规格行（仅追加带日期注记）、契约字段、表数、端点、错误码、枚举类型、MCP 工具或 RV；契约计数不变。
状态：B 与 C 已落地（实现 + 回归）；A 为 `BLOCKED`；上述两项待所有者裁决。

2026-12-19（**G-88 两项待裁决的处置**，所有者裁决 R52；上文状态行记录的是裁决之前的状态，按红线不改写）：
① 已上架 2 条的 `license_code` 为 `CC-BY-SA-4.0`：**裁决为「移除脚本后再改」**——两个包的生成脚本已移除，`license_code` 改为 `not-applicable`，
详见 `docs/DECISION_2026-12-13-05.md` 第 7 节的带日期注记；
② 推导前提「该 LICENSE 覆盖全仓」未验证：**裁决为「维持现状，仅登记风险」**——推导口径不变，本条的风险记录继续有效，
即样本库约 6,700 条 media 分面自述「根许可不自动闭合第三方素材」，而推导仍按 `OGB-DR-2026-12-19-02` 执行。
同时 A 项由 `BLOCKED` 转为「已新增只读仓库树判定能力」（见 G-89），其残余缺口见 G-90。
**未改**：任何规格行、契约字段、表数、端点、错误码、枚举类型、MCP 工具或 RV；契约计数不变。

2026-12-19（**登记 G-89**，所有者裁决 R52）：新增「读仓库树与素材清单判定 `data_freedom`」的能力。
现状：R51 的 A 项为 `BLOCKED`——§11.1 核验读取例外明写不读仓库树与素材清单，因此 `data_freedom` 无来源；样本库 7,306 条只有 558 条取值在 §2.1 四值枚举内。
本批（规格与文档）：§11.1 追加带日期注记，放开**只读目录树 + 素材范围许可类文本文件**的读取，条件为只读、不下载二进制、不执行上游代码、不产生新条目、
必须记录可离线复算的证据、失败关闭、镜像黑名单优先、频率上限与禁止多 token 轮换、读取不是授权。**不改变** §2.1 的四值枚举。
实现与回归为独立批次，本批不含。
**未做**：非 GitHub 主机的目录树适配（GitLab / Codeberg / Gitea 一律按无法判定拒绝）；`data_freedom` 的语义映射仍以 §2.1 的四值定义为准，
实现只在证据充分时给出 `open`，`free` / `swappable` / `commercial` 描述的是白名单根许可不可能产生的限制，因此一律不给结论、只拒绝并附机器可读原因。
**未改**：任何规格行（仅追加带日期注记）、契约字段、表数、端点、错误码、枚举类型、MCP 工具或 RV；契约计数不变。
状态：规格侧已落地；实现与回归为独立批次。

2026-12-19（**登记 G-90**，R52 实现批实测发现）：§2.1 的 `data_freedom_type` 四个取值**无法表达「数据可自由再分发、但源数据不可用」**这一常见情形。
现状：`open` 要求「数据可自由再分发**且源数据可用**」；`free` 要求「数据免费但**不可**自由再分发」；`swappable` 要求「可用自由数据替换原数据」；`commercial` 要求「数据受商业限制」。
实测（50 条真实重取，2026-12-19）：此前唯一被 `data_freedom` 挡住的 4 条中，**3 条**的仓库树可读、根许可可覆盖数据，但**树内没有任何源数据格式文件**（只有 PNG / WAV 等成品），
因此既不是 `open` 也不是 `free` —— 按现行四值**无法收录**，尽管内容本身完全合规。第 4 条因目录树响应被网络截断（`IncompleteRead`）而失败关闭。
这不是实现缺陷，而是枚举语义缺口：需要所有者裁决（例如新增第五个取值，或重新解释 `open` 的「源数据可用」条件）。
本批**不擅自**新增枚举值、**不**放宽 `open` 的定义。
**未改**：任何规格行、枚举类型、枚举值、错误码、端点、MCP 工具或 RV；契约计数不变（枚举类型仍 26）。
状态：`BLOCKED`（需所有者裁决）。

2026-12-20（**登记 G-91**，R57 记账，本轮不动）：`scripts/flywheel_discover.py` 的「应用或站点版式」规则在 1053 条 grok 候选中拒掉 **589 条（55.9%）**，是全部拒因中最大的一项。
现状：规则命中根目录的 `css` / `index.html` / `package.json` / `.claude` 等信号即拒。1053 条候选中 27 条过门（2.56%），其余 1026 条里 589 条只卡在这一条规则。
问题：网页小游戏（HTML5）本身带 `index.html` 与 `package.json`，规则可能把「可玩网页游戏」与「应用 / 站点」混为一谈；`tree-grow-game` 即因 `css, index.html, package.json` 被拒。
本轮**不改规则**——放宽会直接影响公开面准入，属闸门变更，需所有者裁决并按两批流程走。
**未改**：任何规格行、契约字段、表数、端点、错误码、枚举类型、MCP 工具或 RV；契约计数不变。
状态：`PROPOSED / NOT APPLIED`。

2026-12-20（**G-91 实测分布与建议**，R60 追加；上文记录的是当日早些时候的状态，按红线不改写）：**只登记、不改规则**。
实测基础：两次交付（`86d3bca5748c` 与 `cf185ba87231`）合并后共 **1914 条**该规则拒因，去重后 **1325 个仓库**（589 条为两份交付间的重复）。
按信号类别（唯一仓库）：只有弱信号（`index.html` / `package.json` / `css` / `site`）**1102**（83.2%）；带静态站 / 托管配置（`mkdocs.yml` / `_config.yml` / `gemfile` / `vercel.json` / `netlify.toml` / `wrangler.jsonc` / `.nojekyll`）**209**（15.8%）；
**只有 AI / 开发配置**（`.claude` / `.codex` / `.cursor` / `.devcontainer`）**14**（1.1%）。信号频次（按行）：`index.html` 1539、`package.json` 1168、`.claude` 185、`css` 176、`.nojekyll` 116、`vercel.json` 80、`wrangler.jsonc` 56。
抽样分类（150 条，跨 1914 均匀抽样）：**149 条是游戏、0 条非游戏站点、0 条模糊、1 条读不到**。
边界：输入总体本来就是采集端按 games 归类的，因此「非游戏站点≈0」部分反映输入总体；但「规则是否在杀真游戏」的答案是明确的——是，且大规模杀的是网页游戏。
对照测量（把 `APP_SIGNALS` **在内存内置空**后跑其余全部门，120 条样本，跑完已还原并验证）：**20 条（16.7%）能过其余全部门**；
100 条仍被拒，其中 41 条卡 `data_freedom`（G-90）、37 条 README 第三方信号、7 条根许可不可收录、3 条库 / 插件信号。
按类别的解锁率：弱信号 13.9%（14/101）、带托管配置 **29.4%**（5/17）、仅 AI 配置 50%（1/2）。**带托管配置的解锁率反而更高**——网页游戏部署到 Vercel / Cloudflare Pages 本来就带这些文件。
外推：1325 个唯一仓库 × 16.7% ≈ **220 个**（按 1914 行算约 320）。
建议（**均未实施**）：① 删掉 `.claude` / `.codex` / `.cursor` / `.devcontainer` 四个信号——与「是不是站点 / 应用」无关，14 个仓库仅因它们被拒；
② `index.html` / `package.json` / `css` / 托管配置不应作为硬拒，把硬拒收窄到静态站生成器配置（`mkdocs.yml` / `docusaurus.config.js` / `gemfile` / `_config.yml`），其余落到 README 第三方、IP、库 / 插件、正向 game/asset 信号去判；
③ 最保守版：只保留生成器配置，并额外要求树内没有引擎工程文件（`project.godot` / `.uproject` / `.sln`）。
耦合：即便 G-91 全放开，样本里仍有 41/120 会卡在 G-90；两条一起解的产出远大于只解一条。
**未改**：任何规格行、契约字段、规则实现、表数、端点、错误码、枚举类型、MCP 工具或 RV；契约计数不变。
状态：仍为 `PROPOSED / NOT APPLIED`；改法等所有者口径。

2026-12-20（**G-90 与 G-91 的所有者裁决 R62**，本条为规格批）：**G-90 = 新增第五个枚举值 `open-no-source`**（数据可自由再分发但源数据不可用）；
**G-91 = 把「应用 / 站点版式」硬拒收窄到静态站生成器配置**（`mkdocs.yml` / `docusaurus.config.js` / `gemfile` / `_config.yml`），其余信号不再硬拒，落到 README 第三方、IP、库 / 插件、正向 game/asset 信号去判。
规格侧：§2.1 的 `CREATE TYPE data_freedom_type` 扩为五值；§2.4 补注记写明 `open-no-source` **不进入**「开源游戏」徽章取值集合；§16.3 的接口取值集合同步扩为五值。均按红线以带日期注记追加，不改写历史注记。
契约计数：**枚举类型数仍 26，枚举值 +1**；未新增表、列、错误码、端点、MCP 工具、权限项或 RV。
实现与回归为独立批次（`0001_baseline` 注册表、新迁移 `0020`、`app/db/enums.py`、`scripts/build_site.py`、`scripts/trust_public.py`、`scripts/trust_tree.py`、`scripts/flywheel_discover.py` 与回归），本批不含。
**仍未解**：G-90 的 B 类（树内无任何素材文件，55 条样本中 9 条）在五值下仍无值可填——本次只解 A 类；是否再加 `not-applicable` 需另行裁决。
状态：G-90 与 G-91 的规格侧已落地；实现与回归为独立批次。

2026-12-20（**登记 G-92 与 G-93**，R62 落地后的只读审查发现；**本条只登记，不改任何规则**）：

**G-92 —— 引擎工程文件未计入源数据**：`scripts/trust_tree.py` 的 `SOURCE_EXT` 只认创作工具工程格式
（`.blend` / `.xcf` / `.psd` / `.kra` / `.ai` / `.aseprite` / `.ase` / `.flp` / `.aup` / `.als` / `.rpp` / `.svg`），
不含引擎工程文件（`project.godot` / `.tscn` / `.tres` / `.gd` / `.unity` / `.prefab` / `.cs`）。
后果：仓库里**已含完整源码**的 Godot / Unity 工程会被判成 `open-no-source`（源数据不可用），**低估了实际状态**。
实测样本：`aicommands79-debug/kul-vadisi`（Godot 4，含 `project.godot` + 场景 + 脚本）、`mudassirboss/star-catcher`（Godot 4，含 `project.godot` + 场景 + 脚本 + 音效）均属此类。
这是 R62 新增第五个取值后**引入的误判风险**——旧规则下它们是「无法判定」，不会产生错误标签。
**未改**：`SOURCE_EXT`、任何规格行、契约字段。是否把引擎工程文件计入源数据需所有者裁决。

**G-93 —— make.fun 悬赏批量产出仓库**：R62 之后，**9 个仓库会通过全部门**（旧规则下它们**只卡在** `data_freedom`，新规则给 `open-no-source` 后不再拒）。
共同特征：homepage 全部指向 `https://make.fun/bounty/best-card-game-20261218-0000`；topics 含 `makefun`，其中 3 条含 `ai-agents` 与 `bounties`；
结构一致（`.makefun/owner.json`、`vendor/makefun-game.ts`、`main.ts`、`serve.ts`、`shots.json`、`screenshots/1..4-*.jpg`）；全部建于 2026-12-18 同日；0 star / 0 fork。
判断：**高度疑似 AI 代理生成的悬赏参赛作品**，而非有机项目。许可（MIT）与内容（确为卡牌游戏）本身合规。
**风险**：列入公开目录会使目录性质失真；且 `aiProvenance` 按规格**只能由提交者声明、系统不得推断**，因此只能记 `undetermined`，等于**低报**一个很强的 AI 生成信号。
**未改**：任何规则、任何条目；**这 9 条不在任何 apply 清单里**。是否收录需所有者裁决。

**未改**：任何规格行、契约字段、规则实现、表数、端点、错误码、枚举类型、MCP 工具或 RV；契约计数不变。
状态：G-92 与 G-93 均为 `PROPOSED / NOT APPLIED`，等所有者口径。

2026-12-20（**G-92 落地 + G-90 B 类口径更正**，所有者裁决 R66）：

**G-92 已采纳**：`scripts/trust_tree.py` 的源数据扩展名增列引擎创作的场景 / 资源格式（`.tscn` / `.tres` / `.unity` / `.prefab`）；
纯代码（`.gd` / `.cs`）与工程配置（`project.godot`）**故意不计入**——它们无法证明二进制素材是否有源数据，计入会过度主张。
实测：两个 Godot 工程（`kul-vadisi`、`star-catcher`）由 `open-no-source` 修正为 `open`（依据各自的 `.tscn` 场景文件）。

**G-90 B 类：口径更正（实测结论与原判断相反）**。所有者裁决为「先扩素材检测再测」；实测后：
- **宽口径**（任意目录认数据文件）会误判：把 `.github/workflows/godot-tests.yml`（CI）、`docker-compose.yml`、`db/password.txt`（疑似凭据文件）、`export_presets.cfg` 当成游戏数据，**3 个仓库仅凭一个 CI / 配置文件就翻案**；
- **路径受限口径**（数据文件必须位于 `data/` 类目录下）干净：只认 `game/data/*.json`、`data/opponents/*.json`、`data/story/chapter1.json` 等真实游戏数据；两个仓库由「无素材文件」变为 `open`；
- 因此**只采用路径受限口径**：`DATA_EXT` + `DATA_DIRS` + `CONFIG_BASENAMES` 三者同时生效；
- **B 类多数不是检测漏了**：`ldgame58` 仅 2 个文件、`time_thief` 3 个、`pirategamebrowser` 3 个、`dork` 5 个——是近乎空的仓库，「无素材文件」拒掉它们是正确的，**不需要 `not-applicable` 枚举值**。

**未改**：任何规格行、契约字段、枚举类型或枚举值、表数、端点、错误码、MCP 工具、权限项或 RV；契约计数不变。
状态：G-92 `DONE`（实现 + 4 条回归 + 34 门禁全绿）；G-90 B 类按路径受限口径收窄，**不新增枚举值**；G-93 仍为「暂不收录、暂不新增规则」。

2026-12-20（**G-90 B 类表述更正**，紧接上一条；上一条按红线不改写，本条为追加更正）：上一条写「B 类**多数**不是检测漏了」，这个措辞**过强**。
按路径受限口径重测 10 个 B 类样本后的准确分布是：**2 个**变为 `open`（`mohalla`、`battleboard-game`，依据 `game/data/*.json` 与 `data/opponents/*.json` 等真实游戏数据）、
**1 个**被素材范围许可文件挡下（`mafiasource`）、**7 个**仍是「无素材文件」。
这 7 个当中，**4 个确实近乎空仓库**（`ldgame58` 2 个文件、`time_thief` 3 个、`pirategamebrowser` 3 个、`dork` 5 个）——拒掉是对的；
**另外 3 个不是空仓库**（`walking-house` 75 个文件、`text-game2` 45 个、`space-colony` 15 个），它们的数据若存在也不在可识别的位置，**仍可能是检测盲区**。
因此「不需要 `not-applicable` 枚举值」的结论**只对那 4 个空仓库成立**；对另外 3 个，本轮**不下结论**，留作后续核实。
**未改**：任何规则、规格行、契约字段、枚举类型或枚举值；契约计数不变。

2026-12-22（**登记 G-94 与 G-95**，R96 对 opengame.io/gui 的只读研究后自查发现；**本条只登记，不改任何规则、规格行或契约字段**）：

**G-94 —— MCP 搜索过滤：规格 §7.3 的参数文本与两条后端的实测行为分歧**

规格 §7.3 的 `ogb_search_skills` 基准 inputSchema 写明 `engine`「逗号分隔，须为 engine_type 成员」、`license`「逗号分隔 SPDX ID」、`tags`「逗号分隔，AND 语义」，并把 `sort` 的 enum 固定为 `relevance|newest|oldest|downloads|name`。2026-12-22 实测，两条后端都不满足其中一部分：

- **local**（用 `docs/catalog.json` 的 867 条实跑 `apps/mcp/local_backend.py` 的 `_matches()`）：`engine` 与 `license` 按整串比对，逗号串永不命中；`tags` 才是逗号切分 + AND。
- **http**（用最小 FastAPI 应用复现 `apps/api/app/api/v1/search.py` 的端点签名，**未连数据库**）：`engine` 单值精确匹配，逗号串不命中；`tags` 的端点签名是 `list[str]`，`tags=a,b` 到达时是 `["a,b"]`（不切分），SQL 路径用 `overlap`（任一命中即 OR）；`license` 由 `parse_license_values` 切分并 OR，是唯一两条后端语义不同的参数。
- `GET /search/games` 的签名里没有 `kind` / `platform`，`GET /search/assets` 的签名里没有 `engine`：未知查询参数实测返回 200 并被静默忽略。
- `sort`：local 只有 `name` 会真正改变顺序（`publishedAt` / `downloadCount` 不在公开投影里，newest / oldest / downloads 等于不排序）；http 侧 games 无 q 时支持 newest / downloads / name 而 `oldest` 退化为最新在前，assets 与 skills 端点完全忽略 sort，games 带 q 时走 Meilisearch 而其 `sortableAttributes` 不含 oldest / downloads / name。
- 公开目录 867 条里 `engine` / `tags` / `kind` / `platform` / `platforms` / `assetType` / `format` / `category` / `testStatus` **全部为 0 条**；只有 `license_code` / `license_media` / `license_font` 是 867/867。

本轮处置：只改 `apps/mcp/tools/catalog.py` 的 `description` 字符串，如实标注两条后端各自的行为（零契约变更；`machine/contracts/mcp-tools.json` 只导出 7 个工具名，不含描述）。**副作用**：工具描述现在与 §7.3 的描述文本不一致，这正是登记本条的原因。

**未决**：规格文本与实现谁向谁对齐（方向 A：改实现以支持逗号多值与 AND；方向 B：改 §7.3 文本）；`sort` 的 5 个 enum 值在两条后端各自的可支持性；以及「本地后端对无法兑现的 `sort` 显式报错」是否可采纳——它会让 §7.3 固定的 enum 中的合法值返回错误，属行为变更，按本仓库规则须先改规格，故**本轮未实现**。

**G-95 —— 参数未生效的结构化回传（`not_understood` / `did_you_mean` / `hint` 等价物）提案**

G-94 的七处失败模式都是**静默**的：参数被忽略或整串不匹配时，调用方拿到的是一个看起来正常的结果。外部参考（opengame.io/gui，2026-12-22 实测）给出另一种做法：`type=hudz` 返回 `not_understood: ["type \"hudz\""]` + `did_you_mean: {"type \"hudz\"": "hud"}` + 一句可执行的 `hint`（指向 `/v1/types` 或 `list_types`），**同时仍返回未过滤的全量并说明剔除了什么**；未知参数则把全部合法参数名列出。其 README 的原话是「so a typo never reads as everything」。

提案方向：三个搜索工具在参数未生效时回传结构化说明，而不是静默。**需要裁决**：是否新增 §7.2 / §7.3 的回传字段（**契约变更**）；复用现有错误码还是新增（现有 78 个错误码不变）；回传时是否仍返回结果。

**未改**：任何规格行、契约字段、规则实现、枚举类型或枚举值、错误码、端点、MCP 工具名与数量、表数、RV；本轮未实现任何回传；契约计数不变。
状态：G-94 与 G-95 均为 `PROPOSED / NOT APPLIED`，等所有者口径。

2026-12-22（**登记 G-96 … G-102**，R99 裁决「先修实测发现的崩溃」；依据 WP-01 的端到端实测，
见 `internal/G94-MEASURED-2026-12-22.md`；**本条只登记，不改任何规则、规格行或契约字段**）：

**G-96 —— `tags` 过滤在四个搜索端点全部 500**

`GET /search/{games,assets,skills,addons}?tags=…` 一律 **500 / 5001**（单值、逗号串、重复参数都一样）。
真实异常：`AttributeError: Neither 'InstrumentedAttribute' object nor 'Comparator' object associated with
Game.tags has an attribute 'overlap'`（`apps/api/app/api/v1/search.py:84`）。
根因：`app/models/entities.py:13` 从 `sqlalchemy` 导入的是**通用** `ARRAY`，其 `Comparator` **没有**
`overlap`（实测 `hasattr(sqlalchemy.ARRAY.Comparator, 'overlap') is False`，而
`sqlalchemy.dialects.postgresql.ARRAY.Comparator` 为 `True`）。
影响：匿名可触发，四个端点全中。

**G-97 —— `engine` 任何非枚举成员都 500（含大写）**

`sqlalchemy.exc.StatementError: (builtins.LookupError) 'GODOT' is not among the defined enum values.
Enum name: engine_type`。`engine` 列是 `pg_enum(EngineType)`，SQLAlchemy 在 Python 侧校验，异常未捕获。
`games` / `skills` / `addons` 三个端点都会；只有精确小写枚举成员返回 200。
§7.3 写「逗号分隔」，而逗号串必然触发它。

**G-98 —— `GET /search/all` 无 q 也 500**

`search.py:85` 的 `order` 字典是**立即求值**的，`model.download_count` 对 `Skill` / `Addon` 不存在，
因此 `/search/all`（对 games/assets/skills 循环调用 `_search`）**必然 500**，与 `sort` 取值无关。
注：`_card` 对同一问题用了 `getattr(item, "download_count", None)` 兜底并写了注释，`order` 里没有。

**G-99 —— Meilisearch 索引从未创建，且两份索引配置互相矛盾、且都不符合 §2.16**

- 实测：`games` 任何非空 `q` → **503 / 5021**，`details={"reason":"unavailable","http":404}`；
  直接查 Meilisearch 得 `indexes: []`、`total: 0`。
- `scripts/init_meili.py` **存在**（stdlib 写的初始化脚本），但这套 dev 栈从未运行过它；
  `app/services/search_index.ensure_indexes()` **全仓无调用点**（`docs/审计报告_2026-11-28_复核.md` 的 P1-7 已预警）。
- **两份配置互相矛盾**：`init_meili.py` 的 `sortableAttributes` 是 `createdAt / downloads / name`
  （这三个字段在 `public_doc()` 写出的文档里**都不存在**），`filterableAttributes` 用 `licenseSpdx` 且
  **缺 `licenseCode`**——而 `search()` 正是按 `licenseCode` 过滤；`ensure_indexes()` 用的是另一套。
- **两者都不符合 §2.16**：规格要求四个索引（含 `addons`），而两处都只有三个；
  §2.16 的可过滤字段含 `licenseMedia` / `licenseFont` / `dataFreedom` / `kind` / `platforms` / `addonKind`，
  两处都缺；`ensure_indexes()` 还多出规格已废弃的 `licenseSpdx`。
- 因此「跑一下初始化脚本」**不是**本条的修复：按现状跑 `init_meili.py` 会建出 `search()` 用不了的索引。

**G-100 —— `games` 的 `cursor` 被接受但从未使用**

`?cursor=notbase64` → **200**（不校验也不生效）。`search_games` 声明了 `cursor` 形参，
但调用 `_search(...)` 时没有传；`search_assets` / `search_skills` 则各自调用 `_cursor_page(cursor)`。
即 games 的游标分页**静默退化为第 1 页**。

**G-101 —— `sort` / `q` 入参缺校验，部署签名与 §3.2 示例不一致**

§3.2 的示例签名写 `sort: Annotated[str, Query(pattern="^(relevance|newest|oldest|downloads|name)$")]`
与 `q` 1–200 字符；部署签名里 `sort` 是裸 `string`（无 enum 无 pattern，`?sort=bogus` → **200**），
`q` 无 `maxLength`（201 字符未被 422 拒绝）。§3.2 参数表同样写明 `q` 1–200 与 `sort` 五值。

**G-102 —— Meilisearch 路径的 `sort` 映射对 `oldest` / `downloads` / `name` 都不正确**

`search_index.search()` 的映射是
`body["sort"] = [f"{'publishedAt' if sort == 'newest' else sort}:desc"]`：
`oldest` → `oldest:desc`（字段不存在，且方向应为 asc）、`downloads` → `downloads:desc`
（§2.16 的排序字段是 `downloadCount`）、`name` → `name:desc`（§2.16 的可排序字段里没有 `name`，
且方向应为 asc）。只有 `newest` 映射正确。**与 G-99 独立**：即使索引按 §2.16 建好，这三个值仍会失败。

**未改**：任何规格行、契约字段、规则实现、枚举类型或枚举值、错误码、端点、MCP 工具名与数量、表数、RV；
本轮未实现任何修复；契约计数不变。
状态：G-96 … G-102 均为 `PROPOSED / NOT APPLIED`，修复批次待批准。

2026-12-22（**G-94 关闭 + 登记 G-103**，所有者裁决 R102 选方向 A「改实现向 §7.3 / §3.2」；
**本条只追加，不改写任何既有行**）：

**G-94 转为 `DONE`**（按本登记册 §0 状态图例）。规格文本未改——§7.3 / §3.2 本来就写明
`engine` 逗号分隔、`license` 逗号分隔 OR、`tags` 逗号分隔 AND 语义，是实现没有兑现。

本批按方向 A 改实现：

- `engine`：逗号多值逐值按 `engine_type` 校验（任一非法 → `2004 INVALID_ENUM_VALUE`），
  SQL 用 `IN`（命中任一），Meilisearch 用 `engine IN [...]`；三个声明了该参数的端点一致。
- `license`：两条后端都切分，OR；HTTP 侧仍按 §16.2 校验每个值（非法 → `2003`）。
- `tags`：HTTP 侧把 `tags=a,b` 再切一次并用 `@>`（**全部命中**，此前是 `&&` 任一命中）；
  本地后端本来就是 AND。
- Meilisearch 过滤值统一加引号并转义（此前 `tags = {t}` 未加引号，含空格或逗号的值会直接 400）。
- MCP 工具描述同步改写：`d9afd6c` 写的「只接受单值 / 逗号串不命中」在方向 A 之后已不成立。

**未改**：任何规格行、契约字段、枚举类型或枚举值、错误码、端点、MCP 工具名与数量、表数、RV；
契约计数不变。

**两项残余，不折叠进本条**：

1. **engine 的多值组合语义是规格空白**。§3.2 只写「逗号分隔多值，须为 `engine_type` 成员」，
   **没有写 AND 还是 OR**；本批按 `IN`（OR）实现。这是对规格空白的填补，是否补一条带日期勘误由所有者决定。
2. **`kind` / `platform` 仍未实现**，另登记为 G-103。

**G-103 —— §7.3 与 §3.2 对 games 的 `kind` / `platform` 不一致**

§7.3 的注记写 `ogb_search_games` 的差异字段是 `kind`、`platform`、`license`；
§3.2 的 games 端点参数表只列 `q` / `engine` / `license` / `osi_only` / `tags` / `sort` /
`cursor` / `page` / `perPage`，**没有** `kind` 与 `platform`；部署签名同样没有。
现状：MCP 工具声明了这两个参数，本地后端实现了它们（公开目录无该字段 → 空结果），
HTTP 端点把它们当作未知查询参数静默忽略。

方向 A 没有动它们：给 HTTP 端点加这两个参数会**超出 §3.2 自己的表**，改 §7.3 的注记则是规格变更。
两条路都需要所有者裁决。

**未改**：任何规格行、契约字段、规则实现、枚举类型或枚举值、错误码、端点、MCP 工具或 RV；契约计数不变。
状态：G-94 `DONE`；G-103 为 `PROPOSED / NOT APPLIED`。


2026-12-22（**G-103 表述更正**，紧接 G-94 关闭那条；按红线不改写，本条为追加更正）：
上一条把分歧写成「§3.2 的 games 端点参数表只列 q / engine / license / osi_only / tags / sort / cursor /
page / perPage，没有 kind 与 platform」。**实测更正**：参数表在 **§3.3**（不是 §3.2），而且 §3.3
**列了 `platform`（仅 games）**，只有 `kind` 没有列。分歧的准确形状因此是两条：

- `platform`：§3.3 写明「仅 games」，但 `GET /search/games` 的签名与部署签名都没有它 → **实现缺口**
  （方向 A「改实现向规格」的口径下应补实现）。
- `kind`：§7.3 的注记把 `kind` 列为 games 的差异字段，而 §3.3 的参数表没有它 → **规格内部不一致**。

两条都需要所有者裁决，不再合并为同一条结论。

**未改**：任何规格行、契约字段、规则实现、枚举类型或枚举值、错误码、端点、MCP 工具或 RV；契约计数不变。


2026-12-22（**G-103 规格侧裁决与落地**，R112；本条只追加，不改写任何既有行）：

所有者裁决：**规格侧两条都补齐**（不补端点实现）。落地内容：

- §3.3 参数表新增 `kind` 一行（仅 games），并把 `platform` 一行改为「仅 games；**【预留】端点未实现**」，
  两行都指向本节新增的 2026-12-22 注记。
- §3.3 新增 2026-12-22 状态注记：两个参数在 `GET /api/v1/search/games` 上**均未实现**，端点签名与部署签名
  都不接受；请求携带时进入 `meta.notUnderstood`（`reason = unknown_parameter`），**不参与过滤**；
  §7.3 的 `ogb_search_games` 声明这两个字段，其本地后端已实现（本地目录无该字段时产出 `field_not_in_catalog`）。
- §7.3 在既有「注意」块之后追加 2026-12-22 状态注记（不改写该块，也不改任何冻结块）。

**已核实**（本批实读代码，未实跑任何端点）：`apps/api/app/api/v1/search.py` 的 `_DECLARED_PARAMS["games"]` 为
`q / engine / license / osi_only / tags / sort / cursor / page / perPage`，**不含** `kind` 与 `platform`；
`apps/mcp/local_backend.py` 的 `_matches` 直接映射 `kind` / `platform`，`_missing_field_notes` 对两者产出
`field_not_in_catalog`。

**未关闭**：端点实现缺口仍在——`kind` / `platform` 在 HTTP 端点上没有实现，本条**不**把 G-103 记为 `DONE`；
G-103 保持 `PROPOSED / NOT APPLIED`（实现侧），规格内部不一致这一半已消除。

**未改**：任何契约字段、规则实现、枚举类型或枚举值、错误码、端点、MCP 工具名与数量、表数、RV；不做迁移；
契约计数不变（41 表 / 67 端点 / 78 错误码 / 26 枚举类型 / 7 MCP 工具 / 166 RV）。

**本批新增观察（未登记为缺口，待裁决）**：§3.3 的参数表**没有 `cursor` 一行**，但五个搜索端点的
`_DECLARED_PARAMS` 都接受 `cursor`（F-4 修复后 games 也实际使用它）。这是与 G-103 同类的
「端点接受而 §3.3 参数表未列」分歧；本批**未**改写 §3.3 的 `cursor` 状况，是否登记为新缺口由所有者决定。


2026-12-22（**WP-10 落地：第 8 个 MCP 工具 `ogb_list_types`，规格书升版 v6.47**；本条只追加，不改写任何既有行）：

所有者裁决（R113/R114）：**升版到 v6.47**；**计数仅来自本地后端**的公开目录投影，**不新增 HTTP 端点**；
工具名 `ogb_list_types`，可零参调用。落地内容：

- 规格：新增 `OpenGameBase技术规格书_v6.47_公开版.md`（§7.1 第 8 行、§7.3 的 inputSchema / outputSchema 与六条契约 MUST、
  RV-7.1 计数 7 → 8）；v6.46 加历史版本注记，正文未改写；`scripts/build_agent_layer.py` 的 `SPEC_VERSION` 升为 `6.47`。
- 实现：`apps/mcp/local_backend.py` 的 `list_types()` 与 `apps/mcp/tools/catalog.py` 的工具注册；
  不调用 `api`、不写使用审计账本与本地 receipts。
- 计数断言 7→8：`tools/check_alignment.py`、`scripts/check_agent_layer.py`、`scripts/build_agent_layer.py`、
  `scripts/benchmark_local_mcp*.py`、`scripts/verify_agent_infrastructure.py`、`scripts/smoke_mcp_stdio.py`、
  `tests/unit/test_benchmark_local_mcp.py`、`tests/unit/test_mcp_local_and_config.py`。
- 守卫更新：`tests/unit/test_not_understood.py` 不再禁止 hint 出现 `ogb_list_types`（该工具已存在），
  `/v1/types` 端点仍不存在，继续禁止。

**实测**（本批实跑）：本地公开目录 867 条；`license` 字段 867/867 携带，28 个 §16.2 合法取值，
`unlistedValues` 命中 `not-applicable`（2 条）；其余八个过滤字段 `inCatalog = false`。

**未改**：任何表、列、枚举类型、枚举值、错误码、端点、权限项或 RV；端点仍为 67；RV 总数仍为 166。
契约计数 41 表 / 67 端点 / 78 错误码 / 26 枚举类型 / **8 MCP 工具** / 166 RV。

**残余**：站点社交卡的光栅 PNG 仍显示 v6.46（本批只改了矢量 SVG）；§3.3 参数表缺 `cursor` 一行的观察仍未裁决。


2026-12-22（**S5 自托管固化**，本条只追加，不改写任何既有行）：

本条记录一处**规格与实现的分歧及其处置**：

- 现行规格 v6.47 的两处 compose 片段（CI services 片段与部署片段）仍写 `image: minio/minio:latest`；
  按项目 2026-12-17 自托管实跑记录，该镜像已从 Docker Hub 下架、上游归档，`docker pull` 返回 pull access denied。
- 参考实现 `deploy/docker-compose.yml` 已改用 `pgsty/silo:latest`（同一 S3 API 与同一 `/minio/health/live` 探针）。
- 处置：**不改写规格片段**（历史文本），在两处各追加一条 2026-12-22 带日期注记说明替代关系；
  `docs/ENGINEERING_STATUS.md` 追加同日运维注记。
- `ogbctl selfhost up` 成功后自动执行 `alembic upgrade head`（幂等），`_doctor` 以 UTF-8 解码 docker 输出；
  两者此前已在实现中，本批补上回归测试 `tests/unit/test_selfhost_cli.py`（5 项）。

**未改**：任何契约字段、表、列、枚举类型或枚举值、错误码、端点、MCP 工具、权限项或 RV；契约计数不变。
