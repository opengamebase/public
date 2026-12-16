# Specification Erratum — v6.13 (2026-12-15)

| Field | Value |
|---|---|
| Erratum ID | `OGB-SPEC-ERRATUM-2026-12-15-09` |
| Date | 2026-12-15 (Asia/Shanghai) |
| From | `OpenGameBase技术规格书_v6.12_公开版.md` (adopted 2026-12-15) |
| To | `OpenGameBase技术规格书_v6.13_公开版.md` |
| Gap | G-33: no AI-generation provenance facet exists on a record |
| Status | **ADOPTED — disclosure field; contract counts change** |
| Contract counts | enum types **25 → 26**; RV **158 → 159**; **8 new columns**; tables 41, endpoints 60, error codes 78, MCP tools 7 unchanged |

> This is a **dated, versioned specification erratum**, not a silent edit. It is not legal advice.

## 1. What changed

v6.13 adds an AI-generation **provenance disclosure** facet (G-33). It is a disclosure field, not a
licence facet: the five licence facets of §2.4 answer "which five licence questions must a record
answer", while this facet answers "who or what produced the delivered content". The two MUST NOT
substitute for each other.

- §2.1 gains the native enum `ai_provenance_type` with five values: `human_authored`,
  `ai_assisted_human_refined`, `partially_ai_generated`, `ai_generated`, `undetermined`. §2.1's own
  heading requires native PG ENUM rather than CHECK-constrained strings, so the value set is an enum.
- `games` / `assets` / `skills` / `addons` each gain two columns: `ai_provenance ai_provenance_type
  NOT NULL` and `ai_provenance_scope TEXT NOT NULL DEFAULT ''`. That is 8 columns and **no new table**.
- A rule block after §2.6-bis fixes the semantics and the constraints:
  - the submitter declares the value explicitly and the system MUST NOT infer it from content, author
    name, file features or any heuristic; a missing declaration is recorded as `undetermined`, which
    MUST NOT be read as "not AI-generated";
  - `partially_ai_generated` requires a non-empty `ai_provenance_scope`; `human_authored` and
    `undetermined` require an empty one;
  - a migration backfills existing rows with `undetermined` and an empty scope. That is an honest
    record of "not declared", not a claim, and it is deliberately **not** the G-58 fail-closed
    behaviour because this is not a licence field;
  - the disclosure MUST be visible on the item detail and the public projection, with response names
    `aiProvenance` / `aiProvenanceScope` landing in the same adopting batch as the five camelCase
    facet fields.
- **MUST NOT**: it MUST NOT be a boolean; MUST NOT act as a safety score, quality score, ranking
  weight or recommendation factor; MUST NOT change the §11.1 admission decision; MUST NOT enter the
  §19.6 attribution text; MUST NOT enter the `items` redundant projection, the §3.3 search filters or
  the sort; MUST NOT add a table; and MUST NOT be presented as a legal conclusion or compliance
  opinion for any jurisdiction.
- **RV-2.9** is added, so the RV count moves from 158 to 159.

## 2. Decisions recorded on 2026-12-15

| Question | Decision |
|---|---|
| Boolean or value set | five-value native enum; a boolean is forbidden |
| Partial AI contribution | `partially_ai_generated` plus a mandatory non-empty scope |
| AI-assisted with human refinement | its own value, `ai_assisted_human_refined` |
| Missing declaration | `undetermined`; never inferred, never read as "not AI-generated" |
| Backfill of existing rows | `undetermined` + empty scope; no claim is made |
| Admission effect | none; §11.1 licence and authorisation gates are unchanged |
| Attribution text | excluded; §19.6 is decided by licence facets only |
| Search / sort / `items` projection | excluded |
| Legal framing | a submitter declaration, not legal advice |

## 3. What this erratum does not do

- It adds no table, endpoint, error code or MCP tool.
- It does not change §2.4's five licence facets, §16.2.1, §16.3, §16.3.1, §3.3 or §19.6.
- It does not change the implementation: no column, enum, migration, ORM mapping, validator or test
  exists yet.
- It does not wire the response fields; §3.4 / §3.5 still show the v6.1-compatible shape.
- It does not decide whether any obligation is triggered for any record.
- It does not change `machine/registered-gaps.json`.

## 4. Required follow-up

An **independent batch** adds `ai_provenance_type` to `app/db/enums.py` and to the baseline enum
registry, writes the migration that adds the eight columns and backfills `undetermined`, maps the
columns in the ORM, updates the column-level validator's allowlist, moves the version pointers to
v6.13 and regenerates the contract layer. The Tier A whitelist gains the v6.13 specification and
this erratum in the same batch as the specification, so the published snapshot carries no dangling
link.

## 5. 中文摘要

v6.13 新增 AI 生成**溯源披露**分面（G-33）。它是披露字段，不是许可分面：§2.4 的五许可分面回答「条目必须回答哪五个许可问题」，本分面回答「交付内容由谁、由什么产出」，两者**不得互相替代**。§2.1 新增原生枚举 `ai_provenance_type`，五值 `human_authored` / `ai_assisted_human_refined` / `partially_ai_generated` / `ai_generated` / `undetermined`（§2.1 标题即要求用 PG 原生 ENUM 而非 CHECK 字符串，故取值为枚举）。`games` / `assets` / `skills` / `addons` 各增两列 `ai_provenance`（NOT NULL）与 `ai_provenance_scope`（NOT NULL DEFAULT ''），共 **8 列、不新增表**。规则：提交者**显式声明**，系统**不得**从内容、作者名、文件特征或启发式推断；缺失记 `undetermined`，且**不得**被读作「非 AI 生成」；`partially_ai_generated` 的 scope **必须非空**，`human_authored` / `undetermined` 的 scope **必须为空**；迁移回填既有行一律 `undetermined` + 空 scope（这是「未声明」的如实记录，不是主张，也**不适用** G-58 的失败关闭口径，因为本字段不是许可字段）。**MUST NOT**：不得是布尔；不得作安全分 / 质量分 / 排序权重 / 推荐因子；不得改变 §11.1 准入判定；不得进入 §19.6 署名文案；不得进入 `items` 冗余投影、§3.3 过滤维度或排序；不得新增表；不得表述为任何司法辖区的法律结论或合规意见。新增 **RV-2.9**。**契约计数变化**：枚举类型 25 → **26**，RV 158 → **159**，新增 8 列；表 41、端点 60、错误码 78、MCP 工具 7 不变。实现、迁移与校验器在独立后续批次。
