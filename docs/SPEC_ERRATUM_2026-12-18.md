# Specification Erratum — v6.46 (2026-12-18)

| Field | Value |
|---|---|
| Erratum ID | `OGB-SPEC-ERRATUM_2026-12-18` |
| Date | 2026-12-18 (Asia/Shanghai) |
| From | `OpenGameBase技术规格书_v6.45_公开版.md` (adopted 2026-12-16) |
| To | `OpenGameBase技术规格书_v6.46_公开版.md` |
| Subject | 公开许可即收录授权 + system reviewer（自动审核员） |
| Status | **ADOPTED — two owner-authorised policies; no table, column, enum type, enum value, error code, endpoint, MCP tool, permission or RV is added** |
| Contract counts | 41 PG tables, 67 endpoints, 78 error codes, 26 enum types, 7 MCP tools, 166 RV — **all unchanged** |

> This is a **dated, versioned specification erratum**, not a silent edit. It is not legal advice.

## 1. What the owner authorised on 2026-12-18

The owner authorised drafting and adopting v6.46 with exactly two policies:

1. **公开许可即收录授权** — a public GitHub repository that carries a §16.2 whitelist LICENSE and
   has not declared an opt-out is treated as author-authorised and may be listed automatically.
2. **system reviewer（自动审核员）** — when every deterministic gate is green, an automatic reviewer
   may write a `reviews` record and the entry may become `approved`.

Policy 2 **revises** the v6.45 §25.0 line that said auto-approve does not exist and is never done.
This is a **widening of a previously absolute prohibition**, not a clarification, and it is recorded
as such.

## 2. What changed — three sections

**§11.1** gains a new clause 「公开许可即收录授权」. The authorisation basis is the licence itself:
no OAuth and no author click are required. The clause also requires that opt-out wins and fails
closed, that attribution and the upstream source link are kept, that licence evidence records
`observed_commit` and `observed_at`, and that an author objection is handled by **delisting first and
verifying afterwards**. A dated note is appended to the 唯一入口原则 paragraph recording that a third
authorisation source now exists; the two existing paths are unchanged.

**§11.5** gains 「system reviewer（自动审核员）」. `reviewer_id` must point at a reserved system
account, `checklist` must be filled by automation and never by a human, `reason` and the decision
inputs must be recomputable offline, and the human items 7–9 do not apply to the automatic reviewer:
any unresolved human item blocks it. A MUST states that the automatic reviewer may not write a
`reviews` row while any deterministic gate is not green.

**§25.0** — the auto-approve row is revised from 「不存在 / ❌ 永远不做」 to 「仅限 system reviewer
路径」, and a dated note records that the red line's 「作者或可验证控制者意志」 now has a new source.
The `source` value set is unchanged and `approved` must still trace back to a `reviews` foreign key.

## 3. What deliberately did not change

- **RV-25.6 is not revoked.** Any entry that reaches `approved` must still have a `reviews` record.
  The change is who may write that record, not whether it is required.
- No table, column, enum type, enum value, error code, endpoint, MCP tool, permission or RV is added,
  removed or renamed.
- No code and no migration in this batch.
- The candidate pool still produces no public entry (§25.1 MUST unchanged).
- The `source` value set (`human` / `agent` / `migration`) is unchanged.

## 4. What this erratum does not do

- It does **not** implement anything. This batch is specification and design only.
- It does **not** decide how the reserved system account is created, or how a licence-based
  authorisation is represented in `internal/approved-catalog/entries.json`; that is the design batch.
- It does **not** authorise fetching any third-party repository.
- It does **not** claim that any service, endpoint or catalogue is live.

## 5. 中文摘要

v6.46 按所有者 2026-12-18 授权采纳两项政策：§11.1 新增「公开许可即收录授权」（公开 GitHub 仓库带 §16.2
白名单 LICENSE 且未声明 opt-out 即视为作者授权，可自动列入；保留署名、来源链接与许可证据；作者异议
**先下架后核实**），§25.0 与 §11.5 新增「system reviewer（自动审核员）」（确定性 gate 全绿时方可写入
一条 `reviews` 记录并进入 `approved`；`checklist` 必须由自动化填写，人工项 7–9 不适用，任一人工项未决
即不得通过）。**§25.0 原「自动通过永远不做」条款据此修订——这是一次对既有绝对禁止的放宽，不是澄清，
如实记录**。**RV-25.6 不变**：进入 `approved` 仍必须有一条 `reviews` 记录，变的只是谁可以写这条记录。
**未新增任何表、列、枚举类型、枚举值、错误码、端点、MCP 工具、权限项或 RV，不做迁移**；契约计数
41 表 / 67 端点 / 78 错误码 / 26 枚举类型 / 7 MCP 工具 / 166 RV 不变。**本批只改规格与设计，不写实现代码**。
