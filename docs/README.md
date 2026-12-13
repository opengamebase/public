# Documentation index (English-first)

English is the primary outward and working language of OpenGameBase. This index maps **every**
document in `docs/`, states its language and status, and gives an English summary for the
Chinese-only historical records. It exists so an English-speaking reader never has to guess what
a Chinese filename contains.

> **Authority:** the technical specification
> [`../OpenGameBase技术规格书_v6.4_公开版.md`](../OpenGameBase技术规格书_v6.4_公开版.md)
> is the **single source of truth** and is currently Chinese-only.
> [`SPECIFICATION-en.md`](SPECIFICATION-en.md) is a **non-normative English companion** (chapter
> map, verified numbers, terminology, status), not a translation. A reviewed full translation is
> a separate batch that has **not started** — see §9 of that guide.

## 1. Start here

| Document | Lang | What it is |
|---|---|---|
| [`SPECIFICATION-en.md`](SPECIFICATION-en.md) | EN | English guide to the specification: chapter map, machine-verified contract numbers, terminology, status, translation roadmap |
| [`../README.md`](../README.md) | EN | Project overview (English primary) |
| [`../README.zh-CN.md`](../README.zh-CN.md) | 中文 | Full Chinese parallel of the README |
| [`ENGINEERING_STATUS.md`](ENGINEERING_STATUS.md) | 中文 | Validation commands, alignment detail, honest known limitations |
| [`../CONTRIBUTING.md`](../CONTRIBUTING.md) | EN | Specification-first change process and exact local checks |
| [`../GOVERNANCE.md`](../GOVERNANCE.md) | EN | Decision process, roles, transparency |
| [`../SUPPORT.md`](../SUPPORT.md) | EN | Where to ask, and which channel handles which report |
| [`../SECURITY.md`](../SECURITY.md) | EN | Private vulnerability reporting and safe harbour |
| [`../NOTICE`](../NOTICE) | EN | Third-party attribution and licence notices |
| [`../CODE_OF_CONDUCT.md`](../CODE_OF_CONDUCT.md) | EN | Community conduct and enforcement |

## 2. Legal & compliance (all English, pre-alpha baseline, not legal advice)

| Document | Covers |
|---|---|
| [`LEGAL.md`](LEGAL.md) | Disclaimer, jurisdictional map, explicit Go / No-Go blockers |
| [`COPYRIGHT.md`](COPYRIGHT.md) | Infringement notice, removal/delisting, counter-notice, repeat infringers, multi-jurisdiction notes (includes a Chinese-law section) |
| [`PRIVACY.md`](PRIVACY.md) | What is collected today, future design, GDPR / PIPL / CCPA |
| [`TERMS.md`](TERMS.md) | Terms for the repository and static site only |
| [`AGENT_ACCESS.md`](AGENT_ACCESS.md) | Proposed L2 Agent access baseline: limited free verification boundary, controller grant, signed requests, callbacks and safe-stop rules; not a hosted offer |
| [`TRADEMARK.md`](TRADEMARK.md) | Name, logo, fork renaming, nominative use |
| [`CONTENT_POLICY.md`](CONTENT_POLICY.md) | Admission policy, SPDX gate, prohibited material |
| [`mirror-blocklist.md`](mirror-blocklist.md) | Section 11.1 MUST: domains of third-party aggregators that refuse mirroring; a hit is refused at admission. Maintained, currently empty |
| [`RISK_ASSESSMENT.md`](RISK_ASSESSMENT.md) | Scored risk register, residual risk, P0 blockers |
| [`brand-status.md`](brand-status.md) | Honest trademark/domain/contact status — including what has **not** been done |
| [`EXTERNAL_REVIEW_2026-11-29.md`](EXTERNAL_REVIEW_2026-11-29.md) | Measured disposition of a third-party review: what was fixed, what is deferred, what was not reproduced |
| [`ECOSYSTEM_TAXONOMY.md`](ECOSYSTEM_TAXONOMY.md) | Non-normative domain knowledge: the four-layer category model and the upstream open-game ecosystem, with a Chinese abstract |
| [`SPEC_GAP_REGISTER.md`](SPEC_GAP_REGISTER.md) | Proposed v6.2 gaps from the ecosystem review — G-01/G-02/G-07 `ADOPTED in v6.2`; G-23 and G-40 are `DONE` (G-40's verification-read narrow exception was written into the v6.3 body on 2026-12-07); G-41…G-44 were registered on 2026-12-08 as `PROPOSED / NOT APPLIED`; every remaining item carries its own status in the register table, so read that status column rather than assuming `NOT APPLIED`. The register is not a specification amendment |
| [`RELEASE_SCOPE_ERRATUM.md`](RELEASE_SCOPE_ERRATUM.md) | Publication-scope decision record: conflicts with v6.1, already-distributed history, effective conditions, Go/No-Go blockers |
| [`SPEC_ERRATUM_2026-12-13.md`](SPEC_ERRATUM_2026-12-13.md) | Dated, versioned specification erratum: v6.3 → v6.4, correcting the §28.0 column references (G-46). Text correction only — no table, enum, error code, endpoint or MCP tool changed |
| [`DECISION_2026-12-13-01.md`](DECISION_2026-12-13-01.md) | Dated decision record `OGB-DR-2026-12-13-01`: the trust constitution v1.2 disclose-then-list clause does **not** override v6.4 §11.1; trusted-band entries may not be listed publicly first. Status-quo ruling, v6.4 text unchanged |
| [`DECISION_2026-12-13-02.md`](DECISION_2026-12-13-02.md) | Dated decision record `OGB-DR-2026-12-13-02`: first-batch authorisation for the read-only catalogue — keep the public catalogue at zero entries and do local preparation first; no entry is listed and the zero-entry lock stays |
| [`DECISION_2026-12-13-03.md`](DECISION_2026-12-13-03.md) | Dated decision record `OGB-DR-2026-12-13-03`: no counsel is engaged, so erratum items 8 and 9 stay `NOT DONE` and the official repository stays private; no counsel conclusion is fabricated; all other work is unaffected |
| [`RELEASE_SCOPE_ERRATUM_AMENDMENT_2026-12-13.md`](RELEASE_SCOPE_ERRATUM_AMENDMENT_2026-12-13.md) | Dated amendment `OGB-DR-2026-11-29-01-A1`: erratum items 8 and 9 are no longer gates for making the repository public; neither has been performed and the owner accepts the residual risk. Items 10 and 11 still gate publication |
| [`SELF-REVIEW_2026-12-13.md`](SELF-REVIEW_2026-12-13.md) | Engineering self-review of the two questions behind erratum item 8 and the facts behind item 9. **Not legal advice and not counsel review** — it does not close either item; it records the dispute points, the text already in place and what only counsel can answer |
| [`LAUNCH_READINESS_SNAPSHOT.md`](LAUNCH_READINESS_SNAPSHOT.md) | 中文 | 2026-12-05 工程状态快照：只记录已机器验证的事实，未验证一律写「未验证」；不是上线公告，也不是法律意见 |
| [`V6.2_上线前深度解读与回归验证.md`](V6.2_上线前深度解读与回归验证.md) | 中文 | 2026-12-05 v6.2 上线前机器回归记录（可公开）。**注意**：其正文仍写「v6.2 尚未被 Owner 采纳」，而 v6.2 已于 2026-12-05 采纳；按「历史中文报告原文保留」不改写，需另加日期状态注记 |
| [`SPEC_V6.2_DRAFT.md`](SPEC_V6.2_DRAFT.md) | **Release candidate — pending formal adoption, not in force.** Candidate v6.2 wording for the publication boundary, service limits and Agent trust channel. Does not amend v6.1 |
| `NOTICE_HISTORY_DRAFT.md` | **Private working draft — not published in Tier A.** The candidate NOTICE now contains the publication-history wording; counsel review remains a blocker |
| [`landscape/out_of_scope.yaml`](landscape/out_of_scope.yaml) | Machine-readable §29.5 out-of-scope register with `since` / `revisit_at` |
| [`LICENSE-DOCS`](LICENSE-DOCS) | CC BY-SA 4.0 for documentation, specification, copy and logo |

## 3. Chinese historical records — preserved verbatim

**Project rule:** historical audit and batch reports are kept **in their original Chinese**, with a
dated status note at the top where figures could be misread as current. They are not rewritten
into a polished "current state" and not machine-translated, because their value is the evidence
of what was decided at the time. English summaries below are navigation aids only.

| Document | Lang | English summary | Status |
|---|---|---|---|
| [`v6.1对齐实施方案.md`](v6.1对齐实施方案.md) | 中文 | Execution plan for aligning the codebase to specification v6.1, batch by batch | Historic; current status in `ENGINEERING_STATUS.md` |
| [`代码深度审计报告.md`](代码深度审计报告.md) | 中文 | Deep code audit that produced the P0/P1 defect list | Historic; superseded numbers must not be read as current |
| [`深度验证报告.md`](深度验证报告.md) | 中文 | Deep verification of specification consistency and the v6.1 errata | Historic |
| [`审计报告_2026-11-28_复核.md`](审计报告_2026-11-28_复核.md) | 中文 | Re-review of the audit findings | Historic |
| [`第三方审计对照研究.md`](第三方审计对照研究.md) | 中文 | Comparison against 12 third-party P0 findings | Historic; 12/12 regression recorded in the alignment report |
| [`决策记录_Q1-Q4.md`](决策记录_Q1-Q4.md) | 中文 | Four open decisions (protocol version, permission tiers, analytical store, architecture) | Historic; header carries the current-state note. Private-repo address redacted |
| [`批次3-B至5完成报告.md`](批次3-B至5完成报告.md) | 中文 | Completion report for batches 3-B through 5 | Latest batch report; known limitations listed honestly |
| [`错误码迁移映射.md`](错误码迁移映射.md) | 中文 | Error-code migration mapping | Historic; 78/78 codes now machine-checked |
| `代码包原始README.md` | 中文 | README from the original delivered code archive | Private preserved source artifact; excluded from Tier A because its claims are not authoritative |

## 4. Generated / managed files

| Path | Purpose |
|---|---|
| `*.html` (public allowlist (5 pages)), `assets/` | Byte-for-byte Pages copies generated from `site/` by `python scripts/build_site.py`. Public pages are only `index.html`, `spec.html` (short visitor note, not the full specification), `license.html` and `legal.html`. Engineering status, prototypes and the Chinese full text are not copied here; see `internal/README.md`. |
| `.nojekyll` | Required so GitHub Pages serves the assets directory |
| `../brand/` | Brand asset kit: X profile images, previews, portable render tools |
| `../tools/alignment_report.json` | Authoritative full-run alignment report; section runs write separate files |

## 5. Machine-readable & agent layer

Agents should read contracts, not rendered HTML. `../machine/contract-manifest.json` is the
entry point: it lists every resource with its format, stability, completeness, licence,
byte count, `sha256` and stable raw URL. Verify the digest before use.

| Path | Purpose |
|---|---|
| [`../AGENTS.md`](../AGENTS.md) | Guidance for coding agents: status, authority, verification commands, red lines |
| [`../llms.txt`](../llms.txt) | Short link index; discloses that the repository is currently private |
| `../machine/contracts/error-codes.json` | Complete 78 error codes |
| `../machine/contracts/enums.json` | Complete 23 enums with three-way parity asserted |
| `../machine/contracts/mcp-tools.json` | The 7 MCP tool names and protocol contract |
| `../machine/contracts/contract-summary.json` | Verified **counts only**, with an explicit completeness limitation |
| `../machine/contracts/capabilities.json` | What is and is not available today (no live service) |
| `../machine/ecosystem-sources.json` | Non-normative ecosystem source register |
| `../machine/public-manifest.json` | Tier A publication whitelist; carried out on 2026-12-13 through `opengamebase/public` |

Regenerate with `python scripts/build_agent_layer.py`; verify with
`python scripts/check_agent_layer.py`. `python scripts/build_public_snapshot.py <dir>`
produces the trimmed public snapshot, verified by
`python scripts/check_agent_layer.py --snapshot` inside it.

## 6. Language roadmap

1. **Done:** site, README, legal set, community docs and all CI/guard output are English-first;
   Chinese is a full parallel user-facing language on the site and README.
2. **Done:** this index and the non-normative English specification guide make the Chinese
   corpus navigable for English readers.
3. **Not started (independent batch):** reviewed, chapter-by-chapter English translation of the
   specification, with a two-language parity checker. See `SPECIFICATION-en.md` §9.
4. **Not started:** English abstracts for the Chinese historical reports. Their originals stay
   verbatim; abstracts would be added at the top, never substituted.


Generated markdown mirrors of the public visitor pages (index.html.md, legal.html.md, license.html.md, spec.html.md) sit beside the HTML copies produced by scripts/build_site.py. They are mirrors, not the specification body. The fifth public page is 404.html.
