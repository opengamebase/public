# AGENTS.md — working on OpenGameBase

This file is for coding agents and automated assistants reading this repository. It is
**advisory project guidance**, not a contract. The technical specification
`OpenGameBase技术规格书_v6.47_公开版.md` is the single source of truth.

> Last reviewed: 2026-12-22 · Specification v6.47 · Status: **pre-alpha** · Public catalog size: **867**

---

## 1. Read this before doing anything

1. **English is the primary outward and working language.** Chinese is a full parallel
   user-facing language. The v6.47 specification is currently authoritative **in Chinese
   only**; `docs/SPECIFICATION-en.md` is a non-normative English companion, not a
   translation. A reviewed full translation has **not started**.
2. **No hosted service exists.** There is no public API, catalogue, account system, public
   MCP server, sandbox runner, ETL pipeline or hosted database. The public catalog size
   is **867**. The eight frozen MCP tools exist as a **local** reference implementation
   only; do not publish `/.well-known/mcp.json`. The public site at
   `https://opengamebase.com` is a static introduction with an honest evidence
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
| `OpenGameBase技术规格书_v6.47_公开版.md` | **Single source of truth**, Chinese, 29 chapters / 13 appendices / 166 RV |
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
public service is running; the public catalog size is 867.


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
python scripts/check_public_catalog_fields.py
python scripts/check_public_catalog_fields.py --self-test
python scripts/check_staged_scope.py --self-test
python scripts/check_codegen_guard.py
python scripts/check_brand_guard.py
python scripts/check_lockfiles.py
python scripts/check_legal_guard.py
python scripts/check_docs_i18n.py
python scripts/build_agent_layer.py --check
python scripts/check_agent_layer.py
python scripts/lint_internal_skills.py
python scripts/check_waivers.py
python scripts/landscape_check.py
python scripts/check_superseded_spec_notes.py
python scripts/check_migration_chain.py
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
python -m pytest packages/ogb-scan/tests -q --timeout=60
python -m pytest packages/ogb-licence-identification/tests -q --timeout=60
python scripts/check_approved_catalog_offline.py
python scripts/check_approved_catalog_offline.py --self-test
```

Rules that are not optional:

- **Stage by path, then declare the whole staged delta.** `git add -- <path>` only keeps
  other *files* out; it cannot keep another session's uncommitted edits inside the *same*
  file out (measured on 2026-12-22: one specification batch swept another session's whole
  in-flight WP-10 edit). Before committing, write `var/staged-scope.txt` (one line per path,
  `<path> +<added> -<deleted>`, or `<path> binary`) and run
  `python scripts/check_staged_scope.py`: it fails on a swept-in file, on a swept-in hunk
  inside a declared file, on a declared path that is not staged, and on an empty stage or
  an empty declaration. `make check` runs its `--self-test`, which proves the checker still
  turns red on all nine deviations.

- **A check that parses nothing is a failure.** Validators have minimum-target and
  empty-parse protections. Never loosen a rule to make a diff disappear; fix the content.
- `scripts/build_agent_layer.py` stamps `generatedOn` as an **export build date**
  (`GENERATED_ON`, Asia/Shanghai), updated when the contract layer is regenerated.
  It is not the specification version date, and `--check` does not advance it.
- A registered L2 schema extension (see `docs/SPEC_GAP_REGISTER.md` G-20 and
  `machine/registered-gaps.json`) may exist in migrations without being in the
  v6.46 table list. Alignment must stay honest: the v6.46 specification lists 40 PG
  tables plus the `addons` first-class table (G-01) and the `source_probes` L2
  extension; do not overstate the authoritative table count, and keep v6.46 as the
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
- Do not add v6.46-scope concepts to implementation code or README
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
公开目录规模为 **867**；冻结的 MCP 工具仅限本地参考实现。决策 `OGB-DR-2026-11-29-01`
（只公开契约）已于 2026-12-13 通过公开仓库 `opengamebase/public` 落地执行，见 `docs/RELEASE_SCOPE_ERRATUM.md`；预备仓库 `opengamebase/opengamebase` 仍为私有。
规格书已于 2026-12-05 采纳 v6.2、2026-12-07 升版至 v6.3、2026-12-13 升版至 **v6.4**：`OpenGameBase技术规格书_v6.4_公开版.md`（中文）是唯一
事实来源；英文是主要对外与协作语言，英文规格书导览是**非规范性**配套，全量审校英译尚未开始。
规格书已于 2026-12-15 升版至 **v6.5**：`OpenGameBase技术规格书_v6.5_公开版.md`（中文）取代 v6.4 成为唯一事实来源，见 `docs/SPEC_ERRATUM_2026-12-15.md`；上一段的升版年表为 2026-12-13 当日状态，未改写。
规格书已于 2026-12-15 稍后升版至 **v6.6**：`OpenGameBase技术规格书_v6.6_公开版.md`（中文）取代 v6.5 成为唯一事实来源，见 `docs/SPEC_ERRATUM_2026-12-15-02.md`；上一段的 v6.5 升版说明为当日较早状态，未改写。
规格书已于 2026-12-15 再升版至 **v6.7**：`OpenGameBase技术规格书_v6.7_公开版.md`（中文）取代 v6.6 成为唯一事实来源，见 `docs/SPEC_ERRATUM_2026-12-15-03.md`；上一段的 v6.6 升版说明为当日较早状态，未改写。
规格书已于 2026-12-15 又升版至 **v6.8**：`OpenGameBase技术规格书_v6.8_公开版.md`（中文）取代 v6.7 成为唯一事实来源，见 `docs/SPEC_ERRATUM_2026-12-15-04.md`；上一段的 v6.7 升版说明为当日较早状态，未改写。
规格书已于 2026-12-15 再升版至 **v6.9**：`OpenGameBase技术规格书_v6.9_公开版.md`（中文）取代 v6.8 成为唯一事实来源，见 `docs/SPEC_ERRATUM_2026-12-15-05.md`；上一段的 v6.8 升版说明为当日较早状态，未改写。
规格书已于 2026-12-15 又升版至 **v6.10**：`OpenGameBase技术规格书_v6.10_公开版.md`（中文）取代 v6.9 成为唯一事实来源，见 `docs/SPEC_ERRATUM_2026-12-15-06.md`；上一段的 v6.9 升版说明为当日较早状态，未改写。
规格书已于 2026-12-15 再升版至 **v6.11**：`OpenGameBase技术规格书_v6.11_公开版.md`（中文）取代 v6.10 成为唯一事实来源，见 `docs/SPEC_ERRATUM_2026-12-15-07.md`——§19.6 接住 §16.2.1 的表达式署名 MUST（按叶子逐行、`OR` 追加固定后缀 `（可任选其一）`、`AND` 逐条列出、首行 = 主分面第一个叶子行、CC0 / Unlicense 注记仅在无任何叶子要求署名时出现）；上一段的 v6.10 升版说明为当日较早状态，未改写。
规格书已于 2026-12-15 又升版至 **v6.12**：`OpenGameBase技术规格书_v6.12_公开版.md`（中文）取代 v6.11 成为唯一事实来源，见 `docs/SPEC_ERRATUM_2026-12-15-08.md`——把 §19.6 的输出行序与注记位置定死（主分面行在前，首行不变式约束第一个署名行，注记作前导行）；上一段的 v6.11 升版说明为当日较早状态，未改写。
规格书已于 2026-12-15 再升版至 **v6.13**：`OpenGameBase技术规格书_v6.13_公开版.md`（中文）取代 v6.12 成为唯一事实来源，见 `docs/SPEC_ERRATUM_2026-12-15-09.md`——新增 AI 生成溯源披露分面（G-33），五值原生枚举、不得是布尔、8 个新列、不新增表；**契约计数变化：枚举类型 25 → 26，RV 158 → 159**；上一段的 v6.12 升版说明为当日较早状态，未改写。
规格书已于 2026-12-15 又升版至 **v6.14**：`OpenGameBase技术规格书_v6.14_公开版.md`（中文）取代 v6.13 成为唯一事实来源，见 `docs/SPEC_ERRATUM_2026-12-15-10.md`——新增 §8.7 SKILL.md frontmatter 可选附加层与包目录契约（G-30），frontmatter 永不替代 §8.1 的任何一节、恰好六个允许键、标准库受限子集、643 条既有记录先出只读盘点；**契约计数变化：RV 159 → 160**；上一段的 v6.13 升版说明为当日较早状态，未改写。
规格书已于 2026-12-15 再升版至 **v6.15**：`OpenGameBase技术规格书_v6.15_公开版.md`（中文）取代 v6.14 成为唯一事实来源，见 `docs/SPEC_ERRATUM_2026-12-15-11.md`——更正 §8.7 的允许键集合（六个 → **七个**，补入 `schema_version`：可选、必须为字符串、不映射任何节、不改变 `SCHEMA_VERSION_MISSING` warning 语义），v6.14 原先把项目既有约定键判为多余键；契约计数不变；上一段的 v6.14 升版说明为当日较早状态，未改写。
规格书已于 2026-12-15 又升版至 **v6.16**：`OpenGameBase技术规格书_v6.16_公开版.md`（中文）取代 v6.15 成为唯一事实来源，见 `docs/SPEC_ERRATUM_2026-12-15-12.md`——裁决 G-62，§8.1 由「七节必填」改为**九节必填**，`## Dependencies` 与 `## Security` 纳入必填表（**收紧而非放宽**），§8.2 骨架同步为九节，§8.7 与第七章请求 schema 措辞同步；实现不改（`skill_md.py` 本就是九节）；契约计数不变；上一段的 v6.15 升版说明为当日较早状态，未改写。
规格书已于 2026-12-15 再升版至 **v6.17**：`OpenGameBase技术规格书_v6.17_公开版.md`（中文）取代 v6.16 成为唯一事实来源，见 `docs/SPEC_ERRATUM_2026-12-15-13.md`——新增 G-31 验证深度分层：六层独立记录、更高层通过不得推断更低层通过、静态检查不得被读作运行验证、四张实体表各增一个 JSONB 列、不新增表与枚举类型；**契约计数变化：RV 160 → 161**；上一段的 v6.16 升版说明为当日较早状态，未改写。
规格书已于 2026-12-15 又升版至 **v6.18**：`OpenGameBase技术规格书_v6.18_公开版.md`（中文）取代 v6.17 成为唯一事实来源，见 `docs/SPEC_ERRATUM_2026-12-15-14.md`——裁决 G-21，§1.2 技术栈锁定更新到**实际栈**（Next.js 15.1.x / FastAPI 0.165.x / Pydantic 2.14.x / SQLAlchemy 2.1.x / Alembic 1.20.x / asyncpg 0.32.x / Meilisearch 1.12 / pytest 9.2 / PostgreSQL `postgres:16`），第九章标题同步，**不降级实现**；契约计数不变；上一段的 v6.17 升版说明为当日较早状态，未改写。
规格书已于 2026-12-15 再升版至 **v6.19**：`OpenGameBase技术规格书_v6.19_公开版.md`（中文）取代 v6.18 成为唯一事实来源，见 `docs/SPEC_ERRATUM_2026-12-15-15.md`——裁决 G-63，§1.2 按实现现状**收窄**（删去实现中不存在的 Tailwind CSS / Jest + Playwright 行、队列行去 RQ），依赖锁定 MUST 改为实际口径（`pyproject.toml` + `uv.lock`，`uv.lock` 为权威 pin，CI 必须按 lockfile 安装）；**不补实现**；契约计数不变；上一段的 v6.18 升版说明为当日较早状态，未改写。
规格书已于 2026-12-15 又升版至 **v6.20**：`OpenGameBase技术规格书_v6.20_公开版.md`（中文）取代 v6.19 成为唯一事实来源，见 `docs/SPEC_ERRATUM_2026-12-15-16.md`——裁决 G-22，第六章末新增 RV-6.1…6.5（采纳 `SPEC_V6.2_DRAFT.md` 附录 D.2 于 2026-11-30 起草的候选措辞），第十五章 P0-4 的验收锚点自此有定义，**不放宽检查器**；**契约计数变化：RV 161 → 166**；上一段的 v6.19 升版说明为当日较早状态，未改写。
规格书已于 2026-12-15 再升版至 **v6.21**：`OpenGameBase技术规格书_v6.21_公开版.md`（中文）取代 v6.20 成为唯一事实来源，见 `docs/SPEC_ERRATUM_2026-12-15-17.md`——裁决 G-54 与 G-55：§16.2 把 `OFL-1.1` 的 OSI 列由 ❌ 更正为 ✅（2026-12-15 实读 OSI 官方清单），并把 `OGA-BY-3.0` / `OGA-BY-4.0` 明确标为**非 SPDX 标识符的项目自有 id**（不删行、不改名）；契约计数不变；上一段的 v6.20 升版说明为当日较早状态，未改写。
规格书已于 2026-12-15 又升版至 **v6.22**：`OpenGameBase技术规格书_v6.22_公开版.md`（中文）取代 v6.21 成为唯一事实来源，见 `docs/SPEC_ERRATUM_2026-12-15-18.md`——裁决 G-65 的规格侧：§12.2 按 `scripts/check_error_codes.py` 的实际行为重写（此前描述两项脚本不做的校验并引用不存在的 `apps/web/src/lib/api-error.ts`），并补上 RV-6.3 / RV-6.5 的日志链 MUST；契约计数不变；上一段的 v6.21 升版说明为当日较早状态，未改写。
规格书已于 2026-12-15 再升版至 **v6.23**：`OpenGameBase技术规格书_v6.23_公开版.md`（中文）取代 v6.22 成为唯一事实来源，见 `docs/SPEC_ERRATUM_2026-12-15-19.md`——**版本标注更正批**，不改变任何契约内容：更正 v6.21 与 v6.22 文末误写的「文档结束（v6.20 公开版）」，两份 README 各 8 处 v6.5 引用改为 v6.23，并把过期的「158 个回归验证点」更正为 166；带日期状态注记一律未改写，改为追加；契约计数不变；上一段的 v6.22 升版说明为当日较早状态，未改写。
规格书已于 2026-12-15 再升版至 **v6.24**：`OpenGameBase技术规格书_v6.24_公开版.md`（中文）取代 v6.23 成为唯一事实来源，见 `docs/SPEC_ERRATUM_2026-12-15-20.md`——§28.5 的 API 契约表按所有者裁决以 §3.2 端点总览与实现为准改写，未实现端点标【预留】，§3.2 新增 `DELETE /api/v1/claims/{claimId}` 与 `POST /api/v1/claims/{claimId}/dispute`（端点 60 → 62），RV-28.2 更正路径、RV-28.7 标【预留】，RV 仍 166；带日期状态注记一律未改写，改为追加；上一段的 v6.23 升版说明为当日较早状态，未改写。
规格书已于 2026-12-15 再升版至 **v6.25**：`OpenGameBase技术规格书_v6.25_公开版.md`（中文）取代 v6.24 成为唯一事实来源，见 `docs/SPEC_ERRATUM_2026-12-15-21.md`——公开墙改读 `showcase_cases`，案例详情与策展台三条端点由【预留】升级为实现行（端点 62 → 65），§4.3 新增 `showcase:curate`（仅 admin），撤回或争议时下架引用案例并写 `incidents` P1；「正在核查」占位与 1 小时 purge 标【预留】；带日期状态注记一律未改写，改为追加；上一段的 v6.24 升版说明为当日较早状态，未改写。
规格书已于 2026-12-15 再升版至 **v6.26**：`OpenGameBase技术规格书_v6.26_公开版.md`（中文）取代 v6.25 成为唯一事实来源，见 `docs/SPEC_ERRATUM_2026-12-15-22.md`——作者收件箱由【预留】升级为实现行（`GET /api/v1/users/me/usage-inbox`，端点 65 → 66），决定动作沿用已实现的 `POST /api/v1/claims/{claimId}/author-confirm`，`claims/mine` 补可选 `?state=`；带日期状态注记一律未改写，改为追加；上一段的 v6.25 升版说明为当日较早状态，未改写。
规格书已于 2026-12-15 再升版至 **v6.27**：`OpenGameBase技术规格书_v6.27_公开版.md`（中文）取代 v6.26 成为唯一事实来源，见 `docs/SPEC_ERRATUM_2026-12-15-23.md`——全量治理视图由【预留】升级为实现行（`GET /api/v1/admin/usage-claims`，admin、`showcase:curate`、含 `evidence`，端点 66 → 67），并写死「唯一允许返回 `evidence` 的对外面、仅 admin」；带日期状态注记一律未改写，改为追加；上一段的 v6.26 升版说明为当日较早状态，未改写。
规格书已于 2026-12-15 再升版至 **v6.28**：`OpenGameBase技术规格书_v6.28_公开版.md`（中文）取代 v6.27 成为唯一事实来源，见 `docs/SPEC_ERRATUM_2026-12-15-24.md`——积分规格定死到可实现（递减 5/4/3/2/1、每条目累计上限 25、`reason` 四个取值、幂等只在 `ref_id` 有值时成立、`action_type` 新增 `claim_confirmed`、排行榜标【预留】），端点不变（67）；带日期状态注记一律未改写，改为追加；上一段的 v6.27 升版说明为当日较早状态，未改写。

规格书已于 2026-12-16 升版至 **v6.29**：`OpenGameBase技术规格书_v6.29_公开版.md`（中文）取代 v6.28 成为唯一事实来源，见 `docs/SPEC_ERRATUM_2026-12-16.md`——把 P2 清单文件反查的**入口形态**定死为【预留】（`POST /api/v1/admin/usage-scan`、admin `showcase:curate`、body `{projectUrl}`；只发 `GET`、只读约定文件名、429/超时/`5030` 即放弃不重试、一次一个仓库、不做批量与全网扫描），RV-28.10 标【预留】、RV-28.11 加带日期注记；**端点不变（67）**，§3.2 未动；带日期状态注记一律未改写，改为追加；上一段的 v6.28 升版说明为当日较早状态，未改写。

规格书已于 2026-12-16 稍后升版至 **v6.30**：`OpenGameBase技术规格书_v6.30_公开版.md`（中文）取代 v6.29 成为唯一事实来源，见 `docs/SPEC_ERRATUM_2026-12-16-02.md`——新增 §28.1.1（P2 的 raw URL 推导：主机表只登记 `github.com` → `raw.githubusercontent.com/{owner}/{repo}/{project_ref}/{file}` 一行，`project_ref` 在 P2 路径上必填、缺省即放弃）与 §28.1.2（robots.txt 程序：取实际要发请求的 authority；`200` 判定、`404`/`410` 放行、其余一律放弃，含 3xx——§28.2.1 禁止跟随重定向），§28.5 的 P2【预留】行 body 增 `projectRef`，RV-28.10 加带日期注记；**端点不变（67）、RV 不变（166）**，§3.2 未动；带日期状态注记一律未改写，改为追加；上一段的 v6.29 升版说明为当日较早状态，未改写。

规格书已于 2026-12-16 再升版至 **v6.31**：`OpenGameBase技术规格书_v6.31_公开版.md`（中文）取代 v6.30 成为唯一事实来源，见 `docs/SPEC_ERRATUM_2026-12-16-03.md`——更正 §28.1 的「默认状态」列（G-69）：表头改为「默认 `origin` / `state`」，三行按 §28.2.1 的 DDL 与 §28.3 的状态机改写为 P1 `origin='self_declared'` / `state='pending_author'`、P2 `origin='manifest'` / `state='pending_author'`、P3 `origin='fingerprint'` 且**不建对外可见状态**（§28.3 写明 fingerprint 只入内部复核队列，迁移表的 `— → pending_author` 只适用 P1/P2），并新增一条 MUST：取值必须来自 `claim_origin` / `claim_state` 两个枚举；**未新增、删除或重命名任何枚举值，端点不变（67）、RV 不变（166）**，§3.2 未动；带日期状态注记一律未改写，改为追加；上一段的 v6.30 升版说明为当日较早状态，未改写。

规格书已于 2026-12-16 又升版至 **v6.32**：`OpenGameBase技术规格书_v6.32_公开版.md`（中文）取代 v6.31 成为唯一事实来源，见 `docs/SPEC_ERRATUM_2026-12-16-04.md`——只在 §28.1.1 追加一条带日期注记，记录 G-70 的推导与 robots 判定**已实现**（`app/services/ogb_raw_url.py` / `ogb_robots.py`，闸门接进 `manifest_fetch.py`），并写明入口端点 §28.5 仍是【预留】、抓取层仍无调用方；**端点不变（67）、RV 不变（166）**，§3.2 未动；带日期状态注记一律未改写，改为追加；上一段的 v6.31 升版说明为当日较早状态，未改写。

规格书已于 2026-12-16 再升版至 **v6.33**：`OpenGameBase技术规格书_v6.33_公开版.md`（中文）取代 v6.32 成为唯一事实来源，见 `docs/SPEC_ERRATUM_2026-12-16-05.md`——**G-68 规格细化批**：把 P2 转正前必须先定的八项写死进 §28.5 的【预留】行（`claimer_id` 可空且禁哨兵值、P2 不写 `notified_at`、放弃一律 200 + 空结果 + 机器可读原因、幂等计入 `skipped`、响应体、`declarant_subject` 写 NULL、不写 `submission_events`、`project_repo_host` 必填），并在 §28.3 追加一条带日期注记；**端点仍不存在、端点计数仍为 67、不做迁移、不改任何代码**，§3.2 未动；带日期状态注记一律未改写，改为追加；上一段的 v6.32 升版说明为当日较早状态，未改写。
规格书已于 2026-12-16 再升版至 **v6.34**：`OpenGameBase技术规格书_v6.34_公开版.md`（中文）取代 v6.33 成为唯一事实来源，见 `docs/SPEC_ERRATUM_2026-12-16-06.md`——**G-57 的规格侧**：§16.3 的 `license_compatibility.compatible` 去掉 `NOT NULL`，使第 8 条的 `compat=null` 可被存储，并在 DDL 注释里补上此前遗漏的 `reason_code` 取值 `'same'`；**无新增表、列、枚举类型、错误码、端点、MCP 工具、权限项或 RV，不做迁移**；契约计数不变（41 表 / 67 端点 / 78 错误码 / 26 枚举类型 / 7 MCP 工具 / 166 RV）；带日期状态注记一律未改写，改为追加；上一段的 v6.33 升版说明为当日较早状态，未改写。
规格书已于 2026-12-16 再升版至 **v6.35**：`OpenGameBase技术规格书_v6.35_公开版.md`（中文）取代 v6.34 成为唯一事实来源，见 `docs/SPEC_ERRATUM_2026-12-16-07.md`——**G-53 的规格侧**：§16.2 的 `licenses.is_fsf_free` 由 `BOOLEAN NOT NULL DEFAULT FALSE` 改为 `BOOLEAN`，三态语义为 TRUE = 已取得正面来源且该来源判定为自由软件、FALSE = 已取得来源且该来源判定为非自由、NULL = 未取得正面来源；**无新增表、列、枚举类型、错误码、端点、MCP 工具、权限项或 RV，不做迁移**；契约计数不变（41 表 / 67 端点 / 78 错误码 / 26 枚举类型 / 7 MCP 工具 / 166 RV）；带日期状态注记一律未改写，改为追加；上一段的 v6.34 升版说明为当日较早状态，未改写。
规格书已于 2026-12-16 再升版至 **v6.36**：`OpenGameBase技术规格书_v6.36_公开版.md`（中文）取代 v6.35 成为唯一事实来源，见 `docs/SPEC_ERRATUM_2026-12-16-08.md`——**G-09 的规格侧**：§14.3「关键测试用例清单（节选，必须实现）」的许可准入片段此前指向不存在的 `app.services.license_policy` / `classify` / `Admission` 与 `apps/api/tests/test_license_policy.py`，本版按真实的 `app.core.licensing.policy_v61` / `evaluate_license` / `PolicyVerdict` 与 `tests/unit/test_policy_v61.py` 改写，并补上真实签名要求的 `kind` / `asset_type` 参数；14 行取值已逐行只读实跑核对；**无新增表、列、枚举类型、错误码、端点、MCP 工具、权限项或 RV，不做迁移**；契约计数不变（41 表 / 67 端点 / 78 错误码 / 26 枚举类型 / 7 MCP 工具 / 166 RV）；带日期状态注记一律未改写，改为追加；上一段的 v6.35 升版说明为当日较早状态，未改写。
规格书已于 2026-12-16 再升版至 **v6.37**：`OpenGameBase技术规格书_v6.37_公开版.md`（中文）取代 v6.36 成为唯一事实来源，见 `docs/SPEC_ERRATUM_2026-12-16-09.md`——**§28.3 后半句的【预留】化**：把「30 天未处理 → 自动 `rejected` 并记 `auto_reason=expired`」从 MUST 移入【预留】，写明三项理由（无调度器、起算时刻未定义、`usage_claims` 无 `auto_reason` 列）与转正条件；**这是一次 MUST 的收窄，不是澄清**；无新增表、列、枚举类型、错误码、端点、MCP 工具、权限项或 RV，不做迁移；契约计数不变（41 表 / 67 端点 / 78 错误码 / 26 枚举类型 / 7 MCP 工具 / 166 RV）；带日期状态注记一律未改写，改为追加；上一段的 v6.36 升版说明为当日较早状态，未改写。
规格书已于 2026-12-16 再升版至 **v6.38**：`OpenGameBase技术规格书_v6.38_公开版.md`（中文）取代 v6.37 成为唯一事实来源，见 `docs/SPEC_ERRATUM_2026-12-16-10.md`——**G-11 的规格侧**：§29.1 对标集刷新，新增 `asOf` 列、第 4 行由 `Godot AssetLib` 换为 `Godot Asset Store`、新增第 13–21 行共 9 个来源并附两条带日期注记；`asOf` 取来源登记的 `provenance.verifiedOn`（2026-11-29），该登记的 `projectReverified` 为 `false`，故新增行里的数字标注为来源自述而非项目审计结果，第 1–3、5–12 行为 `—`（不补录本批未发生的复核）；**无新增表、列、枚举类型、错误码、端点、MCP 工具、权限项或 RV，不做迁移**；契约计数不变（41 表 / 67 端点 / 78 错误码 / 26 枚举类型 / 7 MCP 工具 / 166 RV）；带日期状态注记一律未改写，改为追加；上一段的 v6.37 升版说明为当日较早状态，未改写。
规格书已于 2026-12-16 再升版至 **v6.39**：`OpenGameBase技术规格书_v6.39_公开版.md`（中文）取代 v6.38 成为唯一事实来源，见 `docs/SPEC_ERRATUM_2026-12-16-11.md`——**G-41…G-44 的规格侧**：四张实体表各增一列 `record_facets JSONB NOT NULL DEFAULT '{}'`（4 列、不新增表），新增 §2.6-ter 固定六个 facet 的形状与三条 MUST；`state` 三值与 `evidenceType` 五值均为 **JSON 内受限值集，不新增 PG 原生 ENUM**，枚举类型数仍为 26；`value` 为自由文本或 `null`，**不得枚举化**；既有 36 格中 20 格为 `null`、其中 19 格无状态字段，**无法从既有数据归类**，必须重新读许可页，不得回填；**无新增表、枚举类型、错误码、端点、MCP 工具、权限项或 RV，不做迁移**；契约计数不变（41 表 / 67 端点 / 78 错误码 / 26 枚举类型 / 7 MCP 工具 / 166 RV）；带日期状态注记一律未改写，改为追加；上一段的 v6.38 升版说明为当日较早状态，未改写。
规格书已于 2026-12-16 再升版至 **v6.40**：`OpenGameBase技术规格书_v6.40_公开版.md`（中文）取代 v6.39 成为唯一事实来源，见 `docs/SPEC_ERRATUM_2026-12-16-12.md`——**G-71 的引用规范化**：§29.2 能力矩阵「我们」列的 8 个模糊引用（`5.x` / `19.x` / `20.x` / `23.x` / `24.x` / `26.x` / `27.x` / `28.x`）改为精确小节号、2 行无引用的行补上章节与端点引用，规范化后 17 行「我们 ✅」各有至少一个可机械验证的引用；三处发现如实记录（原 `5.x` 指向的第五章不含这些概念、本表「不可变版本 + 版本撤销」与 §29.3 的落后清单矛盾、`yanked` 在规格正文零实现），**未改动任何 ✅ 标记**；`docs/landscape/out_of_scope.yaml` 的 `spec_version` 由 `v6.1` 改为 `v6.39`；**无新增表、列、枚举类型、错误码、端点、MCP 工具、权限项或 RV，不做迁移**；契约计数不变（41 表 / 67 端点 / 78 错误码 / 26 枚举类型 / 7 MCP 工具 / 166 RV）；带日期状态注记一律未改写，改为追加；上一段的 v6.39 升版说明为当日较早状态，未改写。
规格书已于 2026-12-16 再升版至 **v6.41**：`OpenGameBase技术规格书_v6.41_公开版.md`（中文）取代 v6.40 成为唯一事实来源，见 `docs/SPEC_ERRATUM_2026-12-16-13.md`——**§29.2 的行拆分**：原「不可变版本 + 版本撤销」一行把两件状态不同的事合并标 ✅，本版拆成「内容寻址（不可变对象）」✅（引用 19.2 / 20.3 / 24.5，确有实现）与「版本撤销 `yanked`」🟡（与 §29.3 的 P2 落后项、§29.5 的延后 v1.1 一致）；矩阵由 20 行变为 21 行，**「我们 ✅」计数不变（17）**；对标方三列沿用原合并值、**未分别核对**，不补录未发生的复核；`scripts/landscape_check.py` 已加入 `make check` 门禁（30 条）；**无新增表、列、枚举类型、错误码、端点、MCP 工具、权限项或 RV，不做迁移**；契约计数不变（41 表 / 67 端点 / 78 错误码 / 26 枚举类型 / 7 MCP 工具 / 166 RV）；带日期状态注记一律未改写，改为追加；上一段的 v6.40 升版说明为当日较早状态，未改写。
规格书已于 2026-12-16 再升版至 **v6.42**：`OpenGameBase技术规格书_v6.42_公开版.md`（中文）取代 v6.41 成为唯一事实来源，见 `docs/SPEC_ERRATUM_2026-12-16-14.md`——**Smithery 定位过时的更正**：§29.1 第 7 行的 category 由「MCP 托管」改为「MCP 目录（Arcade 旗下）」、关系列注明代理与托管身份已于 2026-10-31 关闭、`asOf` 记 2026-12-16；§29.3 的 P3「远程托管网关」参照标注为已失效且不另找参照；§29.2 / §29.5 / 附录 L 的 Smithery 引用不改；**无新增表、列、枚举类型、错误码、端点、MCP 工具、权限项或 RV，不做迁移**；契约计数不变（41 表 / 67 端点 / 78 错误码 / 26 枚举类型 / 7 MCP 工具 / 166 RV）；带日期状态注记一律未改写，改为追加；上一段的 v6.41 升版说明为当日较早状态，未改写。
规格书已于 2026-12-16 再升版至 **v6.43**：`OpenGameBase技术规格书_v6.43_公开版.md`（中文）取代 v6.42 成为唯一事实来源，见 `docs/SPEC_ERRATUM_2026-12-16-15.md`——**G-21 的规格侧二次更正**：§1.2 前端框架行由 `Next.js 15.1.x` 改为 `15.x`（`package-lock.json` 为权威 pin，当前 15.5.29），并新增一条 MUST（表内声明的模式必须命中权威来源的解析值，不作精确相等比较）；成因是 v6.18 取值来自 `package.json` 区间而非 lock 解析值；同次实测的 G-72 / G-73 / G-74 只登记不裁决；**无新增表、列、枚举类型、错误码、端点、MCP 工具、权限项或 RV，不做迁移**；契约计数不变（41 表 / 67 端点 / 78 错误码 / 26 枚举类型 / 7 MCP 工具 / 166 RV）；带日期状态注记一律未改写，改为追加；上一段的 v6.42 升版说明为当日较早状态，未改写。
规格书已于 2026-12-16 再升版至 **v6.44**：`OpenGameBase技术规格书_v6.44_公开版.md`（中文）取代 v6.43 成为唯一事实来源，见 `docs/SPEC_ERRATUM_2026-12-16-16.md`——**G-31 的 `runtime_verification` MUST 收窄**：v6.17 的 MUST 与 RV-2.10 都约束该字段，但它在四张实体表 DDL 里没有列、在 `apps/api` 里零命中，只存在于内部采用模型，因此这条 MUST 在契约层无法执行；本版按「收窄规格、不补实现」（同 G-63 先例）改为条件句，RV-2.10 同步收窄而 RV 总数仍为 166；**无新增表、列、枚举类型、错误码、端点、MCP 工具、权限项或 RV，不做迁移**；契约计数不变（41 表 / 67 端点 / 78 错误码 / 26 枚举类型 / 7 MCP 工具 / 166 RV）；带日期状态注记一律未改写，改为追加；上一段的 v6.43 升版说明为当日较早状态，未改写。
规格书已于 2026-12-16 再升版至 **v6.45**：`OpenGameBase技术规格书_v6.45_公开版.md`（中文）取代 v6.44 成为唯一事实来源，见 `docs/SPEC_ERRATUM_2026-12-16-17.md`——**G-80 的 RV-28.9【预留】化**：RV-28.9 要求 P3 指纹扫描受 `USAGE_SCAN_ENABLED` 开关控制、只对已关联仓库发请求并带网络调用白名单断言；2026-12-16 只读实测该开关在 `apps/api` 零命中、`fingerprint_check()` 无调用方、项目无调度器、全仓无任何代码为声明抓取仓库文件、无任何代码创建 `origin='fingerprint'`、无内部复核队列，因此该 RV 按字面不可验收；本版按 v6.29 / v6.37 先例标【预留】并写明五项缺失与转正条件；**这是一次收窄，不是放宽**；**无新增表、列、枚举类型、错误码、端点、MCP 工具、权限项或 RV，不做迁移**；契约计数不变（41 表 / 67 端点 / 78 错误码 / 26 枚举类型 / 7 MCP 工具 / 166 RV）；带日期状态注记一律未改写，改为追加；上一段的 v6.44 升版说明为当日较早状态，未改写。
机器可读契约以 `machine/contract-manifest.json` 为入口，读取后须校验 `sha256`，不要抓 HTML 推断合同事实。
未公开材料在 `internal/`；官网 `site/llms.txt` 不得换成仓库根目录那份 `llms.txt`。

铁律：解析为空即失败、不放宽检查器消 diff、不造数据、不把静态对齐说成运行时可用、
不编造联系邮箱或法律结论、不宣传未实现能力、历史中文审计报告原文保留。
任何行为变更先改规格书，再单独批次改校验器与回归测试，改动前后都跑全套校验。

规格书已于 2026-12-18 升版至 **v6.46**：`OpenGameBase技术规格书_v6.46_公开版.md`（中文）取代 v6.45 成为唯一事实来源，见 `docs/SPEC_ERRATUM_2026-12-18.md` 与 `docs/DECISION_2026-12-18-01.md`——按所有者 2026-12-18 授权采纳两项政策：§11.1 新增「公开许可即收录授权」、§25.0 与 §11.5 新增「system reviewer（自动审核员）」，**原「自动通过永远不做」条款据此修订，这是一次对既有绝对禁止的放宽，不是澄清**；RV-25.6 不变（approved 仍必须有一条 reviews 记录）；**无新增表、列、枚举类型、枚举值、错误码、端点、MCP 工具、权限项或 RV，不做迁移**；契约计数不变（41 表 / 67 端点 / 78 错误码 / 26 枚举类型 / 7 MCP 工具 / 166 RV）；**本批只改规格与设计，不写实现代码**；带日期状态注记一律未改写，改为追加。

决策记录 `docs/DECISION_2026-12-19-01.md`（2026-12-19，ADOPTED）已取代 `docs/DECISION_2026-12-13-01.md` 第 2 节与第 4 节的两项约束：
**可信带条目可以进入公开目录**，授权依据仍是 §11.1 的「公开许可即收录授权」（许可证即作者意志，不新增授权来源），
并须通过 §16.2 白名单门、重新取证、与公开许可路径同一套质量门，且**必须显著标明尚未获得作者授权、如实展示信任档位与授权状态**。
见 `docs/SPEC_ERRATUM_2026-12-19.md` 与 §11.1 新增条款。**该批只改规格与文档**；校验器与回归的新口径属独立批次（登记为 G-87），
不得只删除旧断言而不给出新口径的回归测试。契约计数不变（41 表 / 67 端点 / 78 错误码 / 26 枚举类型 / 7 MCP 工具 / 166 RV）。
规格书已于 2026-12-22 升版至 **v6.47**：`OpenGameBase技术规格书_v6.47_公开版.md`（中文）取代 v6.46 成为唯一事实来源，见 `docs/SPEC_ERRATUM_2026-12-22-03.md` 与 `docs/DECISION_2026-12-22-03.md`——**WP-10 的第 8 个 MCP 工具**：§7.1 工具清单由 7 个扩为 **8 个**，新增 `ogb_list_types`（列出过滤字段的合法取值与本地公开目录计数，不调用 `api`、不写使用审计账本与本地 receipts），§7.3 给出它的 inputSchema / outputSchema 与六条契约 MUST，RV-7.1 的计数由 7 改为 8；**不新增任何 HTTP 端点**（§3.2 仍为 67 个端点）、错误码、枚举类型、枚举值、表、列、权限项，**不新增 RV**（RV 总数仍为 166），不做迁移；契约计数 41 表 / 67 端点 / 78 错误码 / 26 枚举类型 / **8 MCP 工具** / 166 RV；带日期状态注记一律未改写，改为追加。
