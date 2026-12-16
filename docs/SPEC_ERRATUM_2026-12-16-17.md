# Specification Erratum — v6.45 (2026-12-16)

| Field | Value |
|---|---|
| Erratum ID | `OGB-SPEC-ERRATUM_2026-12-16-17` |
| Date | 2026-12-16 (Asia/Shanghai) |
| From | `OpenGameBase技术规格书_v6.44_公开版.md` (adopted 2026-12-16) |
| To | `OpenGameBase技术规格书_v6.45_公开版.md` |
| Subject | RV-28.9 requires a P3 fingerprint-scan path that does not exist |
| Status | **ADOPTED — one RV is marked 【预留】; no RV is removed and none is added** |
| Contract counts | 41 PG tables, 67 endpoints, 78 error codes, 26 enum types, 7 MCP tools, 166 RV — **all unchanged** |

> This is a **dated, versioned specification erratum**, not a silent edit. It is not legal advice.

## 1. What the 2026-12-16 measurement found

RV-28.9 reads 「P3 指纹扫描在 `USAGE_SCAN_ENABLED=false` 时完全不运行；开启时也只对已关联仓库发请求
（网络调用白名单断言）」. Measured on 2026-12-16:

- `USAGE_SCAN_ENABLED` has **zero** matches anywhere under `apps/api`, and `Settings` is
  `extra="forbid"`, so the field would have to be declared before any `.env` could set it.
- `fingerprint_check()` in `app/services/showcase.py` has the right shape — it writes
  `usage_claims.evidence` (`matchedPaths` / `hashPrefixes` / `confidence` / `scannedAt`), commits and
  returns a bool, and it does not raise on `addons` (which has no `extra` column) — but it has
  **no caller**, and the project has **no scheduler**.
- `repo_files` is a **parameter**: no code anywhere fetches repository files for a claim. The only
  fetch layer is the P2 one (`manifest_fetch.py` / `ogb_raw_url.py` / `ogb_robots.py`), which also
  has no caller.
- **No code creates `origin='fingerprint'`.** `ClaimOrigin.FINGERPRINT` exists as an enum value, but
  `declare()` is the only claim creator and it always writes `self_declared`.
- There is **no internal review queue**; §28.3 requires P3 to enter one.

So the RV is **unacceptable as written**: four of its five requirements have nothing to bind to.

## 2. What changed — one RV line and one dated note

**RV-28.9** is marked 【预留】 and carries a dated note listing the five missing pieces and the
promotion condition. The RV count stays **166**; RV-28.9 is still one RV.

**§28.1** gains a dated note recording that the P3 entry point does not exist either, and that the
project currently runs no fingerprint scan and creates no `origin='fingerprint'` claim.

## 3. What deliberately did not change

- No table, column, enum type, enum value, error code, endpoint, MCP tool, permission or RV is added.
- No code and no migration.
- §28.1's P3 MUST (the three conditions P3 must satisfy **if it runs**) is untouched; it is a
  constraint on P3, not a requirement that P3 exist.
- The other RV-28.x lines are untouched.
- The version pointers are **not** moved by this erratum; the pointer batch is separate.

## 4. What this erratum does not do

- It does **not** implement P3, and it does not decide whether P3 should be implemented.
- It does **not** close G-80 by itself: the ledger entry is synchronised in a separate batch.
- It does **not** authorise fetching any third-party repository.

## 5. 中文摘要

v6.45 把 **RV-28.9** 标为【预留】并在 §28.1 加一条带日期注记。2026-12-16 的只读实测：RV-28.9 要求 P3 指纹扫描
受 `USAGE_SCAN_ENABLED` 开关控制、且只对已关联仓库发请求并带网络调用白名单断言；但该开关在 `apps/api`
**零命中**、`fingerprint_check()` **无任何调用方**、项目**无调度器**、**全仓无任何代码为声明抓取仓库文件**、
**无任何代码创建 `origin='fingerprint'`**、**无内部复核队列**——五项要求里有四项没有绑定对象，因此该 RV 按字面
不可验收。本版按 v6.29 / v6.37 先例标【预留】并写明五项缺失与转正条件；**这是一次收窄，不是放宽**，且明确
「【预留】不是承诺」、在此之前不得对外宣称 P3 指纹扫描存在（§17.6 / V3-21）。**未新增任何表、列、枚举类型、
错误码、端点、MCP 工具、权限项或 RV，不做迁移**；契约计数 41 表 / 67 端点 / 78 错误码 / 26 枚举类型 /
7 MCP 工具 / 166 RV 不变。**本勘误不移动版本指针**，指针批为下一批；**不实现 P3**。
