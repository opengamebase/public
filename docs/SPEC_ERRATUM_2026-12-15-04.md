# Specification Erratum — v6.8 (2026-12-15)

| Field | Value |
|---|---|
| Erratum ID | `OGB-SPEC-ERRATUM-2026-12-15-04` |
| Date | 2026-12-15 (Asia/Shanghai) |
| From | `OpenGameBase技术规格书_v6.7_公开版.md` (adopted 2026-12-15) |
| To | `OpenGameBase技术规格书_v6.8_公开版.md` |
| Gap | `docs/SPEC_GAP_REGISTER.md` G-24, G-25, G-03 |
| Status | **ADOPTED — 8 new columns, no new table, enum type, error code, endpoint or MCP tool** |
| Contract counts | unchanged: 41 PG tables, 60 endpoints, 78 error codes, 25 enum types, 7 MCP tools, 158 RV |

> This is a **dated, versioned specification erratum**, not a silent edit. It is not legal advice.

## 1. What changed

### 1.1 §16.2.1 restricted licence expressions (G-24)

Real repositories ship `MIT OR Apache-2.0`; the §16.2 whitelist is an exact-id list, so the whole
expression was rejected as not-listed. v6.8 admits a **restricted** expression only:

- a facet value is a single leaf, or leaves joined by **one** connector (`OR` **or** `AND`);
- every leaf MUST be an exact §16.2 SPDX id; the expression itself is not an SPDX id;
- mixing `OR` and `AND`, nested parentheses and any other connector (`WITH`, `+`, comma) are
  forbidden, and a parse failure or unknown leaf is rejected with the existing not-listed semantics —
  **no new error code**;
- `OR` means dual licensing (any leaf satisfies the obligation), `AND` means every leaf must be
  satisfied; expressions never cross facets;
- §16.3 keeps its 8 steps and reserved pairs: an expression is expanded into leaves, upstream takes
  "any leaf compatible" (`OR`) or "all leaves compatible" (`AND`), downstream takes the strictest
  result;
- §19.6 renders one line per leaf in written order.

Expressions live in the existing `license_code` / `license_media` / `license_font` columns —
**MUST NOT** add a table or column for them.

### 1.2 Dependency and engine-compatibility metadata (G-25)

`dependencies JSONB` is added to `games` / `assets` / `addons` and its documented shape is
extended on `skills`; `engine_compat JSONB` is added to `games` / `skills` / `addons`.
The shape is fixed in the DDL comments: `[{kind, slug?, versionRange?, required, externalName?,
externalLicense?, accountRequired, notes?}]` and `[{engine, versions:[...]}]`.

### 1.3 Structured distribution destinations (G-03)

`distribution JSONB` is added to `games` / `assets` with `{flathub?, fDroid?, itch?,
playInBrowser?}`. Every value is an **outbound link**; hosting binaries stays forbidden (§11.1,
§29.5).

### 1.4 §11.1 and §16.3 follow the expression rule

§11.1 validates an expression **leaf by leaf**; §16.3 gains an expression note that does not change
its 8 steps.

## 2. Decisions recorded on 2026-12-15

| Question | Decision |
|---|---|
| Where expressions live | in the existing facet columns; no new table or column |
| Expression scope | leaves joined by one connector only; no nesting, no mixed connectors |
| G-26 (distribution unit / required-optional-excluded scopes) | **not written into the body**; registered with a re-open trigger |

## 3. What this erratum does not do

- It adds no table, enum type, error code, endpoint or MCP tool; counts stay 41 / 60 / 78 / 25 / 7 / 158.
- It does not touch the reference implementation: `policy_v61`, `license_compat`, the ORM, the
  migrations and the validators still describe v6.7.
- It does not change `machine/registered-gaps.json`.
- It does not resolve G-26, G-58, G-53, G-54, G-55, G-57 or the §16.3 facet-vector open item.

## 4. Required follow-up

Validators and regression tests move in an **independent batch**: version pointers to v6.8, a
migration for the 8 new columns, ORM mappings, `policy_v61` and `license_compat` expression
support with counter-example tests, and the column gate must stay green.

## 5. 中文摘要

本勘误新增 §16.2.1 受限许可表达式（叶子必须是 §16.2 精确 SPDX id；同一分面内只用一种连接词 OR 或 AND，禁止混用、括号嵌套与其它连接方式；解析失败或含未知叶子按既有未收录口径拒绝，不新造错误码；OR 为双重许可取「任一叶子」，AND 为叠加取「全部叶子」；表达式不跨分面；§16.3 的 8 条与保留组合不变，upstream 取任一/全部、downstream 取最严；§19.6 按叶子逐行渲染；表达式写在现有三列，**不得**新增表或列）。§2.4/§2.5/§2.6/§2.6-bis 新增 8 列：`games` / `assets` / `addons` 的 `dependencies`（skills 已有，扩 schema）、`games` / `skills` / `addons` 的 `engine_compat`、`games` / `assets` 的 `distribution`（全部外链，不得托管二进制）。§11.1 按叶子逐个校验，§16.3 补表达式说明。G-26 按登记册决定暂不写入正文。不新增表、枚举类型、错误码、端点或 MCP 工具；不触碰参考实现；校验器与回归测试在独立后续批次。
