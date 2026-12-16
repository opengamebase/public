# Specification Erratum — v6.44 (2026-12-16)

| Field | Value |
|---|---|
| Erratum ID | `OGB-SPEC-ERRATUM_2026-12-16-16` |
| Date | 2026-12-16 (Asia/Shanghai) |
| From | `OpenGameBase技术规格书_v6.43_公开版.md` (adopted 2026-12-16) |
| To | `OpenGameBase技术规格书_v6.44_公开版.md` |
| Subject | §2.6-bis's `runtime_verification` MUST constrains a field that does not exist in the contract layer |
| Status | **ADOPTED — one MUST is narrowed to a conditional; no MUST is removed** |
| Contract counts | 41 PG tables, 67 endpoints, 78 error codes, 26 enum types, 7 MCP tools, 166 RV — **all unchanged** |

> This is a **dated, versioned specification erratum**, not a silent edit. It is not legal advice.

## 1. What the 2026-12-16 measurement found

v6.17's MUST (§2.6-bis) reads 「`runtime_verification` 的语义不变且必须真实：只有 `sandbox_execution` 层
`passed` 才能让 `runtime_verification` 离开 `not_run`；**静态层通过不得改变它**」, and RV-2.10
repeats the same requirement. Measured on 2026-12-16:

- `runtime_verification` appears in the whole specification at **two** places only — that MUST and RV-2.10.
- It is **not a column in any DDL** of the four entity tables.
- It has **zero hits in `apps/api`**.
- It exists only in the **internal** adoption model (`agent_adoption`'s three states, which is not tiered).

So the MUST is **unenforceable at the contract layer today**: there is no contract field for it to bind.

## 2. What changed — one MUST and one RV line

**§2.6-bis.** The MUST becomes conditional: 「**若记录携带 `runtime_verification`**（v6.44 更正：该字段当前**只存在于
内部采用模型**，契约表无此列），其语义不变且必须真实……」. The existing 「不得为承载它新增表（只加 4 个 JSONB 列）」
is unchanged and is referenced rather than restated as a new rule.

**RV-2.10.** The same clause is narrowed in the same way. The RV count stays **166**; RV-2.10 is still one RV.

**A dated adoption note** is added to §2.6-bis recording the measurement, the ruling (narrow the
specification, do not add an implementation — the G-63 precedent) and the unchanged counts.

## 3. What deliberately did not change

- No table, column, enum type, enum value, error code, endpoint, MCP tool, permission or RV is added.
- No code and no migration. The v6.17 「只加 4 个 JSONB 列」 MUST NOT is untouched.
- The other five MUSTs of the v6.17 block and the rest of RV-2.10 are untouched.
- The version pointers are **not** moved; every validator and document still reads v6.43.

## 4. What this erratum does not do

- It does **not** add a `runtime_verification` column, and it does not decide whether one should exist.
- It does **not** close G-31: the entry stays `PROPOSED` (no writer exists, and the internal model is still
  un-tiered).
- It does **not** touch the internal adoption model.

## 5. 中文摘要

v6.44 收窄 §2.6-bis 的一条 MUST 与 RV-2.10 的对应措辞。2026-12-16 的只读实测：v6.17 的 MUST 与 RV-2.10 都约束
`runtime_verification`，但该字段在**全文只出现这两处**、在**四张实体表的 DDL 里没有列**、在参考实现
`apps/api` 里**零命中**——它只存在于**内部**采用模型（`agent_adoption` 的三态之一，且该模型未分层）。
因此这条 MUST 在契约层**无法执行**。本版按所有者裁决（同 G-63「收窄规格、不补实现」先例）把它改为**条件句**：
仅当记录携带该字段时适用，并写明它当前只存在于内部模型；既有的「不得为承载它新增表（只加 4 个 JSONB 列）」不变，
本版不据此新增列。RV-2.10 同步收窄，**RV 总数仍为 166**。**未新增任何表、列、枚举类型、错误码、端点、MCP 工具、
权限项或 RV，不做迁移**；契约计数 41 表 / 67 端点 / 78 错误码 / 26 枚举类型 / 7 MCP 工具 / 166 RV 不变。
**本勘误不移动版本指针**，指针批为下一批；**不结案 G-31**（无写入方、内部模型未分层）。
