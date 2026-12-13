# Release Scope Erratum — Decision Record

| Field | Value |
|---|---|
| Decision ID | `OGB-DR-2026-11-29-01` |
| Date | 2026-11-29 (Asia/Shanghai) |
| Decided by | Repository owner |
| Status | **ADOPTED — CARRIED OUT 2026-12-13** (see the publication note in §5) |
| Effective when | At the moment the owner makes the official repository public. Until then the official repository stays **private** and holds the complete engineering mother copy. **Carried out on 2026-12-13** by publishing the generated Tier A snapshot as `opengamebase/public`; the reserve repository `opengamebase/opengamebase` stays private |
| Applies to | Publication scope of the public repository — written on 2026-11-29 as `opengamebase/opengamebase`, carried out on 2026-12-13 as `opengamebase/public` |
| Does **not** apply to | The v6.1 contract itself, already-distributed material, or the live site at `https://opengamebase.com` |

> **Read this first.** This is a **publication-scope decision record**, not a silent
> specification edit. The technical specification v6.1 remains the single source of truth
> and its current text has not been altered to suit this decision. Where this decision
> conflicts with v6.1, the conflict is stated openly below and must be resolved by a
> **public, dated, versioned specification revision** before the repository goes public.
> This document is not legal advice.

> **Draft text first prepared (2026-11-29, R12), still not in force.** Proposed v6.2 wording
> for C-1…C-4 is in [`SPEC_V6.2_DRAFT.md`](SPEC_V6.2_DRAFT.md). The original NOTICE history
> working draft remains private as `NOTICE_HISTORY_DRAFT.md`; the candidate wording is now in
> `NOTICE` for counsel review. Neither draft amends v6.1, and this decision remains
> **ADOPTED — NOT YET IN FORCE**.

> **Service-scope supplement drafted (2026-12-05), still not in force.** The owner requested
> a limited free verification baseline, anti-abuse/cost controls, versioned Agent authorization,
> revocable two-way communication and a future higher-volume API path. These requirements are
> registered as G-36…G-39 and drafted in `SPEC_V6.2_DRAFT.md` Appendix E. They do not amend v6.1,
> activate commercial terms, authorize a public endpoint, or change the Tier A–D boundary.
> Private reference components and local tests do not close any blocker below.

> **Release-candidate preparation (2026-12-05), still not in force.** At the owner's
> request for final launch preparation, `SPEC_V6.2_DRAFT.md` is now a release candidate,
> `NOTICE` contains the publication-history and future-boundary wording for counsel review,
> and the Tier A allowlist includes the candidate specification for public review. v6.1 remains
> authoritative. These preparations do not constitute formal v6.2 adoption, counsel approval,
> replacement of the official repository tree, or permission to make the repository public.


---

## 1. The decision

Adopt a **contracts-first publication boundary**: make the contract and knowledge layer
fully public and machine-readable, keep the reference implementation in a private
engineering mother copy, and keep the site's visual expression and brand artwork outside
the public repository.

The motivation is stage-appropriate: the project is pre-alpha, and a directly clonable
marketing site would let a better-resourced party reproduce the product surface before
the catalogue, provenance and author relationships exist. What we protect is **brand
expression and site appearance**, not the ability to read, verify or build on the
contracts.

### Publication tiers

To avoid confusion with the category tiers (`L1`–`L4`) in
[`ECOSYSTEM_TAXONOMY.md`](ECOSYSTEM_TAXONOMY.md), publication layers are named
**Tier A–D** here.

| Tier | Contents | In public repository |
|---|---|---|
| **A. Contract & knowledge** | Specification (Chinese authoritative + English guide), English document index, legal and compliance set, community files, identity file, machine-readable contract exports, `AGENTS.md`, `llms.txt`, ecosystem taxonomy and source register, authoritative validator reports, this decision record and the gap register | **Yes** |
| **B. Reference implementation** | `apps/`, most of `packages/`, `tests/`, implementation-facing validators, lockfiles | **No** — kept in the private engineering repository |
| **C. Brand & site appearance** | `site/*.html`, `docs/*.html` (built Pages copies), `site/assets/**`, `brand/**`, marketing copy and previews | **No** — the compiled site remains publicly viewable on the web, its source does not ship in the repository |
| **D. Operations** | `deploy/vps/**`, host details, deployment assertions, local working areas | **No — never**, in any repository that could become public |

The precise, machine-checkable file list is
[`../machine/public-manifest.json`](../machine/public-manifest.json). A snapshot is
produced by `python scripts/build_public_snapshot.py <target-dir>` and verified by
`python scripts/check_agent_layer.py --snapshot`.

**What "calling the whole site's open resources" means today:** agents can fetch and parse
the static contract files at stable paths. It does **not** mean a running API, MCP server
or catalogue — none exists. If a hosted service is launched later, Tier A is its public
specification.

---

## 2. Conflicts with v6.1 — stated, not hidden

| # | v6.1 text | Conflict |
|---|---|---|
| C-1 | Reading note 10: "**no** code obfuscation, anti-scraping or hidden interfaces; any PR whose technical goal is *restricting copying* must be rejected" | Withholding the reference implementation and visual source is, in effect, a publication-boundary restriction on copying. Even though it is not a technical anti-copy measure, it contradicts the stated engineering posture and cannot be described as consistent with note 10 |
| C-2 | §20 / §22: self-hosting, forking, mirroring and full export are first-class; "an open-source project is naturally forked — that is a feature, not a risk" | A public repository without the implementation cannot be self-hosted from that repository. The self-hosting contract remains in the specification but is not exercisable from the public snapshot |
| C-3 | Reading note 11 and README line 110: the published specification, **reference implementation** and open content stay permanently open source under MIT / CC BY-SA 4.0 | "Reference implementation" is explicitly inside the long-term commitment. Withholding it from the public repository is a material narrowing of that commitment for future versions |
| C-4 | §22.4 fork renaming rules and `docs/TRADEMARK.md` | Fork rules assume a forkable public codebase. They still govern anyone who obtained the code through an authorised channel, but are less meaningful without a public implementation |

**Therefore:** this decision cannot be presented as "the commitment has not changed". It
**is** a change to what is published. It requires v6.2 with a dated public record,
specification edits to note 10 / note 11 / §22 and §29.5, README and NOTICE wording
updates, validator updates and regression tests, executed as its own batch.

---

## 3. Historical fact that cannot be undone

The official repository was briefly **public with three commits** before being made
private. During that window the content was distributed under the then-published
`LICENSE` (MIT) and `docs/LICENSE-DOCS` (CC BY-SA 4.0).

- Those three commits were subsequently replaced by a single clean initial commit with
  an official identity (`d08ae18`), and the repository is now private.
- **Rewriting our repository does not revoke rights already granted to anyone who
  obtained that material.** We do not claim otherwise, and we do not describe the
  earlier publication as if it never happened.
- The Tier A–D boundary therefore applies to **future versions and future publications
  only**. Any person who already received v6.1-era material keeps the rights they were
  granted under the licences in force at that time.
- `NOTICE` must record this history explicitly at the effective version. Whether any
  additional notice or relicensing step is required is a question for counsel; this
  document makes no legal determination.

---

## 4. What this decision explicitly does **not** do

- It is **not** a "never commercial" declaration, and not a promise that the project will
  commercialise. v6.1 scope statements are version scope, not a long-term direction
  pledge (reading note 8).
- It is **not** code obfuscation, anti-scraping, a hidden interface or a technical
  measure against copying. Static HTML and CSS remain visible in a browser, as they
  always are. The boundary raises the cost of a wholesale clone; it cannot prevent one.
- It does **not** withdraw the open-core commitment for material already published.
- It does **not** create a trademark registration. `docs/brand-status.md` still records
  that clearance search and registration have not been performed.
- It does **not** make the site private. `opengamebase.com` stays publicly readable.
  The current public site publishes licence and legal pages, and a short public note
  about the specification (`site/spec.html`). That note states that this website does
  **not** publish a verifiable copy of the full specification. Publishing the full
  specification on the website is a separate later act; it has not been done.
- It does **not** claim that any hosted service, catalogue, API or MCP server is running.

---

## 5. Formal acts required before going public (Go / No-Go)

| # | Act | Status |
|---|---|---|
| 1 | Publish this decision record with a date and an explicit effective moment | **Done** (this document) |
| 2 | Machine-checkable Tier A file list | **Done** (`machine/public-manifest.json`) |
| 3 | Reproducible snapshot builder + snapshot guard | **Done** (`scripts/build_public_snapshot.py`, `scripts/check_agent_layer.py --snapshot`) |
| 4 | Agent-readable contract layer with no dangling paths | **Done** (`AGENTS.md`, `llms.txt`, `machine/contract-manifest.json`) |
| 5 | Site-published licence and legal pages, plus a short public note about the specification; first-screen actions no longer point at a private 404 | **Partial — no verifiable full-specification copy published.** Licence and legal pages are on the public site. `site/spec.html` is only a short public note; it does **not** publish a verifiable copy of the full specification. The full specification is not published on the website. |
| 6 | v6.2 specification revision resolving C-1 … C-4, with validators and regression tests | **CLOSED by v6.2 → v6.3.** v6.2 was adopted on 2026-12-05 and v6.3 on 2026-12-07; the v6.2 delivery note records that reading notes 10/11 close OGB-DR-2026-11-29-01 and C-1…C-3. The independent validator/regression batch shipped with the adoption. |
| 7 | `NOTICE` history note + updated licence wording for future brand assets | **CLOSED by v6.2 → v6.3 as to the text.** The candidate wording is in `NOTICE` and was carried through the v6.2 → v6.3 adoption. Counsel review and effective publication remain required and are tracked as #8, which is no longer a publication gate as of 2026-12-13. |
| 8 | Counsel review of the retroactivity question in §3 and of the revised long-term wording | **NOT DONE — no longer a publication gate (owner-accepted risk, 2026-12-13).** No counsel review has been performed; see `RELEASE_SCOPE_ERRATUM_AMENDMENT_2026-12-13.md` |
| 9 | A real, deliverable infringement / legal contact and a registered copyright agent | **NOT DONE — no longer a publication gate (owner-accepted risk, 2026-12-13).** No monitored legal mailbox and no registered copyright agent are configured; no address will be invented; see `RELEASE_SCOPE_ERRATUM_AMENDMENT_2026-12-13.md` |
| 10 | Replace the official repository tree with the generated **Tier A snapshot** and run `check_agent_layer.py --snapshot` inside it, so that the tree that becomes public contains no Tier B/C/D file | **Done in a different form (2026-12-13).** The generated Tier A snapshot was published as the new public repository `opengamebase/public`, and `check_agent_layer.py --snapshot` passes inside it. The reserve repository tree was not replaced and stays private |
| 11 | Owner executes "Make public" (a deploy key has no admin rights) | **Done in a different form (2026-12-13).** The owner created `opengamebase/public` as a public repository instead of flipping the reserve repository's visibility |

> **Status sync (2026-12-07, v6.3).** Items 6 and 7 are closed by the v6.2 → v6.3
> adoption. Items 8 and 9 remain open P0 blockers, so the conclusion above is
> unchanged: the repository must not be made public while they are open.
>
> **Status sync (2026-12-13).** By owner decision, items 8 and 9 are **no longer gates** for
> making the repository public; neither has been performed and the owner accepts the residual
> risk. What still gates publication is item 10 (replace the official tree with the generated
> Tier A snapshot) and item 11 (the owner's own "Make public" action). See
> `RELEASE_SCOPE_ERRATUM_AMENDMENT_2026-12-13.md`. The 2026-12-07 note above and the paragraph
> below are the earlier wording and are kept verbatim.
> **Status sync (2026-12-13, publication).** The generated Tier A snapshot was published as the public
> repository `opengamebase/public`; `check_agent_layer.py --snapshot` passes inside it (29 checks,
> 0 failures). The reserve repository `opengamebase/opengamebase` was not replaced and stays private,
> so the trigger wording in the header table is kept and this note records how publication was
> actually carried out. Items 8 and 9 remain NOT DONE.
>
> The paragraph below is the original 2026-11-29 wording and is kept verbatim.

Items 6–9 are recorded as open P0 blockers in
[`RISK_ASSESSMENT.md`](RISK_ASSESSMENT.md) and [`brand-status.md`](brand-status.md).
**The repository must not be made public while they are open.**

> **Visibility-flip hazard.** While the official repository is private it holds the
> complete engineering mother copy (Tier B/C/D included), which is the correct private
> state. A bare "Make public" on that tree would publish the reference implementation,
> site appearance and brand assets in violation of this decision. Step 10 must therefore
> be executed **before** step 11, as a separate, reviewed commit; visibility is never the
> mechanism that performs the trim.

---

## 6. Engineering consequences (already accounted for)

- `build_site.py`, `check_site_ui.py`, `check_brand_guard.py`, `check_legal_guard.py`,
  `check_docs_i18n.py` and `site-check.yml` operate on `site/`. They are **Tier B/C
  tooling** and stay in the private mother copy; the public snapshot does not run them and
  must not leave a green-looking workflow that silently skips them.
- The public repository carries a **contract-layer CI workflow** that runs only checks
  which are genuinely executable without Tier B/C files, and says so in its summary.
- `check_codegen_guard.py` scans `apps/`, `packages/`, `sandbox/`, `scripts/`; in a
  trimmed snapshot its minimum-target protection would fail. It is therefore **not** part
  of the public CI set, and the snapshot guard asserts that fact rather than loosening
  the guard.
- The live site at `opengamebase.com` is deployed from the private mother copy. It is a
  **build artifact**, not a file in the public repository. Pages is not enabled.
- The snapshot leak detector stores host/key patterns as runtime-joined fragments, but
  private-account tokens are matched **only by one-way SHA-256 digests**
  (`machine/public-manifest.json` → `sensitiveScan.tokenDigests`). No reconstructible
  identity fragment ships in Tier A; a negative injection test is part of R11 acceptance.
  Host-prefix fragments remain a documented, deliberate disclosure needed by the detector.

---

## 7. Relationship to other records

- [`SPEC_GAP_REGISTER.md`](SPEC_GAP_REGISTER.md) — data-model and licence-contract gaps.
  Deliberately separate: those are contract changes, this is a publication boundary.
- [`ECOSYSTEM_TAXONOMY.md`](ECOSYSTEM_TAXONOMY.md) — non-normative domain knowledge,
  **Tier A**, safe to publish precisely because it is knowledge rather than site appearance.
- [`EXTERNAL_REVIEW_2026-11-29.md`](EXTERNAL_REVIEW_2026-11-29.md) — the measured review
  that exposed the private-repository trust break this decision responds to.
- [`GOVERNANCE.md`](../GOVERNANCE.md) — "spec erratum first, then independent batch,
  then validation, then record".

---

## 8. 中文摘要

本记录是**发布范围决策记录**，不是静默改规格书。决策为「只公开契约」：公开仓库放
Tier A（规格书、英文导览与文档索引、法律合规、身份文件、机读契约导出、Agent 可读层、
生态类目知识、权威报告、本记录与缺口登记表），Tier B（参考实现）、Tier C（站点视觉与
品牌资产）留在私有工程母版，Tier D（运维）永不入库。站点 `opengamebase.com` 仍公开
可读，目前提供许可与法律页面，以及关于规格书的**短说明**（`site/spec.html`）。该页明确写明：本站**并不发布可核验的完整规格书副本**。完整规格书未在站点发布。

**必须诚实说明的冲突**：阅读须知 10「不做限制复制」、§20/§22 自托管一等公民、阅读须知 11
与 README 第 110 行的「参考实现永久开源」承诺，都与本决策冲突。因此不能说「承诺没变」，
必须走 **v6.2 公开、带日期、升版本的正式修订**，并同步校验器与回归测试。

**不可追溯的历史事实**：官方仓库曾短暂公开 3 个提交，当时内容已按 MIT / CC BY-SA 4.0
分发；后来重写为单个干净初始提交 `d08ae18` 并转私有，但重写**不收回**已授出的权利。
Tier 边界只对**未来版本与未来发布**生效，`NOTICE` 必须在生效版本公开记录这段历史；
是否还需其他法律步骤交由律师判断，本文不作法律结论。

公开前仍有 5 项阻断：v6.2 修订、NOTICE 历史与许可措辞、律师复核、真实可送达的侵权/联系
渠道（须由 owner 提供，不会编造）、以及 owner 亲自执行公开。仓库在这些项关闭前**不得公开**。
