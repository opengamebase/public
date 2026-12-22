<div align="center">

# OpenGameBase

**The Infrastructure for Open Game Development.**

A planned, specification-first catalog for games, art assets, and agent-ready Skills — intended to be author-submitted, license-checked, content-addressed, and signed. The public catalog contains 867 entries: 8 project-owned entries authorised by the project owner, and 859 third-party entries listed under the public-licence basis of specification §11.1.

[![Spec v6.47](https://img.shields.io/badge/spec-v6.47-0B6E4F?style=flat-square)](OpenGameBase%E6%8A%80%E6%9C%AF%E8%A7%84%E6%A0%BC%E4%B9%A6_v6.47_%E5%85%AC%E5%BC%80%E7%89%88.md)
[![Status: pre-alpha](https://img.shields.io/badge/status-pre--alpha-9A6512?style=flat-square)](#status--roadmap)
[![Contract 8/8 aligned](https://img.shields.io/badge/contract-8%2F8%20aligned-0B6E4F?style=flat-square)](tools/alignment_report.json)
[![Code: MIT](https://img.shields.io/badge/code-MIT-blue?style=flat-square)](LICENSE)
[![Docs: CC BY-SA 4.0](https://img.shields.io/badge/docs-CC%20BY--SA%204.0-blue?style=flat-square)](docs/LICENSE-DOCS)

**[English](README.md)** · [简体中文](README.zh-CN.md) · [Website](https://opengamebase.com/) · [Start here](https://opengamebase.com/start.html)

</div>

---

> **Status, plainly:** OpenGameBase is **pre-alpha**. The specification is complete and the codebase is statically aligned to it, but the full service has **not** been started end-to-end on real infrastructure. There is no hosted catalog, no public API, no beta and no live catalog service. The public catalog size is **867**: 8 project-owned entries authorised by the project owner, plus 859 third-party entries listed under the public-licence basis of specification §11.1, and discovery candidates are not listed. There is no public MCP service; the eight frozen tools have a real, locally tested stdio implementation, not a hosted endpoint. The public site at **[opengamebase.com](https://opengamebase.com/)** is a static introduction with an honest evidence surface, not a running catalog. Local tool availability and test evidence are scoped explicitly; neither is a public-service availability claim. See [Status & roadmap](#status--roadmap).

OpenGameBase is **open at the core and engineered to a commercial standard**: one public specification, machine-checked contracts, portable data and open licenses. It is built so studios, tool authors, researchers and future operators can adopt, fork or self-host it without asking permission — and without lock-in.

**Start here:** review the [machine-readable contract entry point](machine/contract-manifest.json) and verify its hashes, run the [offline checks](#what-you-can-do-today), then follow the [specification-first contribution path](CONTRIBUTING.md). For the exact boundary between static evidence and runtime readiness, read [Engineering status](docs/ENGINEERING_STATUS.md).

**Submit a resource:** the public catalog is metadata only and there is no hosted submission service. Open a [submission request](https://github.com/opengamebase/public/issues/new?template=submission_request.yml); listing is not guaranteed and no review time is promised.

## Why this exists

Game development runs on other people's work, but the ecosystem has a **trust problem, not a scarcity problem**:

- **Licenses hide in the fine print.** A missing `LICENSE` or an ambiguous "free for learning" note turns downstream reuse into a legal guess.
- **Files change silently.** Without a content hash bound to the download URL, yesterday's verified artifact and today's artifact are not the same object — and nobody can tell after the fact.
- **Agents have no reliable signal.** Scraped HTML and self-reported test results give an AI agent no trustworthy way to distinguish a safe artifact from a trap.

Most catalogs optimise for volume. OpenGameBase optimises for **what you can prove**. Provenance is a property of the file — a signed, offline-verifiable record — not a promise from a platform.

## What the specification defines

Every capability below is defined in [specification v6.47](OpenGameBase%E6%8A%80%E6%9C%AF%E8%A7%84%E6%A0%BC%E4%B9%A6_v6.47_%E5%85%AC%E5%BC%80%E7%89%88.md) **before** it is implemented. That document is the single source of truth.

| Capability | What the contract guarantees | Reference |
|---|---|---|
| **One catalog, three entry types** | Games with source, art assets and agent-ready Skills share one projection, index and provenance model | §16, §3.2 |
| **License-clear by construction** | An SPDX whitelist enforced at submission; `NC` / `ND`, SSPL, Commons Clause and missing `LICENSE` are rejected | §12.2 |
| **Provenance as a file format** | Signed authorship statements, SHA-256 content hashes and external RFC 3161 timestamps bound to the artifact | §19, §21 |
| **Tested, not self-reported** | Skills run in a network-off, read-only, non-root sandbox; the server re-runs tests; a missing test command never passes quietly | §8, RV-8.4 |
| **An API agents can trust** | 8 stateless MCP tools with typed JSON Schemas and explicit failure semantics (errors never masquerade as empty success) | §7 |
| **Portable by design** | Signed `ogb-archive v1` export, `ogbctl`, self-hosting and `instanceRole=mirror` are first-class | §20, §22 |
| **Read-only analytics** | The analytical store is separate, read-only and admin-gated; business routes never write back into it | §27, RV-27.11 |

## By the numbers

These are machine-verified contract counts, not marketing estimates. They come from the read-only validators in `tools/` and `scripts/`.

| Contract | Specification | Code | Result |
|---|---|---|---|
| Error codes (§6.2) | 78 | 78 | **Exact match**, zero drift · 134 in-bounds references |
| REST endpoints (§3.2) | 67 | 67 | **67/67**, missing 0 / extra 0 |
| MCP tools (§7.1) | 8 | 8 | **8/8**, all with input/output schemas |
| Protocol assertions (§7.0) | — | — | **17/17** · MCP `2026-07-28` |
| Analytics boundary | — | — | **9/9** · zero L1 violations |
| Database schema | v6.47: 40 PG tables + the first-class `addons` table (41 listed), 1 partition; plus 2 registered L2 extensions `source_probes`, `agent_grants` | 41 listed + 2 registered L2 | **aligned** (spec 41, migrations 43, unregistered extra 0) |
| Enum parity | 26 PG enum names | 26 Python `StrEnum` classes | **26/26** · 42 mapped columns · 10/10 ORM checks |
| Third-party audit regressions | — | — | **12/12** locked |
| Contract-layer checks | — | — | `python tools/verify_spec.py` and `python scripts/check_agent_layer.py --snapshot` report from the actual run |

The eight-section result is recorded in the committed `tools/alignment_report.json`; the strict run itself lives in the engineering mother copy (registered L2 extensions are counted separately and are not unregistered extra tables). **Read this precisely:** this is a *static contract result*. It does not start Docker / PostgreSQL / Redis / Meilisearch or prove the complete service end-to-end. The current engineering environment has some backend dependencies and a verified local MCP stdio path, but the full service has not passed runtime acceptance; static alignment does not mean it boots or is hosted.

## Architecture

```mermaid
flowchart LR
    A[Author submission] --> B[SPDX license gate]
    B --> C[Network-off sandbox]
    C --> D[Signed provenance]
    D --> E[(PostgreSQL catalog)]
    E --> F[REST / Web]
    E --> G[Meilisearch]
    E --> H[MCP · 7 tools]
    E --> I[S3-compatible storage]
    E -. events .-> J[Event bus]
    J --> K[ETL]
    K --> L[(DuckDB · read-only · admin only)]
```

Submission is gated, verified and signed before publication. The analytical path is deliberately separate and read-only, in line with RV-27.11.

## Engineered like a product, verified like a contract

A commercial-grade project should be able to show its work. This one does:

- **One authoritative specification.** Code that disagrees with it is changed, not excused.
- **Machine-checked diffs.** The committed `tools/alignment_report.json` records eight independent sections compared in strict mode; the comparison tool lives in the engineering mother copy.
- **No false green.** A validator that parses nothing, or runs without its dependencies, must fail explicitly. Two such false-green defects have already been found and fixed — this is a written project rule, not a slogan.
- **No fake data.** Signed URLs come from real S3 presigning; missing configuration raises `STORAGE_ERROR`. The ETL returns `0` for an empty source table and never writes placeholder metrics.
- **History is preserved.** Older audit reports are kept verbatim with a status note, so stale numbers are never mistaken for the current state.
- **Every batch is independently verifiable.** Specification corrections and validator corrections are committed separately, never by loosening a check to erase a diff.

Full detail, commands and known limitations: **[Engineering status](docs/ENGINEERING_STATUS.md)** (maintained in Chinese).

## Open by design

| Design constraint | Where it is defined |
|---|---|
| One public specification is the single source of truth; eight independent contract diffs are machine-checked in strict mode | v6.47, `tools/alignment_report.json` |
| MIT for code, CC BY-SA 4.0 for documentation; no obfuscation, anti-scraping or hidden interfaces | `LICENSE`, `docs/LICENSE-DOCS` |
| Fork, mirror and self-host are first-class; signed `ogb-archive` export, `ogbctl` CLI and mirror semantics are in the contract | §20, §22 |
| No vendor lock-in: a versioned, signed export keeps the catalog and any derived instance portable | §20, §22 |
| Within the scope of v6.47: no checkout, billing or recurring-charge implementation, no paid placement or sponsored ranking, no paywall on core access; limits apply only to abuse quotas and sandbox compute | §1 note 8, §17.6, §18.9, §21.7 |
| The specification, the reference implementation and open content stay **permanently open source** under MIT / CC BY-SA 4.0 — forkable, self-hostable and exportable regardless of any future service. The reference implementation is not part of this repository | §1 note 11, `LICENSE`, `docs/LICENSE-DOCS` |
| No promotion of unimplemented capabilities — publish status instead of promises | §17.6, V3-21 |

> **Scope note.** The constraints above describe **specification v6.47**. They are engineering scope, not a declaration of the project's long-term direction, and equally not a "never commercial" promise. Any change belongs in a formal, public specification revision. What v6.47 does commit to is the open core: the published specification and open content stay permanently open source.

> **Publication scope (adopted; carried out 2026-12-13).** On 2026-11-29 the owner recorded decision `OGB-DR-2026-11-29-01`: a contracts-first publication boundary. That decision was carried out on 2026-12-13 by publishing the generated Tier A snapshot as `opengamebase/public`; the engineering mother copy stays private. The conflict between that decision and the prior v6.1 reading notes was resolved by adopting v6.2 on 2026-12-05 (see reading notes 10–11 of the v6.2 body); the specification is now v6.4 (adopted 2026-12-13). We do not describe the decision as having been in force before 2026-12-13. See [`docs/RELEASE_SCOPE_ERRATUM.md`](docs/RELEASE_SCOPE_ERRATUM.md).
>
> **Status note (2026-12-15).** The specification advanced to v6.5 on 2026-12-15 (see [`docs/SPEC_ERRATUM_2026-12-15.md`](docs/SPEC_ERRATUM_2026-12-15.md)); the sentence above records the state as of 2026-12-13 and is not rewritten.
>
> **Status note (2026-12-15, later).** The specification advanced from v6.5 to v6.23 on 2026-12-15 through errata 02–19; the note above records the state as of 2026-12-15 and is not rewritten. The live version references in this file were moved to v6.23 in the same batch, and the stale `158 regression verification points` figure was corrected to 166.
> **Status note (2026-12-15, v6.24).** The specification advanced to v6.24 on 2026-12-15 through erratum 20: §28.5's API contract now follows the §3.2 endpoint overview and the implementation, unimplemented endpoints are marked 【预留】, and two claim endpoints were added (60 → 62). The note above records the earlier state of the same day and is not rewritten.
> **Status note (2026-12-15, v6.25).** The specification advanced to v6.25 on 2026-12-15 through erratum 21: the public wall reads `showcase_cases`, case detail and the curation desk are implemented rows (62 → 65), §4.3 gains the admin-only `showcase:curate`, and withdrawal or dispute unpublishes referencing cases and writes an `incidents` P1. The note above records the earlier state of the same day and is not rewritten.
> **Status note (2026-12-15, v6.26).** The specification advanced to v6.26 on 2026-12-15 through erratum 22: the author inbox moves from 【预留】 to an implemented row at `GET /api/v1/users/me/usage-inbox` (65 → 66), the decision stays on the implemented `author-confirm`, and `claims/mine` gains an optional `?state=` filter. The note above records the earlier state of the same day and is not rewritten.
> **Status note (2026-12-15, v6.27).** The specification advanced to v6.27 on 2026-12-15 through erratum 23: the full governance view `GET /api/v1/admin/usage-claims` moves from 【预留】 to an implemented row (66 → 67) and is the only outward surface allowed to return `evidence`, admin only. The note above records the earlier state of the same day and is not rewritten.
> **Status note (2026-12-15, v6.28).** The specification advanced to v6.28 on 2026-12-15 through erratum 24: the points rules are now implementable (decrement +5/+4/+3/+2/+1, +25 cap per item, four `reason` values, `action_type` gains `claim_confirmed`, leaderboard 【预留】); no endpoint was added. The note above records the earlier state of the same day and is not rewritten.

> **Status note (2026-12-16, v6.29).** The specification advanced to v6.29 on 2026-12-16 through `docs/SPEC_ERRATUM_2026-12-16.md`: the P2 manifest-reverse-lookup **entry point** is now defined as 【预留】 (`POST /api/v1/admin/usage-scan`, admin `showcase:curate`, body `{projectUrl}`; `GET` only, agreed file names only, no retry on 429 / timeout / `5030`, one repository per request, no batching and no site-wide scan), RV-28.10 is marked 【预留】 and RV-28.11 gains a dated note. **No endpoint was added** — §3.2 is untouched and the count stays 67. The note above records the earlier state and is not rewritten.

> **Status note (2026-12-16, v6.30).** The specification advanced to v6.30 on 2026-12-16 through `docs/SPEC_ERRATUM_2026-12-16-02.md`: G-70 is now defined — §28.1.1 fixes the P2 raw-URL derivation (one registered row, `github.com` → `raw.githubusercontent.com/{owner}/{repo}/{project_ref}/{file}`, because it is the only form both measured and permitted by the other party's `robots.txt` on 2026-12-16; `gitlab.com` and `codeberg.org` are explicitly **not** derived; `project_ref` is required and an empty one abandons the repository) and §28.1.2 fixes the `robots.txt` procedure (the file comes from the authority actually requested; `200` evaluate, `404` / `410` allow, every other outcome abandons, including 3xx because §28.2.1 forbids following redirects). §28.5's 【预留】 P2 row body becomes `{projectUrl, projectRef}`. **No endpoint was added** (§3.2 untouched, 67) and **no RV was added** (166). The note above records the earlier state and is not rewritten.

> **Status note (2026-12-16, v6.31).** The specification advanced to v6.31 on 2026-12-16 through `docs/SPEC_ERRATUM_2026-12-16-03.md`: §28.1's 「默认状态」 column is corrected (G-69) — the header becomes 「默认 `origin` / `state`」 and the three cells carry the values that actually exist: P1 `origin='self_declared'` / `state='pending_author'`, P2 `origin='manifest'` / `state='pending_author'`, P3 `origin='fingerprint'` with **no externally visible state**, because §28.3 annotates fingerprint as 「仅入内部复核队列，不建对外可见状态」 and scopes the `— → pending_author` row to P1/P2. One new MUST forbids using any word outside `claim_origin` / `claim_state` as a state value. **No enum value was added, removed or renamed**; **no endpoint was added** (§3.2 untouched, 67) and **no RV was added** (166). The note above records the earlier state and is not rewritten.

> **Status note (2026-12-16, v6.32).** The specification advanced to v6.32 on 2026-12-16 through `docs/SPEC_ERRATUM_2026-12-16-04.md`: §28.1.1 gains one dated note recording that the G-70 derivation and `robots.txt` evaluation are now implemented (`app/services/ogb_raw_url.py`, `app/services/ogb_robots.py`, gated inside `app/services/manifest_fetch.py`), while the §28.5 entry point stays 【预留】 with no caller. **No endpoint was added** (§3.2 untouched, 67) and **no RV was added** (166). The note above records the earlier state and is not rewritten.

> **Status note (2026-12-16, v6.33).** The specification advanced to v6.33 on 2026-12-16 through `docs/SPEC_ERRATUM_2026-12-16-05.md`: the **G-68 refinement batch** writes eight items a future P2 promotion would need into §28.5's 【预留】 row **without** promoting it, so the endpoint still does not exist and the count stays **67**. Two are hard blockers that are not endpoint problems — `usage_claims.claimer_id` is `NOT NULL` while P2 has no authenticated declarant, and §28.3 mandates an author notification the project cannot send. **No endpoint, no migration and no code change**; G-68 stays open. The note above records the earlier state and is not rewritten.

> **Status note (2026-12-16, v6.34).** The specification advanced to v6.34 on 2026-12-16 through `docs/SPEC_ERRATUM_2026-12-16-06.md`: the **G-57 specification side** drops `NOT NULL` from `license_compatibility.compatible` in §16.3's DDL, so step 8's `compat=null` can actually be stored, and the same comment gains the missing `reason_code` value `'same'`. **No table, column, enum type, error code, endpoint, MCP tool, permission or RV was added, and no migration is made in this batch**; contract counts are unchanged (41 / 67 / 78 / 26 / 7 / 166). The note above records the earlier state and is not rewritten.

> **Status note (2026-12-16, v6.35).** The specification advanced to v6.35 on 2026-12-16 through `docs/SPEC_ERRATUM_2026-12-16-07.md`: the **G-53 specification side** changes §16.2's `licenses.is_fsf_free` from `BOOLEAN NOT NULL DEFAULT FALSE` to `BOOLEAN`, so 「the source says non-free」 and 「no positive source was found」 stop sharing one stored value. A bounded read-only check on 2026-12-16 found a positive source for two of the four affected rows — the FSF Free Software Directory's `Free license` category lists `LGPL-2.0-only` and `LGPL-2.0-or-later` — and none for `CC-BY-3.0` / `CC-BY-SA-3.0`. **No table, column, enum type, error code, endpoint, MCP tool, permission or RV was added, and no migration is made in this batch**; contract counts are unchanged (41 / 67 / 78 / 26 / 7 / 166). The note above records the earlier state and is not rewritten.

> **Status note (2026-12-16, v6.36).** The specification advanced to v6.36 on 2026-12-16 through `docs/SPEC_ERRATUM_2026-12-16-08.md`: the **G-09 specification side** corrects §14.3's licence-admission snippet, which named `app.services.license_policy` / `classify` / `Admission` and `apps/api/tests/test_license_policy.py` — none of which exist — and now names the real `app.core.licensing.policy_v61` / `evaluate_license` / `PolicyVerdict` and `tests/unit/test_policy_v61.py`, with the `kind` / `asset_type` arguments the real signature requires. All 14 rows were executed read-only against the real module and match the previous ACCEPT / REJECT assertions. The list is now implementable but **not yet fully implemented**: seven of the fourteen rows have no assertion in that test file. **No table, column, enum type, error code, endpoint, MCP tool, permission or RV was added, and no migration is made in this batch**; contract counts are unchanged (41 / 67 / 78 / 26 / 7 / 166). The note above records the earlier state and is not rewritten.

> **Status note (2026-12-16, v6.37).** The specification advanced to v6.37 on 2026-12-16 through `docs/SPEC_ERRATUM_2026-12-16-09.md`: §28.3's MUST is split — the implemented first clause (the author-confirmation entry point lives only in the author's own backend) stays a MUST, and the second clause (30 days unhandled → automatic `rejected` with `auto_reason=expired`) moves to **【预留】**. **This narrows a MUST; it is not a clarification.** The clause was not implementable as written: `usage_claims` has no `auto_reason` column (that column belongs to `feedback_items`), the 30-day start point is undefined, and the project has no scheduled-job infrastructure. The 【预留】 block carries all three reasons and the promotion condition. **No table, column, enum type, error code, endpoint, MCP tool, permission or RV was added, and no migration is made in this batch**; contract counts are unchanged (41 / 67 / 78 / 26 / 7 / 166). The note above records the earlier state and is not rewritten.

> **Status note (2026-12-16, v6.38).** The specification advanced to v6.38 on 2026-12-16 through `docs/SPEC_ERRATUM_2026-12-16-10.md`: the **G-11 specification side** refreshes §29.1's comparison set — an `asOf` column is added, row 4 moves from `Godot AssetLib` to `Godot Asset Store` (the old library is deprecated and becoming read-only; the new store's roadmap includes future trade and donation features and not every item there is open), and rows 13–21 add nine sources. Rows 4 and 13–21 carry `asOf: 2026-11-29`, the source register's `provenance.verifiedOn`, whose `projectReverified` is `false` — so the two counts those rows carry are marked as the sources' own statements, not project audit results, and rows 1–3 and 5–12 carry `—` rather than a back-filled date for a re-verification that did not happen. §29.6's benchmarking carriers are registered separately as G-71 and are not built. **No table, column, enum type, error code, endpoint, MCP tool, permission or RV was added, and no migration is made in this batch**; contract counts are unchanged (41 / 67 / 78 / 26 / 7 / 166). The note above records the earlier state and is not rewritten.

> **Status note (2026-12-16, v6.39).** The specification advanced to v6.39 on 2026-12-16 through `docs/SPEC_ERRATUM_2026-12-16-11.md`: the **G-41…G-44 specification side** — `games` / `assets` / `skills` / `addons` each gain `record_facets JSONB NOT NULL DEFAULT '{}'` (**4 columns, no new table**), and a new §2.6-ter fixes the shape: all six keys MUST be present, each carrying `value` / `state` / `evidenceType` / `evidence`. `state` (three values) and `evidenceType` (five values) are **JSON-internal restricted value sets, not PostgreSQL native ENUMs**, so the enum type count stays **26**. `value` is free text or null and MUST NOT be enumerated. Three MUSTs: a `label` evidence type MUST NOT be the basis of any licence conclusion; `not_applicable` MUST carry evidence and its evidence type MUST NOT be `none` or `label`; without evidence the record MUST be `unverified` / null / `none`, and inferring `not_applicable` from a site label is forbidden. The existing reference data has 20 of 36 cells null, 19 of them without a state field, so they cannot be classified from existing data and MUST be re-read from the licence page. `machine/contracts/record-facets.json` declares the shape; no validator enforces it at runtime. **No table, enum type, error code, endpoint, MCP tool, permission or RV was added, and no migration is made in this batch**; contract counts are unchanged (41 / 67 / 78 / 26 / 7 / 166). The note above records the earlier state and is not rewritten.

> **Status note (2026-12-16, v6.40).** The specification advanced to v6.40 on 2026-12-16 through `docs/SPEC_ERRATUM_2026-12-16-12.md`: the **G-71 reference normalisation** — §29.2's capability matrix cited eight chapter ranges (`5.x` / `19.x` / `20.x` / `23.x` / `24.x` / `26.x` / `27.x` / `28.x`) and two rows cited nothing, while §29.6's checker asserts that every `us.status == done` entry's ref exists. The ranges are now exact sections (19.3 / 19.5, 20.3 / 20.8, 23.4, 24.1 / 24.6, 26.2, 27.4 / 27.5, 28.4 / 28.5, and 19.2 / 20.3 / 24.5 for content addressing), and the two ref-less rows gain §2.4 `games` + `GET /api/v1/search/games` and §8.1 + `GET /api/v1/search/skills`. Three findings are recorded rather than decided: the old `5.x` pointed at chapter 5, whose eight sections contain none of the keywords; the matrix marks 「不可变版本 + 版本撤销」 ✅ while §29.3 lists it as P2 · 🟡 v1.1 and §29.5 defers it — **the ✅ mark was not changed**; and `yanked` has no implementation chapter. `docs/landscape/out_of_scope.yaml`'s `spec_version` moves from `v6.1` to `v6.39`. **No table, column, enum type, error code, endpoint, MCP tool, permission or RV was added, and no migration is made in this batch**; contract counts are unchanged (41 / 67 / 78 / 26 / 7 / 166). The note above records the earlier state and is not rewritten.

> **Status note (2026-12-16, v6.41).** The specification advanced to v6.41 on 2026-12-16 through `docs/SPEC_ERRATUM_2026-12-16-13.md`: §29.2's merged row is split — 「不可变版本 + 版本撤销」 marked two things with different states as one ✅, while §29.3 lists 版本撤销 as a P2 backlog item and §29.5 defers it to v1.1. A read-only check found `yanked` / 版本撤销 / 不可变版本 occur nowhere outside chapter 29, while content addressing is implemented in 19.2, 20.3 and 24.5. The row is now two: 「内容寻址（不可变对象）」 ✅ and 「版本撤销 `yanked`」 🟡. The matrix grows 20 → 21 rows and **the count of rows marking ourselves ✅ is unchanged at 17**. The three peer columns carry the original merged values; each reference class was not checked separately. `docs/landscape/capabilities.yaml` follows the split, and `scripts/landscape_check.py` is now in the `make check` gate. **No table, column, enum type, error code, endpoint, MCP tool, permission or RV was added, and no migration is made in this batch**; contract counts are unchanged (41 / 67 / 78 / 26 / 7 / 166). The note above records the earlier state and is not rewritten.

> **Status note (2026-12-16, v6.42).** The specification advanced to v6.42 on 2026-12-16 through `docs/SPEC_ERRATUM_2026-12-16-14.md`: **Smithery's outdated positioning is corrected**. The quarterly re-verification found that Smithery shut down its MCP proxy and managed identity on 2026-10-31 and now runs as a public, non-proxied MCP directory powered by Arcade.dev. §29.1 row 7 moves from category 「MCP 托管」 to 「MCP 目录（Arcade 旗下）」, records the shutdown and takes `asOf: 2026-12-16`; §29.3's P3 row marks Smithery as a reference that no longer holds and does not substitute another. §29.2, §29.5 and appendix L keep their Smithery references. **No table, column, enum type, error code, endpoint, MCP tool, permission or RV was added, and no migration is made in this batch**; contract counts are unchanged (41 / 67 / 78 / 26 / 7 / 166). The note above records the earlier state and is not rewritten.

> **Status note (2026-12-16, v6.43).** The specification advanced to v6.43 on 2026-12-16 through `docs/SPEC_ERRATUM_2026-12-16-15.md`: **G-21 specification side, second correction**. A read-only measurement found §1.2 locked `Next.js 15.1.x` while `apps/web/package.json` declares `^15.1.0` and `apps/web/package-lock.json` resolves **15.5.29**; that lockfile has a single commit, `0688afb` (2026-11-29), at which the resolved version was already 15.5.29 — so v6.18 read the manifest range, not the lockfile. The row is now `15.x` with `package-lock.json` as the authoritative pin, and §1.2 gains one MUST: every row that declares a version must have its authoritative source resolved value match the declared **pattern**, never exact equality, and a missing source or an empty parse must not pass silently. Historical text saying 「Next 15.1」 is not rewritten and G-21 status is unchanged. Three adjacent observations are registered, not decided: G-72, G-73, G-74. **No table, column, enum type, error code, endpoint, MCP tool, permission or RV was added, and no migration is made in this batch**; contract counts are unchanged (41 / 67 / 78 / 26 / 7 / 166). The note above records the earlier state and is not rewritten.

> **Status note (2026-12-16, v6.45).** The specification advanced to v6.45 on 2026-12-16 through `docs/SPEC_ERRATUM_2026-12-16-16.md`: **G-31's `runtime_verification` MUST is narrowed**. The v6.17 MUST and RV-2.10 both constrain `runtime_verification`, but a read-only measurement found the field appears in the whole specification at those two places only, is not a column in any DDL of the four entity tables, and has zero hits in `apps/api` — it exists only in the internal adoption model, which is not tiered. The MUST was therefore unenforceable at the contract layer. It becomes conditional (「若记录携带 `runtime_verification`（v6.45 更正：该字段当前只存在于内部采用模型，契约表无此列）」), following the G-63 precedent of narrowing the specification rather than adding an implementation; no column is added and RV-2.10 is narrowed the same way, so the RV count stays 166. **No table, column, enum type, error code, endpoint, MCP tool, permission or RV was added, and no migration is made in this batch**; contract counts are unchanged (41 / 67 / 78 / 26 / 7 / 166). The note above records the earlier state and is not rewritten.

> **Status note (2026-12-16, v6.45).** The specification advanced to v6.45 on 2026-12-16 through `docs/SPEC_ERRATUM_2026-12-16-17.md`: **RV-28.9 is marked 【预留】 (G-80)**. RV-28.9 requires the P3 fingerprint scan to be gated by `USAGE_SCAN_ENABLED`, to request only already-linked repositories, and to carry a network-call whitelist assertion. A read-only measurement found the flag has zero hits under `apps/api`, `fingerprint_check()` has no caller, the project has no scheduler, no code anywhere fetches repository files for a claim, no code creates `origin='fingerprint'`, and there is no internal review queue — so four of its five requirements have nothing to bind to. Following the v6.29 / v6.37 precedent the RV is marked 【预留】 with the five missing pieces and the promotion condition. **This is a narrowing, not a relaxation**, and 【预留】 is not a commitment. **No table, column, enum type, error code, endpoint, MCP tool, permission or RV was added, and no migration is made in this batch**; contract counts are unchanged (41 / 67 / 78 / 26 / 7 / 166). The note above records the earlier state and is not rewritten.

> **Status note (2026-12-16, v6.45).** The specification advanced to v6.45 on 2026-12-16 through `docs/SPEC_ERRATUM_2026-12-16-17.md`: **RV-28.9 is marked 【预留】 (G-80)**. RV-28.9 requires the P3 fingerprint scan to be gated by `USAGE_SCAN_ENABLED`, to request only already-linked repositories, and to carry a network-call whitelist assertion. A read-only measurement found the flag has zero hits under `apps/api`, `fingerprint_check()` has no caller, the project has no scheduler, no code anywhere fetches repository files for a claim, no code creates `origin='fingerprint'`, and there is no internal review queue — so four of its five requirements have nothing to bind to. Following the v6.29 / v6.37 precedent the RV is marked 【预留】 with the five missing pieces and the promotion condition. **This is a narrowing, not a relaxation**, and 【预留】 is not a commitment. **No table, column, enum type, error code, endpoint, MCP tool, permission or RV was added, and no migration is made in this batch**; contract counts are unchanged (41 / 67 / 78 / 26 / 7 / 166). The note above records the earlier state and is not rewritten.

## Status & roadmap

| Phase | State | What it means |
|---|---|---|
| Specification v6.46 | **Complete** | 29 chapters, 13 appendices, 166 regression verification points |
| Static contract alignment | Take the committed `tools/alignment_report.json` from a full `--strict` run | 8 strict sections, 12/12 audit regressions; unit-test totals come only from the current complete run, with unmet target gates left failing |
| Runtime bring-up | **In progress** | The seven MCP tools have a real SDK 2.3 stdio smoke test; local CLI 6.1.0, Skill packaging and signed `ogb-archive v1` are implemented. The complete Docker / API / PostgreSQL / Redis / Meilisearch / live-ETL path is not accepted end-to-end. |
| Hosted catalog & public beta | **Planned** | Open submissions, review queue, public MCP endpoint, operator docs |
| Remaining acceptance | **Planned** | Item-by-item acceptance of the recorded audit checks and the remaining analytics routes. The contract-layer CI workflow in this repository runs `tools/verify_spec.py` and `scripts/check_agent_layer.py --snapshot`. |

The repository is currently pre-alpha while contracts stabilise. The public site is a **static introduction only** — the public catalog size is 867 and no runtime is hosted. Decision `OGB-DR-2026-11-29-01` (contracts-only publication) was carried out on 2026-12-13 through `opengamebase/public`; see [`docs/RELEASE_SCOPE_ERRATUM.md`](docs/RELEASE_SCOPE_ERRATUM.md). See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the specification-first change process and [`SECURITY.md`](SECURITY.md) for vulnerability reporting.

## What you can do today

There is no hosted service for external use. This repository carries the specification, the
machine-readable contract layer, the policy set and an installable offline verifier package.
With Python 3.12+, two checks run entirely from this checkout:

```bash
python tools/verify_spec.py                      # specification structure and regression points
python scripts/check_agent_layer.py --snapshot   # contract layer and snapshot integrity
```

Both are static contract checks. They do not start an API, a catalog, an account system or an
MCP server, and they are not evidence of a running service. See
[Engineering status](docs/ENGINEERING_STATUS.md) for the full picture.

## Documentation

| Document | Purpose |
|---|---|
| [Specification v6.46](OpenGameBase%E6%8A%80%E6%9C%AF%E8%A7%84%E6%A0%BC%E4%B9%A6_v6.46_%E5%85%AC%E5%BC%80%E7%89%88.md) | **Single source of truth** — 29 chapters, 13 appendices |
| [Engineering status](docs/ENGINEERING_STATUS.md) | Validation commands, alignment detail, known limitations |
| [Batches 3-B → 5 report](docs/批次3-B至5完成报告.md) | Latest completion report and honest limitations |
| [Third-party audit cross-study](docs/第三方审计对照研究.md) | 12 P0 findings, 6 corrections, spec errata |
| [v6.1 alignment plan](docs/v6.1对齐实施方案.md) | Batch roadmap and acceptance criteria |

## Language & the specification

English is the project's **primary outward and working language**. The site and the README
are bilingual (English by default, Chinese via `?lang=zh`), and issues, pull requests and
design discussions are conducted in English. The technical specification is currently
authoritative **in Chinese only**; a [non-normative English guide](docs/SPECIFICATION-en.md)
gives the chapter map, machine-verified contract numbers, terminology and status, and an
[English documentation index](docs/README.md) maps every document — including the
Chinese-only historical reports, which are preserved verbatim. A reviewed full English
translation is a separate batch that has **not started**; the Chinese original remains the
single source of truth for the contract.

## Legal & compliance

The project publishes a legal baseline **before** any service exists — disclaimers, a
jurisdictional map, an infringement notice and takedown process, privacy, terms, trademark and
content policies, and a scored risk register. These are engineering and operations documents,
**not legal advice**; counsel review in each target jurisdiction is an explicit pre-launch blocker
([`docs/LEGAL.md`](docs/LEGAL.md) §5).

| Document | Covers |
|---|---|
| [`docs/LEGAL.md`](docs/LEGAL.md) | Disclaimer, jurisdictional map, Go / No-Go blockers |
| [`docs/COPYRIGHT.md`](docs/COPYRIGHT.md) | **Report infringement / request removal or delisting** — DMCA, EU DSA, China notice-and-removal, counter-notice, repeat infringers |
| [`docs/PRIVACY.md`](docs/PRIVACY.md) | What is collected today (essentially nothing) and the future design |
| [`docs/TERMS.md`](docs/TERMS.md) | Terms for the repository and static site only |
| [`docs/TRADEMARK.md`](docs/TRADEMARK.md) | Name, logo, fork renaming, nominative use |
| [`docs/CONTENT_POLICY.md`](docs/CONTENT_POLICY.md) | Admission policy, SPDX gate, attribution |
| [`docs/RISK_ASSESSMENT.md`](docs/RISK_ASSESSMENT.md) | Risk register, residual risk and P0 blockers |

> **Disclaimer.** Pre-alpha, no live service. Everything is provided **AS IS** under MIT /
> CC BY-SA 4.0, without warranty of any kind. The specification defines a contract; it does not
> certify an implementation or availability. All figures shown are format examples. Nothing here
> is legal, financial or availability advice. **Rights holders:** report infringement or request
> removal via the [takedown issue form](.github/ISSUE_TEMPLATE/takedown.yml), or contact the
> repository owner through the [GitHub project profile](https://github.com/opengamebase) and
> state that the message is a legal notice. See [`docs/COPYRIGHT.md`](docs/COPYRIGHT.md).
> No mailbox address is published; a monitored legal mailbox and registered copyright agent
> remain open pre-launch blockers.
>
> **Open-source commitment (current v6.46):** the published specification
> and open content stay permanently open source. Decision
> `OGB-DR-2026-11-29-01` (contracts-first publication) was carried out on 2026-12-13 through `opengamebase/public`;
> see `docs/RELEASE_SCOPE_ERRATUM.md` and the v6.2 adoption record
> `docs/SPEC_V6.2_DRAFT.md`. Statements about v6.46 scope
> are not a long-term direction pledge either way.

## Contributing

OpenGameBase is pre-alpha and the specification is the source of truth: a behavior change is a specification change first. Read [`CONTRIBUTING.md`](CONTRIBUTING.md) for the contract rules and the exact local checks, and report security issues privately per [`SECURITY.md`](SECURITY.md). The alignment report and the published engineering status are the right place to start — and to hold the project to its own claims.

## License

- **Code** (`packages/`, `scripts/`, `tools/`): [MIT](LICENSE)
- **Documentation, specification, project copy and logo**: [CC BY-SA 4.0](docs/LICENSE-DOCS); name and logo are additionally subject to the fork-renaming rules in §22.4.
- **User-submitted content**: each artifact keeps its own LICENSE; export must carry attribution.

---

<div align="center">

**English (canonical)** · [简体中文](README.zh-CN.md)

*The Infrastructure for Open Game Development — an open, portable foundation built in the open.*

</div>

> **Status note (2026-12-18, v6.46).** The specification advanced to v6.46 on 2026-12-18 through
> `docs/SPEC_ERRATUM_2026-12-18.md`: two owner-authorised policies are adopted — 「公开许可即收录授权」 in §11.1 and
> 「system reviewer（自动审核员）」 in §25.0 / §11.5. **This revises the v6.45 §25.0 line that auto-approve does not
> exist; it is a widening of a previously absolute prohibition, not a clarification.** RV-25.6 is not revoked.
> **No table, column, enum type, enum value, error code, endpoint, MCP tool, permission or RV was added, and no
> migration is made in this batch**; contract counts are unchanged (41 / 67 / 78 / 26 / 7 / 166). This batch is
> specification and design only. The notes above record earlier states and are not rewritten.
> **Status note (2026-12-22, v6.47).** The specification advanced to v6.47 on 2026-12-22 through `docs/SPEC_ERRATUM_2026-12-22-03.md`: §7.1 grows from 7 to **8** MCP tools with the new `ogb_list_types` (legal filter values plus local public-catalogue counts, **no HTTP endpoint**), §7.3 gains its inputSchema / outputSchema and six contract MUSTs, and RV-7.1's count changes from 7 to 8. **No endpoint, error code, enum type, enum value, table, column, permission or RV was added**; contract counts are 41 / 67 / 78 / 26 / **8** / 166. The note above records the earlier state and is not rewritten.
