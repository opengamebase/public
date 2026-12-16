# Specification Erratum — v6.33 (2026-12-16)

| Field | Value |
|---|---|
| Erratum ID | `OGB-SPEC-ERRATUM_2026-12-16-05` |
| Date | 2026-12-16 (Asia/Shanghai) |
| From | `OpenGameBase技术规格书_v6.32_公开版.md` (adopted 2026-12-16) |
| To | `OpenGameBase技术规格书_v6.33_公开版.md` |
| Gap | G-68 — the P2 entry point is 【预留】 and eight details a future implementation would need are undefined, two of them hard blockers |
| Status | **ADOPTED — refinement only; the endpoint still does not exist** |
| Contract counts | 41 PG tables, **67 endpoints**, 78 error codes, 26 enum types, 7 MCP tools, 166 RV — **all unchanged** |

> This is a **dated, versioned specification erratum**, not a silent edit. It is not legal advice.

## 1. Why a refinement batch rather than the endpoint

The owner chose the refinement option of the G-68 decision material: write the eight open items into
§28.5's 【预留】 row **without** promoting the row to an implemented one. The endpoint stays absent,
the count stays 67, and **no migration is made**.

Two findings drove that choice, and neither is an endpoint problem:

- **`usage_claims.claimer_id` is `NOT NULL`** — migration 0009 records it as a retained
  implementation-side column. P2 has no authenticated declarant: it reads a file from someone else's
  repository. The column cannot be satisfied without either a migration or a sentinel value.
- **§28.3 mandates 「发一次作者通知（`notified_at`）」 as the side effect of `— → pending_author`**,
  and the project has **no outbound email** — which is exactly why anonymous registration is
  【预留】. `notified_at` exists in the DDL and the model and is read by `admin_claims`, but
  **nothing in the repository writes it**.

## 2. What changed

**§28.5's P2 【预留】 row** gains eight items:

1. `claimer_id` — a future promotion batch **must** make the column nullable (a constraint-only
   migration: no new table, no table-count change) and **must not** use a sentinel value to
   impersonate an authenticated declarant. **This batch makes no migration.**
2. Author notification — P2 writes **no** `notified_at`; the author's only discovery channel is the
   implemented `GET /api/v1/users/me/usage-inbox`.
3. Abandonment response — a fetch-layer abandonment is **HTTP 200 with an empty result** plus a
   machine-readable reason (the fetch layer's `abandoned` string). **No new error code** is created
   for abandonment; invalid input still reports `2003`.
4. Idempotency — an existing active claim is **not rebuilt and not an error**; it is counted in
   `skipped`, and a `uq_claim_once` conflict is treated as 「already exists」, never 500.
5. Response body — `{scanned, abandoned, created[], skipped[]}`.
6. `declarant_subject` — P2 writes **NULL**; this is **not** anonymous registration (that endpoint
   is still 【预留】), and the two are distinguished by `origin`.
7. `submission_events` — P2 writes **none**; §28.3 only defines the `claim_confirmed` write, and a
   new `action_type` value would be a contract change.
8. `project_repo_host` — P2 **must** populate it.

**§28.3 gains one dated note** recording that the 「发一次作者通知」 side effect does not apply to P2
while there is no outbound email. The transition table and the MUST above it are **not rewritten**.

**`OpenGameBase技术规格书_v6.32_公开版.md`.** Gains a dated historical-version note. The body is
**not rewritten**.

## 3. What this erratum does not do

- It adds **no endpoint**: `spec_endpoints()` reads only §3.2, which is untouched, so the count stays
  **67** and `tools/check_alignment.py --strict` stays `ALL ALIGNED`.
- It makes **no migration** and adds no table, column, enum type, enum value, error code, MCP tool,
  permission or RV.
- It changes **no code**.
- It does **not** close G-68: the entry point is still 【预留】 and nothing creates an
  `origin='manifest'` claim.
- It does not move the version pointers. `tools/verify_spec.py`, `tools/check_alignment.py`,
  `scripts/check_enums.py`, `scripts/check_error_codes.py`, `scripts/check_docs_i18n.py`,
  `scripts/check_brand_guard.py`, `scripts/check_legal_guard.py`,
  `scripts/render_spec_html.py`, `AGENTS.md`, `CONTRIBUTING.md`, `GOVERNANCE.md`, both READMEs,
  `docs/SPECIFICATION-en.md`, `llms.txt` and the contract layer still read v6.32; moving them is the
  next batch.
- It does not touch `machine/public-manifest.json` (Tier A) or `machine/registered-gaps.json`
  (Tier A).

## 4. 中文摘要

v6.33 是 **G-68 规格细化批**：把 P2 转正前必须先定的八项写死进 §28.5 的【预留】行，**端点仍不存在、
端点计数仍为 67、不做迁移、不改任何代码**。**为什么不是转正**：两个硬阻塞都不是端点问题——
(1) 实现侧列 `claimer_id` 是 `NOT NULL`，而 P2 没有已认证声明人；(2) §28.3 把「发一次作者通知
（`notified_at`）」写成 `— → pending_author` 的强制副作用，而项目**没有出站邮件能力**，
`notified_at` 全仓无人写入。**八项**：(1) 转正批必须先让 `claimer_id` 可空（只改列约束的迁移），
禁止哨兵值；(2) P2 不写 `notified_at`，作者经 `GET /api/v1/users/me/usage-inbox` 发现；
(3) 抓取层放弃一律 HTTP 200 + 空结果 + 机器可读原因，不为放弃新造错误码，输入非法仍报 `2003`；
(4) 已存在的活跃声明不重建、不报错，计入 `skipped`，`uq_claim_once` 冲突按「已存在」处理、不得 500；
(5) 响应体 `{scanned, abandoned, created[], skipped[]}`；(6) `declarant_subject` 写 NULL，不等于匿名
登记，两者靠 `origin` 区分；(7) 不写 `submission_events`（新增 `action_type` 取值属契约变更）；
(8) `project_repo_host` 必须填。§28.3 追加一条带日期注记说明该副作用对 P2 暂不适用，**原表与上方
MUST 均未改写**。v6.32 文件顶部加历史版本注记，**正文未改写**。
**契约计数不变**：41 表 / 67 端点 / 78 错误码 / 26 枚举类型 / 7 MCP 工具 / 166 RV。
**本勘误不关闭 G-68**：入口仍是【预留】，不会创建任何 `origin='manifest'` 的声明。
