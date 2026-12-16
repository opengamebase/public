# Specification Erratum — v6.10 (2026-12-15)

| Field | Value |
|---|---|
| Erratum ID | `OGB-SPEC-ERRATUM-2026-12-15-06` |
| Date | 2026-12-15 (Asia/Shanghai) |
| From | `OpenGameBase技术规格书_v6.9_公开版.md` (adopted 2026-12-15) |
| To | `OpenGameBase技术规格书_v6.10_公开版.md` |
| Gap | §3.3 declared `license` as comma-separated and `osi_only=true`, with no defined semantics and no implementation |
| Status | **ADOPTED — query-parameter semantics, no contract count change** |
| Contract counts | unchanged: 41 PG tables, 60 endpoints, 78 error codes, 25 enum types, 7 MCP tools, 158 RV |

> This is a **dated, versioned specification erratum**, not a silent edit. It is not legal advice.

## 1. What changed

§3.3 declared `license` as "comma-separated SPDX ID" with an `osi_only=true` shortcut, but never
defined either, and all three search endpoints implemented a single equality. v6.10 defines:

- `license` takes a comma-separated list with **OR** semantics and matches the **stored value
  as a whole** — an entry whose facet is a restricted expression matches only when the filter value
  equals that expression; there is no per-leaf matching. Each value must be an exact §16.2 SPDX id or
  a §16.2.1 restricted expression; an empty value, an `NC` / `ND` value, an unparseable value or a
  value outside §16.2 returns **422** with the existing `2003 INVALID_FORMAT` — **MUST NOT** be
  silently ignored;
- `osi_only=true` filters on the **code facet** (`license_code`; the legacy `license_spdx`
  redundancy is no longer a filter basis) against the runtime `licenses` table, not a Python
  constant: a single value matches when it is an exact §16.2 id with `is_osi_approved = true`;
  `unlicensed` / `non-free` / `mixed` / `not-applicable` never match; **an entry whose facet is a
  restricted expression never matches either** — the filter layer cannot judge leaf by leaf, so it
  is conservative and **MUST NOT** over-report;
- `/search/games`, `/search/assets`, `/search/skills` and the v6.7 `/search/addons` must behave
  identically, and the
  Meilisearch path must return the same result as the PostgreSQL path (the index must carry
  `licenseCode` as a filterable attribute);
- **MUST NOT** treat an illegal `license` value as "no filter", and **MUST NOT** add a table or
  column for `osi_only`.

The MCP search tools already declare `license` as comma-separated SPDX IDs; their semantics follow
this section when their implementation batch lands.

## 2. Decisions recorded on 2026-12-15

| Question | Decision |
|---|---|
| Multi-value semantics | OR |
| Illegal values | 422 with the existing `2003 INVALID_FORMAT`; never a silent no-op |
| `osi_only` scope | the code facet only; expression entries never match (conservative, no over-report) |
| `license` matching | whole stored value; no per-leaf matching |
| `osi_only` data source | the runtime `licenses` table |
| Filter basis | `license_code`; the legacy `license_spdx` stops being a filter basis |

## 3. What this erratum does not do

- It adds no table, column, enum type, error code, endpoint or MCP tool.
- It does not touch the reference implementation: the three search endpoints still compare a single
  value, and the index still filters on `licenseSpdx`.
- It does not change `machine/registered-gaps.json`.
- It does not resolve G-26, §19.6 expression attribution rendering, or the `engine` multi-value
  parameter, which §3.3 also declares as comma-separated and which is likewise unimplemented.

## 4. Required follow-up

Validators and regression tests move in an **independent batch**: multi-value parsing and
validation, the `osi_only` filter on both paths, `licenseCode` in the index documents and its
filterable attribute, tests for illegal values, and the version pointers to v6.10.

## 5. 中文摘要

本勘误精确化 §3.3 的查询参数语义：`license` 取逗号分隔多值、**OR** 语义，每个值必须是 §16.2 精确 SPDX id 或 §16.2.1 受限表达式；空值、含 NC/ND、无法解析或不在 §16.2 的值返回 **422**（沿用既有 `2003 INVALID_FORMAT`，不新造码），**不得静默忽略**。`osi_only=true` 的判定对象是**代码许可分面**（`license_code`；旧 `license_spdx` 冗余列不再作为过滤依据）：单值须命中 §16.2 中 `is_osi_approved = true` 的精确 id，**受限表达式条目一律不命中**（过滤层无法逐叶判定，保守不命中，不得误报），`unlicensed` / `non-free` / `mixed` / `not-applicable` 一律不命中；数据源是运行期 `licenses` 表。`/search/games`、`/search/assets`、`/search/skills` 与 v6.7 新增的 `/search/addons` 四个接口语义必须一致，Meilisearch 路径与 PostgreSQL 路径结果必须等价（索引须携带 `licenseCode` 并列为可过滤属性）。不得为 `osi_only` 新增表或列。不新增表、列、枚举类型、错误码、端点或 MCP 工具；不触碰参考实现；校验器与回归测试在独立后续批次。
