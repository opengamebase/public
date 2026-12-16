# Specification Erratum — v6.26 (2026-12-15)

| Field | Value |
|---|---|
| Erratum ID | `OGB-SPEC-ERRATUM_2026-12-15-22` |
| Date | 2026-12-15 (Asia/Shanghai) |
| From | `OpenGameBase技术规格书_v6.25_公开版.md` (adopted 2026-12-15) |
| To | `OpenGameBase技术规格书_v6.26_公开版.md` |
| Gap | The author inbox was 【预留】 while the author could only act on a claim by id — there was no way to discover pending claims; §28.4 named a front-end route `/me/usage-inbox` that could be confused with an API path |
| Status | **ADOPTED — author inbox declared; 1 endpoint added** |
| Contract counts | 41 PG tables, **66 endpoints (65 → 66)**, 78 error codes, 26 enum types, 7 MCP tools, 166 RV |

> This is a **dated, versioned specification erratum**, not a silent edit. It is not legal advice.

## 1. What changed

**§3.2 gains one row.** `GET /api/v1/users/me/usage-inbox` (Bearer, author); the endpoint baseline moves
from 65 to **66**. A dated note records the new total; earlier notes are **not rewritten**.

**§28.5 promotes the author inbox from 【预留】 to an implemented row**, at the implementation-shaped path
`/api/v1/users/me/usage-inbox` (consistent with the existing `/users/me/*` routes). The author's decision
keeps using the already implemented `POST /api/v1/claims/{claimId}/author-confirm`; the separate
`/me/usage-inbox/{id}/decision` path is **not** declared. `GET /api/v1/claims/mine` gains an optional
`?state=` filter for `ogbctl claims`.

**A new MUST.** The inbox returns only claims whose `author_id` equals the caller and must never return
`evidence`, `confidence` or `origin` (§28.1 keeps P3 internal, §28.2.1 keeps `evidence` out of every
outward response). The 【预留】 MUST loses the inbox and keeps anonymous registration and the governance
view.

**§28.4 clarification.** The `/me/usage-inbox` named there is a **front-end page** route (still not
implemented); the API inbox is `GET /api/v1/users/me/usage-inbox`. The two must not be confused.

## 2. Decisions recorded on 2026-12-15

| Question | Decision |
|---|---|
| Next batch | author inbox |
| Inbox path | `/api/v1/users/me/usage-inbox` — follows the existing `/users/me/*` convention |
| 30-day auto-reject (§28.3) | not scheduled; there is no outbound mail, so `notified_at` stays unwritten |
| CLI | `ogbctl unlink` and `ogbctl claims` join the batch; `inbox` waits for this endpoint |

## 3. What this erratum does not do

- It changes **no code**. The declared endpoint does not exist yet; implementation and regression land in
  the next batch, and until then `tools/check_alignment.py --strict` reports 「缺 1」 against v6.26.
- It does not implement the front-end inbox page, the governance view, anonymous registration, the §28.6
  points, the 30-day auto-reject, the one-time author notification, the P3 switch or the remaining §28.8 CLI.
- It does not prove anything at runtime: no migration or trigger was executed.
- It adds no table, column, enum type, error code, MCP tool, permission or RV, and changes no RV count.
- It does not claim that any service, endpoint or catalogue is live.

## 4. 中文摘要

v6.26 把作者收件箱写进契约。**问题**：作者收件箱一直是【预留】，而实现里作者只能凭 claim id 操作——**没有
任何途径发现待确认的声明**；§28.4 又写了一个前端路由 `/me/usage-inbox`，容易与 API 路径混淆。**改动**：
§3.2 新增 `GET /api/v1/users/me/usage-inbox`（Bearer，作者）一行（端点 65 → **66**）；§28.5 把收件箱由【预留】
升级为实现行，路径按实现惯例取 `/api/v1/users/me/usage-inbox`（与既有 `/users/me/*` 一致），作者的决定沿用
已实现的 `POST /api/v1/claims/{claimId}/author-confirm`、**不再单列** `/me/usage-inbox/{id}/decision`；
`GET /api/v1/claims/mine` 补可选 `?state=` 过滤供 `ogbctl claims` 使用；新增 MUST——收件箱**只**返回
`author_id` 等于调用者的声明，**禁止**返回 `evidence` / `confidence` / `origin`；§28.4 加注记澄清前端页面
路由与 API 路径不是同一个。**裁决**：路径取实现惯例；30 天自动 `rejected` 不排（无邮件，`notified_at` 仍不写）；
CLI 的 `unlink` 与 `claims` 并入本批，`inbox` 等该端点落地。**本勘误不改任何代码**：该端点的实现与回归在独立
后续批次，落地前 `tools/check_alignment.py --strict` 对 v6.26 报「缺 1」。契约计数：41 表 / **66 端点** /
78 错误码 / 26 枚举类型 / 7 MCP 工具 / 166 RV；`machine/registered-gaps.json` 未同步。