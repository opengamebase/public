# Specification Erratum — v6.7 (2026-12-15)

| Field | Value |
|---|---|
| Erratum ID | `OGB-SPEC-ERRATUM-2026-12-15-03` |
| Date | 2026-12-15 (Asia/Shanghai) |
| From | `OpenGameBase技术规格书_v6.6_公开版.md` (adopted 2026-12-15) |
| To | `OpenGameBase技术规格书_v6.7_公开版.md` |
| Gap | `docs/SPEC_GAP_REGISTER.md` G-04, G-05-e1 |
| Status | **ADOPTED — contract change: +1 endpoint, +6 enum values** |
| Contract counts | endpoints 59 → **60**; `engine_type` values 13 → **19**; unchanged: 41 PG tables, 78 error codes, 25 enum types, 7 MCP tools, 158 RV |

> This is a **dated, versioned specification erratum**, not a silent edit. It is not legal advice.

## 1. What changed

### 1.1 §2.1 `engine_type` grows from 13 to 19 values (G-04)

The v6.2 note recorded that the enum must be extended in the adopting batch and deliberately did not
rewrite the `CREATE TYPE` line. v6.7 does it: `fyrox` / `raylib` / `monogame` / `libgdx` /
`stride` / `armory3d` are added before `other`.

### 1.2 Engine annotations are an application rule, not a new field

A PG ENUM carries no metadata, so the annotations the v6.2 note asked for become normative
application rules: `unity` / `unreal` / `rpgmaker` are **import / filter targets** (not
"open-source engines") and `defold` is **source-available / custom licence**; the "open-source
engine" badge and any "open-source engine" filter label MUST NOT be shown for those four values,
while the engine field itself stays a filter dimension. **MUST NOT** add a table or column to carry
the annotation.

### 1.3 §2.6-bis fixes the template rule (G-05-e1)

The v6.2 boundary note only registered the ambiguity. v6.7 fixes it, fail-closed:

- `game` with `game_kind='template'` requires interactive-gameplay evidence — a gameplay
  description in the README **or** a runnable entry point; without either it MUST NOT be a `game`.
- Everything without that evidence is an `addon` with `addon_kind='template'`.
- The evidence is retained with the submission for reviewer re-checking; no new contract field is
  created for it.

### 1.4 §3.2 gains `GET /api/v1/search/addons`

The v6.2 delivery note contradicted itself (endpoints 59→60 versus "the adopting batch decides").
The decision is: a dedicated endpoint, returning only `item_type='addon'`. Endpoint count 59 → 60.

### 1.5 §16.1 requires the two template kinds to stay distinguishable

`items.item_type` may only be `game` or `addon` for a template; projecting an addon template as a
game (or the reverse) is forbidden, and `/search/games` and `/search/addons` each return only
their own kind.

### 1.6 Closing line corrected

The v6.6 file ended with `文档结束（v6.5 公开版）`; v6.7 ends with its own version. `tools/verify_spec.py`
records `last_line` but does not assert it, so the stale line had passed the gate.

## 2. Decisions recorded on 2026-12-15

| Question | Decision |
|---|---|
| addons search endpoint | new `GET /api/v1/search/addons` (59 → 60) |
| version shape | G-04 and G-05-e1 in one version with one erratum |
| where engine annotations live | §2.1 normative note plus an application badge rule; no new table or column |

## 3. What this erratum does not do

- It adds no table, column, enum **type**, error code or MCP tool.
- It does not touch the reference implementation: `app/db/enums.py`, the migrations, the routes and
  the validators still describe v6.6.
- It does not change `machine/registered-gaps.json`.
- It does not resolve G-58, G-53, G-54, G-55, G-57 or the §16.3 facet-vector open item.

## 4. Required follow-up

Validators and regression tests move in an **independent batch** after this erratum:
`tools/verify_spec.py`, `tools/check_alignment.py`, `scripts/build_agent_layer.py` (which asserts
the endpoint count and must move 59 → 60), the machine exports, `machine/public-manifest.json`,
`tests/unit/test_v62_review_isolation.py`, `tests/unit/test_licenses_seed_alignment.py` and
`tests/unit/test_orm_migration_columns.py` (spec path), plus `app/db/enums.py`, a new migration for
the six enum values, the addons search route and the enum parity test.

## 5. 中文摘要

本勘误完成 §2.1 `engine_type` 枚举增补（13→19，新增 `fyrox` / `raylib` / `monogame` / `libgdx` / `stride` / `armory3d`），并把 v6.2 注记要求的引擎标注落成应用层规范规则（`unity` / `unreal` / `rpgmaker` 为导入或筛选目标、`defold` 为 source-available / custom licence，这四个取值不得展示「开源引擎」徽章或筛选标签；不得为标注新增表或列）。§2.6-bis 的模板歧义定死为「可交互玩法」判定并失败关闭：有玩法证据（README 玩法描述或可运行入口）才可归 `game`（`game_kind='template'`），否则一律归 `addon`（`addon_kind='template'`）。§3.2 新增 `GET /api/v1/search/addons`（端点 59→60），§16.1 要求两类模板在投影与搜索中可区分。另修正 v6.6 末行版本号笔误。不新增表、列、枚举类型、错误码或 MCP 工具；不触碰参考实现；`machine/registered-gaps.json` 未同步；校验器与回归测试在独立后续批次。
