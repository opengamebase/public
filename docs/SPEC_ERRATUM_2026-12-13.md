# Specification Erratum — v6.4 (2026-12-13)

| Field | Value |
|---|---|
| Erratum ID | `OGB-SPEC-ERRATUM-2026-12-13-01` |
| Date | 2026-12-13 (Asia/Shanghai) |
| From | `OpenGameBase技术规格书_v6.3_公开版.md` (adopted 2026-12-07) |
| To | `OpenGameBase技术规格书_v6.4_公开版.md` |
| Gap | `docs/SPEC_GAP_REGISTER.md` G-46 |
| Status | **ADOPTED — text correction only** |
| Contract counts | unchanged: 41 PG tables, 59 endpoints, 78 error codes, 25 enums, 7 MCP tools, 158 RV |

> This is a **dated, versioned specification erratum**, not a silent edit. It is not legal
> advice. It does not change any table, enum, error code, endpoint or MCP tool, so every
> already-counted contract number stays the same.

## 1. What changed

§28.0 「三条不可逾越的红线」 named two columns that do not exist in the specification's own
DDL. The row now names the columns the DDL actually defines.

| | Before (v6.3) | After (v6.4) |
|---|---|---|
| §28.0 「默认不展示」 | `usage_claims.showcase_opt_in` 默认 `false`；作者侧 `items.showcase_opt_in` 默认 `false` | `usage_claims.downstream_showcase_opt_in` 与 `usage_claims.author_showcase_opt_in` 默认 `false`；作者同意**按声明逐条记录**，不是条目级授权 |

## 2. Why the DDL is authoritative

§28.2.1 defines `downstream_showcase_opt_in` and `author_showcase_opt_in`; the
`idx_claims_showcase` index is built on `(state, downstream_showcase_opt_in, author_showcase_opt_in)`;
the `check_showcase_claims` trigger requires both to be `true`; and both §28 endpoint bodies carry
a single `showcaseOptIn` that maps to a different column per endpoint. §16.1 `items` has no
`showcase_opt_in` column. §28.0 was the only outlier.

Adding an item-level column was rejected: it would create two overlapping author switches
(item-level and claim-level) whose disagreement cannot be resolved.

## 3. What this erratum does not do

- It does not create, rename or drop any table or column.
- It does not change the §28.2.1 DDL, the index, the trigger or the endpoint bodies.
- It does not touch the reference implementation. `usage_claims` still lacks the two columns;
  that is G-47, a separate batch.
- It does not resolve G-05-e1 (template classification) or G-47.

## 4. Required follow-up

Validators and regression tests move in an **independent batch** after this erratum.
`machine/contract-manifest.json` `specVersion` follows the specification version; the export
build date is not advanced by this erratum.

## 5. 中文摘要

本勘误把 §28.0 红线表中两处不存在的列名引用，更正为 §28.2.1 DDL 实际定义的
`downstream_showcase_opt_in` 与 `author_showcase_opt_in`，并补一句说明：作者同意按声明逐条
记录，不是条目级授权。不新增、不改名、不删除任何表或列；不改动 §28.2.1 DDL、索引、触发器
与端点契约；不触碰参考实现（`usage_claims` 仍缺这两列，属 G-47 独立批次）。
