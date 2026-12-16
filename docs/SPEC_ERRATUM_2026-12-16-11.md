# Specification Erratum — v6.39 (2026-12-16)

| Field | Value |
|---|---|
| Erratum ID | `OGB-SPEC-ERRATUM_2026-12-16-11` |
| Date | 2026-12-16 (Asia/Shanghai) |
| From | `OpenGameBase技术规格书_v6.38_公开版.md` (adopted 2026-12-16) |
| To | `OpenGameBase技术规格书_v6.39_公开版.md` |
| Subject | G-41…G-44 — six record-level facets land as one JSONB column on four entity tables |
| Status | **ADOPTED — specification side only; no MUST is narrowed, relaxed or removed** |
| Contract counts | 41 PG tables, 67 endpoints, 78 error codes, **26 enum types (unchanged)**, 7 MCP tools, 166 RV |

> This is a **dated, versioned specification erratum**, not a silent edit. It is not legal advice.

## 1. What the four gaps asked for

G-41 (weights licence and generated-output rights cannot be expressed by one licence field),
G-42 (territory restrictions have no field), G-43 (scale thresholds that trigger a separate
licence have no field) and G-44 (use inside a product versus redistribution of the assets
themselves, plus a site label that can contradict its licence page).

The register's proposed direction named six record-level facets — `weights_license`,
`output_rights`, `territory_restriction`, `usage_threshold`, `model_improvement_ban` and
`redistribution_as_asset` — each carrying an explicit `verified` / `unverified` state plus an
evidence pointer, and stated plainly that none of them is a contract field today.

## 2. What changed

**One JSONB column on four tables.** `games`, `assets`, `skills` and `addons` each gain
`record_facets JSONB NOT NULL DEFAULT '{}'` — **4 columns, no new table**.

**A new §2.6-ter** fixes the shape: all six keys MUST be present (a missing key is a parse
failure, not an omission); each key carries exactly `value`, `state`, `evidenceType` and
`evidence`.

**`state` is a three-value set** — `not_applicable` / `unverified` / `verified`. **`evidenceType`
is a five-value set** — `label` / `licence_page` / `api` / `readme` / `none`. Both are
**JSON-internal restricted value sets, not PostgreSQL native ENUMs**, following the same
approach as `machine/contracts/verification-record.json`'s five-value `status`. **The enum type
count therefore stays 26.**

**`value` is free text or null and MUST NOT be enumerated.** The observed values range from a
licence id to a territory list to a monthly-active-user threshold; an enum would contradict the
evidence.

**Three MUSTs.** (1) A record whose `evidenceType` is `label` MUST NOT be the basis of any
licence conclusion; conclusions must come from `licence_page`, `api` or `readme`. (2) `state`
`not_applicable` MUST carry evidence that the clause does not exist, and its `evidenceType` MUST
NOT be `none` or `label`. (3) When no evidence can be produced, the record MUST be
`state=unverified`, `value=null`, `evidenceType=none`; inferring `not_applicable` from a site
label or metadata is forbidden.

## 3. Why the JSONB column rather than separate columns

The specification already made this decision once. §2.5's change note records that v1.0 split
`resolution` / `polygon_count` / `duration_seconds` into three columns, which produced
「大量 NULL 且无法扩展」, and that the fix was `extra JSONB` with Pydantic discriminated
validation. The read-only inventory of the 2026-12-08 reference data found **20 of 36 cells
null (56%)** — the same shape. Separate columns would cost 52–72 columns across four tables.

## 4. The classification rule for the existing nulls

The reference data holds 6 models × 6 facets = 36 cells: 20 `null`, 2 whose value string itself
reads `unverified`, and 14 with a value. **Only `weights_license` carries a state field**
(`weights_license_verified`); the other five facets have none, so **19 of the 20 nulls cannot be
classified from the existing data** — `null` may mean the clause does not exist or that it was
never checked, and the two cases are identical in the data. §2.6-ter states the rule: such cells
MUST be re-read from the licence page; they are not back-filled.

## 5. What this erratum does not do

- It adds **no table, no enum type, no enum value, no error code, no endpoint, no MCP tool, no
  permission and no RV**. Counts stay 41 / 67 / 78 / **26** / 7 / 166.
- It changes **no code** and makes **no migration**. The migration, ORM mapping, Pydantic
  discriminated validation and regression are a separate implementation batch.
- It does **not** move the version pointers; every validator and document still reads v6.38.
- It does not touch `machine/registered-gaps.json`, which still records G-41…G-44 as
  `PROPOSED_NOT_APPLIED`.
- `machine/contracts/record-facets.json` declares the shape. No validator enforces it at runtime
  and no implementation reads it.

## 6. 中文摘要

v6.39 是 G-41…G-44 的规格侧：`games` / `assets` / `skills` / `addons` 四张表各增一列
`record_facets JSONB NOT NULL DEFAULT '{}'`（**4 列，不新增表**），新增 §2.6-ter 固定形状——六个键**必须全部存在**
（缺一个即解析失败，不得以省略表达不适用），每个键恰为 `value` / `state` / `evidenceType` / `evidence` 四个字段。
`state` 三值（`not_applicable` / `unverified` / `verified`）与 `evidenceType` 五值（`label` / `licence_page` / `api` /
`readme` / `none`）均为 **JSON 内受限值集，不是 PG 原生 ENUM**（与 `verification-record.json` 的 `status` 五值同一做法），
**枚举类型数仍为 26**。`value` 为自由文本或 `null`，**不得枚举化**——实证值从许可 id 到地域列表到月活阈值各不相同。
三条 MUST：①`evidenceType` 为 `label` 的记录**不得**作为任何许可结论的依据；②`not_applicable` **必须**有证据且 `evidenceType` 不得为 `none` 或 `label`；
③无法提供证据时一律 `state=unverified` + `value=null` + `evidenceType=none`，**禁止**从站点标签推断 `not_applicable`。
既有 36 格中 20 格为 `null`、其中 19 格无状态字段，**无法从既有数据归类**，必须重新读许可页，不得回填。
**未新增任何错误码、端点、MCP 工具、权限项或 RV，不做迁移**；契约计数 41 表 / 67 端点 / 78 错误码 / 26 枚举类型 / 7 MCP 工具 / 166 RV。
**本勘误不移动版本指针**，指针批为下一批；实现批（迁移、ORM、Pydantic 判别式校验、回归）为独立后续批次。
v6.38 文件顶部加历史版本注记，**正文未改写**。
