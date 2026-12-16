# Specification Erratum — v6.37 (2026-12-16)

| Field | Value |
|---|---|
| Erratum ID | `OGB-SPEC-ERRATUM_2026-12-16-09` |
| Date | 2026-12-16 (Asia/Shanghai) |
| From | `OpenGameBase技术规格书_v6.36_公开版.md` (adopted 2026-12-16) |
| To | `OpenGameBase技术规格书_v6.37_公开版.md` |
| Subject | §28.3's MUST on the author inbox — its second clause is moved to 【预留】 |
| Status | **ADOPTED — this NARROWS a MUST; it is not a clarification** |
| Contract counts | 41 PG tables, 67 endpoints, 78 error codes, 26 enum types, 7 MCP tools, 166 RV — **all unchanged** |

> This is a **dated, versioned specification erratum**, not a silent edit. It is not legal advice.

## 1. What the MUST said, and why it could not be implemented as written

§28.3's MUST read, in one sentence with two clauses:

> 作者确认入口**只出现在作者自己的后台**（`/me/usage-inbox`），不做公开页面；作者在 30 天未处理 → 自动 `rejected` 并记 `auto_reason=expired`，**不发催办邮件**（不打扰第二次）。

The first clause is implemented (`GET /api/v1/users/me/usage-inbox`, v6.26). The second is not, and it
is **not implementable as written**:

1. `usage_claims` has **no `auto_reason` column**. §28.2.1's DDL carries `evidence`,
   `author_decided_at`, `author_decision_reason`, `notified_at` and `{{COMMON_COLS}}`. The column
   `auto_reason TEXT` belongs to a **different table**, `feedback_items`, whose `decision` enum
   includes `auto_rejected`. The MUST names a column that lives on another table.
2. **The 30-day start point is undefined.** The only timestamps on `usage_claims` are `created_at`
   (COMMON), `notified_at` (written by nothing in the repository) and `author_decided_at` (the
   decision time).
3. The project has **no scheduled-job infrastructure at all**.

The register records findings 1 and 2 in its G-68 note. This erratum is the specification side.

## 2. What changed

**§28.3's MUST is split.** The first clause stays a MUST. The second becomes a **【预留】** block
carrying the three reasons above and an explicit promotion condition: add `auto_reason` to §28.2.1's
DDL and define the start point (a specification change, column count +1), then land the migration,
ORM, scheduler and regression. Until then the specification states that nothing may claim a 30-day
automatic rejection exists (§17.6 / V3-21).

**§28.3 gains one dated note** recording that this is a narrowing of a MUST and that the v6.33 note's
「上方 MUST 均未改写」 describes the v6.33 state; that note itself is not rewritten.

**`OpenGameBase技术规格书_v6.36_公开版.md`.** Gains a dated historical-version note. The body is
**not rewritten**.

## 3. Why this is a narrowing, stated plainly

The 【预留】 pattern in this specification normally marks something that was **reserved from the
start** (§28.5's P2 row, RV-28.7). Here an **existing MUST is being demoted** because it is not
implemented. That is a reduction of normative force, and the register records it as such rather than
presenting it as a clarification.

## 4. What this erratum does not do

- It makes **no migration** and adds no table, column, enum type, enum value, error code, MCP tool,
  permission or RV. Table count stays **41**.
- It changes **no code**. It does not create a scheduler, a column or a job.
- It does not close G-68, and it does not touch §28.5's 【预留】 rows.
- It does not move the version pointers; every validator and document still reads v6.36.
- It does not touch `machine/public-manifest.json` or `machine/registered-gaps.json` (both Tier A).

## 5. 中文摘要

v6.37 把 §28.3 的一条 MUST 拆开：前半句「作者确认入口只出现在作者自己的后台，不做公开页面」**已实现**，
仍是 MUST；后半句「作者在 30 天未处理 → 自动 `rejected` 并记 `auto_reason=expired`，不发催办邮件」
**移入【预留】**。**这是一次 MUST 的收窄，不是澄清**——原句要求的行为按字面不可实现，三项理由：
(1) `usage_claims` **没有 `auto_reason` 列**（§28.2.1 的 DDL 里没有；`auto_reason TEXT` 属于
`feedback_items`）；(2) 「30 天」的**起算时刻未定义**（该表只有 `created_at`、`notified_at`——全仓无人
写入——与 `author_decided_at`）；(3) 项目**没有任何定时任务 / 调度器基础设施**。**转正条件**：先在
§28.2.1 补 `auto_reason` 列并定义起算时刻（规格变更，列数 +1），再落迁移、ORM、调度器与回归；在此
之前不得对外宣称存在 30 天自动拒绝。§28.3 新增一条带日期注记说明这是收窄，并说明上一条 v6.33 注记
的「上方 MUST 均未改写」记录的是 v6.33 当时的状态，该注记本身未被改写。**未新增任何表、列、枚举
类型、错误码、端点、MCP 工具、权限项或 RV，不做迁移**；契约计数 41 表 / 67 端点 / 78 错误码 /
26 枚举类型 / 7 MCP 工具 / 166 RV。v6.36 文件顶部加历史版本注记，**正文未改写**。
**本勘误不移动版本指针**，指针批为下一批。
