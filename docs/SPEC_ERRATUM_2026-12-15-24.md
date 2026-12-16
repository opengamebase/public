# Specification Erratum — v6.28 (2026-12-15)

| Field | Value |
|---|---|
| Erratum ID | `OGB-SPEC-ERRATUM_2026-12-15-24` |
| Date | 2026-12-15 (Asia/Shanghai) |
| From | `OpenGameBase技术规格书_v6.27_公开版.md` (adopted 2026-12-15) |
| To | `OpenGameBase技术规格书_v6.28_公开版.md` |
| Gap | §28.6 could not be implemented as written: the decrement rule was undefined, §2.11's `reason` values did not cover any §28.6 event, `action_type` had no value for the §28.3 `submission_events` side effect, `uq_points_dedup` sits on a nullable `ref_id`, and the leaderboard carrier of §21.4 does not exist |
| Status | **ADOPTED — points specification fixed; `action_type` gains one value** |
| Contract counts | 41 PG tables, 67 endpoints, 78 error codes, 26 enum types (`action_type` values 10 → **11**), 7 MCP tools, 166 RV |

> This is a **dated, versioned specification erratum**, not a silent edit. It is not legal advice.

## 1. What changed

**§2.11.** `reason` gains the four §28.6 values (`claim_confirmed_downstream`, `claim_confirmed_author`,
`case_published_downstream`, `case_published_author`). A dated note records that `uq_points_dedup` sits on a
nullable `ref_id`, so idempotency only holds when `ref_id` is always set — which the four events do
(`ref_type` `claim` / `case`, `ref_id` claim id / case id).

**§2.x.** `action_type` gains `claim_confirmed`. The enum **type** count stays 26.

**§28.3.** The `pending_author → confirmed` side effect now says exactly what is written: one
`submission_events` row with `action='claim_confirmed'` and `meta` carrying `claimId` / `itemType` /
`entityId`, plus the §28.6 points.

**§28.6.** The decrement is fixed: within one (`project_url` + item) pair the 1st…5th confirmed claim
scores +5/+4/+3/+2/+1, and one user's cumulative cap per item is +25 (summed across projects). Three MUSTs
pin the `reason` / `ref_type` / `ref_id` values, the once-only case points, and mark the 「案例分单独一列」
leaderboard column 【预留】 because §21.4's `/contributors` does not exist — **no endpoint is added**.

## 2. Decisions recorded on 2026-12-15

| Question | Decision |
|---|---|
| Decrement rule | +5/+4/+3/+2/+1 within one (project + item) pair, cumulative cap +25 per item |
| Leaderboard carrier | 【预留】 — no new endpoint in this batch |
| `submission_events` action | new `action_type` value `claim_confirmed` |
| `ref_type` column | the implementation gains the column (new migration + ORM); the specification keeps it |
| `users.points` synchronisation | inside the service transaction (decided earlier, implemented in the next batch) |

## 3. What this erratum does not do

- It changes **no code**. The points writer, the `ref_type` column, the `action_type` value in
  `enums.py` and in a migration, and the `submission_events` write all land in the next batch; until then
  `scripts/check_enums.py` still reads v6.27 and stays green, and the enum parity check must be re-run
  when the pointers move.
- It adds no endpoint, table, column, error code, MCP tool, permission or RV, and changes no RV count.
- It does not implement the leaderboard, and it does not prove anything at runtime: no migration was executed.

## 4. 中文摘要

v6.28 把积分规格定死到可实现。**问题**：§28.6 的递减规则没写算法；§2.11 的 `reason` 取值不覆盖任何 §28.6 事件；
`action_type` 没有可用的值来写 §28.3 要求的 `submission_events`；`uq_points_dedup` 建在可空的 `ref_id` 上；
§21.4 的排行榜端点不存在。**改动**：§2.11 的 `reason` 增加四个 §28.6 取值，并加注记说明「幂等只在 `ref_id` 始终有值时
成立」，四类事件一律写 `ref_type`（`claim` / `case`）与 `ref_id`；`action_type` 新增 `claim_confirmed`（**枚举类型数仍为 26**）；
§28.3 写清作者确认时写的那条 `submission_events`（`action='claim_confirmed'`、`meta` 带 `claimId` / `itemType` / `entityId`）；
§28.6 定死递减算法——同一（`project_url` + 条目）下第 1…5 条被确认的声明分别 +5/+4/+3/+2/+1，同一用户对同一条目累计上限
+25（跨项目合计）——并新增三条 MUST（`reason` / `ref_type` / `ref_id` 取值、案例上墙只记一次且不扣分、排行榜「案例分单独一列」
标【预留】）。**本版不新增端点**（端点仍 67）。**本勘误不改任何代码**：积分写入、`ref_type` 列、`enums.py` 与迁移的枚举值、
`submission_events` 写入都在后续批次；在此之前 `scripts/check_enums.py` 仍读 v6.27 并保持绿，指针切换时必须重跑枚举 parity。
契约计数：41 表 / 67 端点 / 78 错误码 / 26 枚举类型（`action_type` 取值 10 → **11**）/ 7 MCP 工具 / 166 RV；
`machine/registered-gaps.json` 未同步。