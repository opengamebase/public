# AGENTS.md — working on OpenGameBase

This file is for coding agents and automated assistants reading this repository. It is
**advisory project guidance**, not a contract. The technical specification
`OpenGameBase技术规格书_v6.4_公开版.md` is the single source of truth.

> Last reviewed: 2026-12-13 · Specification v6.4 · Status: **pre-alpha** · Public catalog size: **0**

---

## 1. Read this before doing anything

1. **English is the primary outward and working language.** Chinese is a full parallel
   user-facing language. The v6.4 specification is currently authoritative **in Chinese
   only**; `docs/SPECIFICATION-en.md` is a non-normative English companion, not a
   translation. A reviewed full translation has **not started**.
2. **No hosted service exists.** There is no public API, catalogue, account system, public
   MCP server, sandbox runner, ETL pipeline or hosted database. The public catalog size
   is **0**. The seven frozen MCP tools exist as a **local** reference implementation
   only; do not publish `/.well-known/mcp.json`. The public site at
   `https://opengamebase.com` is a static introduction with an honest empty evidence
   surface, not a UI prototype on the public URL. Interface prototypes live under
   `internal/web/` and are local-only. Every record and number shown in a prototype is
   **sample data** unless explicitly labelled as a verified contract count.
3. **Static alignment is not runtime readiness.** "ALL ALIGNED" means parsed symbols,
   enums, error codes, endpoints, tables and documents match the specification. It does
   not mean anything has been started, deployed or tested end-to-end.
4. **Machine-readable contracts are the canonical input.** Read
   `machine/contract-manifest.json` first, then the files it lists, and verify each
   `sha256`. Do **not** scrape rendered HTML to learn contract facts.
5. **Never fabricate.** No invented catalogue entries, no invented contact addresses, no
   invented audit results. If a source is empty, say so. If a dependency is missing, fail.

---

## 2. Repository map

| Path | What it is |
|---|---|
| `OpenGameBase技术规格书_v6.4_公开版.md` | **Single source of truth**, Chinese, 29 chapters / 13 appendices / 158 RV |
| `docs/SPECIFICATION-en.md` | Non-normative English guide: chapter map, verified numbers, terminology |
| `docs/README.md` | English index covering every `docs/*.md`, including Chinese historical reports |
| `docs/LEGAL.md`, `COPYRIGHT.md`, `PRIVACY.md`, `TERMS.md`, `TRADEMARK.md`, `CONTENT_POLICY.md`, `RISK_ASSESSMENT.md` | Pre-alpha legal and compliance baseline |
| `docs/ECOSYSTEM_TAXONOMY.md` + `machine/ecosystem-sources.json` | Non-normative domain knowledge: category model and verified upstream sources |
| `docs/SPEC_GAP_REGISTER.md` | Proposed v6.2 gaps — **G-23 and G-40 now APPLIED**; the rest NOT APPLIED |
| `docs/RELEASE_SCOPE_ERRATUM.md` | Publication-scope decision record; carried out on 2026-12-13 through `opengamebase/public` |
| `machine/contract-manifest.json` | **Start here for machine data**: paths, formats, stability, sha256, raw URLs |
| `machine/contracts/*.json` | Complete error-code / enum / MCP-tool exports, a counts-only summary, and a capability declaration |
| `machine/public-manifest.json` | Tier A public file manifest (whitelist) |
| `llms.txt` | Short link index for crawlers and assistants |
| `tools/alignment_report.json`, `tools/verify_report.json` | Authoritative full-run reports. Section runs write separate files |
| `apps/`, `packages/`, `tests/` | Reference implementation (private engineering mother copy) |
| `site/`, `docs/*.html` | Public site source (allowlist only) and its byte-for-byte built copies |
| `internal/` | Unpublished surface: architecture notes, withdrawn prototypes, QC candidates, unsent invites, skill drafts. Never copy into `site/` |
| `brand/` | Brand asset kit |
| `scripts/check_*.py`, `tools/verify_*.py`, `tools/check_alignment.py` | Standard-library-only validators |

---

## 3. How to verify a change

The single offline delivery gate is ``make check``. It lives in the engineering mother copy; the published Tier A snapshot carries no Makefile and runs only the two contract-layer checks through ``.github/workflows/contract-ci.yml``. The block below is exactly what
it runs, in Makefile order. Those checks are offline and use the Python standard
library (pytest itself is the exception). The commands from
``scripts/run_trust_pipeline.py`` onward additionally require ``internal/`` and Tier B
files, so a Tier A public snapshot cannot run them.

A local loopback stack is **not** part of ``make check``. After
``make stack-local`` (Postgres on 127.0.0.1:55432, Redis on 127.0.0.1:56379,
Meilisearch and MinIO on loopback only), run ``make test-integration`` or
``make check-local``. Set ``DATABASE_URL_SYNC`` in the gitignored root ``.env``.
Missing environment must fail clearly, not skip. This still does not mean a
public service is running; the public catalog size is 0.


```bash
python tools/verify_spec.py
python tools/verify_imports.py
python scripts/check_error_codes.py
python scripts/check_enums.py
python scripts/check_upstream_repos.py
python tools/check_alignment.py --strict
python scripts/build_site.py --check
python scripts/check_site_ui.py
python scripts/check_public_web.py
python scripts/check_codegen_guard.py
python scripts/check_brand_guard.py
python scripts/check_lockfiles.py
python scripts/check_legal_guard.py
python scripts/check_docs_i18n.py
python scripts/build_agent_layer.py --check
python scripts/check_agent_layer.py
python scripts/lint_internal_skills.py
python scripts/check_waivers.py
python scripts/run_trust_pipeline.py --check
python scripts/run_hash_library.py --check
python scripts/analyze_practice_cases.py --check
python scripts/build_growth_report.py --check
python scripts/validate_agent_trust.py
python scripts/validate_growth.py
python internal/agent-trust/build_profiles.py --batch 5 --check
python internal/agent-trust/build_profiles.py --batch 6 --check
python internal/agent-trust/build_coverage.py --check
python internal/agent-trust/freeze_batch5_evidence.py --check
python -m unittest discover -s tests/unit
python -m pytest tests/unit -q --timeout=300
python -m pytest packages/shared_schemas/tests -q --timeout=60
```

Rules that are not optional:

- **A check that parses nothing is a failure.** Validators have minimum-target and
  empty-parse protections. Never loosen a rule to make a diff disappear; fix the content.
- `scripts/build_agent_layer.py` stamps `generatedOn` as an **export build date**
  (`GENERATED_ON`, Asia/Shanghai), updated when the contract layer is regenerated.
  It is not the specification version date, and `--check` does not advance it.
- A registered L2 schema extension (see `docs/SPEC_GAP_REGISTER.md` G-20 and
  `machine/registered-gaps.json`) may exist in migrations without being in the
  v6.4 table list. Alignment must stay honest: the v6.4 specification lists 40 PG
  tables plus the `addons` first-class table (G-01) and the `source_probes` L2
  extension; do not overstate the authoritative table count, and keep v6.4 as the
  single source of truth.
- `tools/check_alignment.py` is the only command that writes the authoritative
  `tools/alignment_report.json`. Section runs write `alignment_report_<section>.json`.
  Do not let a partial run overwrite the full report.
- `scripts/build_site.py` generates `robots.txt`, `sitemap.xml`, `favicon.ico`,
  `catalog.json` and `catalog.jsonl`, and copies the public allowlist into `docs/`.
  Edit `site/`, never `docs/*.html` or the generated catalog files directly. The
  public `site/llms.txt` is not a copy of the repository-root `llms.txt`.
- `scripts/build_agent_layer.py` regenerates all machine exports, including sha256 values.
  Edit the source data, regenerate, then run `--check`.
- Two independent batches are required when a contract changes: the specification edit,
  then the validator/test updates. Never combine them into a silent relaxation.

---

## 4. Red lines

- Do not claim a service, endpoint, MCP tool or catalogue is live.
- Do not describe static checks as end-to-end or production verification.
- Do not insert placeholder records to make a count pass.
- Do not invent a monitored legal/contact address, a registered copyright agent, a
  trademark registration, or a counsel approval. These are open pre-launch blockers.
- Do not add v6.4-scope concepts to implementation code or README
  (`scripts/check_codegen_guard.py` enforces the word list from specification §18.9).
  This is a **version scope guard**, not a statement about the project's long-term
  direction.
- Do not weaken the long-term open-core commitment or quietly rewrite it. A change to
  publication scope requires a public, dated, versioned erratum — see
  `docs/RELEASE_SCOPE_ERRATUM.md`.
- Do not put VPS host details, panel addresses, private keys, local working paths or
  personal account names into any publishable file.
- Historical Chinese audit reports stay **verbatim**; add a dated status note at the top
  instead of rewriting their numbers into a polished "current state".
- Marketing copy must not advertise unimplemented capabilities (§17.6 / V3-21).

---

## 5. Change workflow

1. A behaviour change is a **specification change first**. Read `GOVERNANCE.md` and
   `CONTRIBUTING.md`.
2. Register a gap in `docs/SPEC_GAP_REGISTER.md` before implementing it.
3. Implement in a dated, independently verifiable batch.
4. Run the full validator set before and after.
5. Record what was **not** done. An honest limitation is more valuable than a green tick.

---

## 6. Reporting channels

- Bugs / questions / security / rights notices / privacy / conduct / legal are routed in
  `SUPPORT.md` and `SECURITY.md`.
- Infringement and removal requests: `docs/COPYRIGHT.md` and the site's `legal.html`.
- A monitored legal mailbox and a registered copyright agent are **not configured**.
  Do not invent one. There is no support SLA.

---

## 7. 中文摘要（给中文协作Agent）

本项目处于 **Pre-alpha**：没有线上 API、目录、账号、对公网提供的 MCP 服务或托管数据库。
公开目录规模为 **0**；冻结的 MCP 工具仅限本地参考实现。决策 `OGB-DR-2026-11-29-01`
（只公开契约）已于 2026-12-13 通过公开仓库 `opengamebase/public` 落地执行，见 `docs/RELEASE_SCOPE_ERRATUM.md`；预备仓库 `opengamebase/opengamebase` 仍为私有。
规格书已于 2026-12-05 采纳 v6.2、2026-12-07 升版至 v6.3、2026-12-13 升版至 **v6.4**：`OpenGameBase技术规格书_v6.4_公开版.md`（中文）是唯一
事实来源；英文是主要对外与协作语言，英文规格书导览是**非规范性**配套，全量审校英译尚未开始。
机器可读契约以 `machine/contract-manifest.json` 为入口，读取后须校验 `sha256`，不要抓 HTML 推断合同事实。
未公开材料在 `internal/`；官网 `site/llms.txt` 不得换成仓库根目录那份 `llms.txt`。

铁律：解析为空即失败、不放宽检查器消 diff、不造数据、不把静态对齐说成运行时可用、
不编造联系邮箱或法律结论、不宣传未实现能力、历史中文审计报告原文保留。
任何行为变更先改规格书，再单独批次改校验器与回归测试，改动前后都跑全套校验。
