# Specification Erratum — v6.27 (2026-12-15)

| Field | Value |
|---|---|
| Erratum ID | `OGB-SPEC-ERRATUM_2026-12-15-23` |
| Date | 2026-12-15 (Asia/Shanghai) |
| From | `OpenGameBase技术规格书_v6.26_公开版.md` (adopted 2026-12-15) |
| To | `OpenGameBase技术规格书_v6.27_公开版.md` |
| Gap | The full governance view was 【预留】 while the curation desk (batch 7) had to paste claim UUIDs by hand; §28.5 also left it ambiguous whether an admin response may carry `evidence` |
| Status | **ADOPTED — governance view declared; 1 endpoint added** |
| Contract counts | 41 PG tables, **67 endpoints (66 → 67)**, 78 error codes, 26 enum types, 7 MCP tools, 166 RV |

> This is a **dated, versioned specification erratum**, not a silent edit. It is not legal advice.

## 1. What changed

**§3.2 gains one row.** `GET /api/v1/admin/usage-claims` (admin, `showcase:curate`); the endpoint baseline
moves from 66 to **67**. A dated note records the new total; earlier notes are **not rewritten**.

**§28.5 promotes the governance view from 【预留】 to an implemented row**, with `?state=` and `?origin=`
filters and pagination, and carrying `evidence`.

**A new MUST resolves the ambiguity.** The governance view is the **only** outward surface allowed to return
`evidence`, and only for admin (`showcase:curate`); non-admins get `1010`, and `evidence` never appears in
any non-admin response. RV-28.1's 「对外响应」 therefore means the non-admin surface. The 【预留】 list
narrows to anonymous registration.

## 2. Decisions recorded on 2026-12-15

| Question | Decision |
|---|---|
| Next batch | full governance view |
| Authorisation | reuse `showcase:curate` (already admin-only); no change to the §4.3 matrix |
| Curation desk | the claim picker joins the same batch, replacing manual UUID pasting |
| Points (future batch) | `users.points` synchronised inside the service transaction; the §28.3 `submission_events` side effect is implemented together with the points batch |

## 3. What this erratum does not do

- It changes **no code**. The declared endpoint does not exist yet; implementation and regression land in
  the next batch, and until then `tools/check_alignment.py --strict` reports 「缺 1」 against v6.27.
- It does not implement anonymous registration, the §28.6 points, the P2 parser, the P3 switch, the
  30-day auto-reject or the author notification.
- It does not prove anything at runtime: no migration or trigger was executed.
- It adds no table, column, enum type, error code, MCP tool, permission or RV, and changes no RV count.

## 4. 中文摘要

v6.27 把全量治理视图写进契约。**问题**：治理视图一直是【预留】，而批 7 的策展台只能手工粘贴 claim UUID；
§28.5 也没说清 admin 响应能否带 `evidence`。**改动**：§3.2 新增 `GET /api/v1/admin/usage-claims`（admin、
`showcase:curate`）一行（端点 66 → **67**）；§28.5 把治理视图由【预留】升级为实现行，支持 `?state=` 与
`?origin=` 过滤与分页并携带 `evidence`；新增 MUST——治理视图是**唯一**允许返回 `evidence` 的对外面且仅 admin，
非 admin 一律 `1010`，`evidence` 永不出现在任何非 admin 响应，因此 RV-28.1 的「对外响应」指非 admin 面；
【预留】清单收窄为匿名登记。**裁决**：权限复用 `showcase:curate`（已是 admin-only，不改 §4.3 矩阵）；策展台的
claim 选择器同批做；积分批留待后续——`users.points` 走服务层事务内同步，§28.3 的 `submission_events` 副作用与
积分批一并补。**本勘误不改任何代码**：该端点的实现与回归在独立后续批次，落地前 `tools/check_alignment.py --strict`
对 v6.27 报「缺 1」。契约计数：41 表 / **67 端点** / 78 错误码 / 26 枚举类型 / 7 MCP 工具 / 166 RV；
`machine/registered-gaps.json` 未同步。