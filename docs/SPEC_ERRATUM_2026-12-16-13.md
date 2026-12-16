# Specification Erratum — v6.41 (2026-12-16)

| Field | Value |
|---|---|
| Erratum ID | `OGB-SPEC-ERRATUM_2026-12-16-13` |
| Date | 2026-12-16 (Asia/Shanghai) |
| From | `OpenGameBase技术规格书_v6.40_公开版.md` (adopted 2026-12-16) |
| To | `OpenGameBase技术规格书_v6.41_公开版.md` |
| Subject | §29.2's merged row is split so the matrix stops marking a deferred capability as done |
| Status | **ADOPTED — no MUST is narrowed, relaxed or removed** |
| Contract counts | 41 PG tables, 67 endpoints, 78 error codes, 26 enum types, 7 MCP tools, 166 RV — **all unchanged** |

> This is a **dated, versioned specification erratum**, not a silent edit. It is not legal advice.

## 1. The contradiction

§29.2 marked one row ✅: 「不可变版本 + 版本撤销」. The same chapter says otherwise twice —
§29.3 lists 「版本撤销（`yanked`）语义」 as a **P2 backlog item**, and §29.5 defers it to
**v1.1** with the reason 「yank 需要不可变版本语义配套，别半成品上线」. A read-only check found
that `yanked`, 版本撤销 and 不可变版本 occur **nowhere outside chapter 29**; content
addressing does have an implementation in 19.2, 20.3 and 24.5.

So the row's ✅ covered two things with different states: content addressing is implemented,
version revocation is explicitly deferred by this very chapter.

## 2. What changed

The row is split into two:

| Capability | Us |
|---|---|
| 内容寻址（不可变对象） | ✅ 19.2 / 20.3 / 24.5 |
| 版本撤销 `yanked` | 🟡 §29.5 列为 v1.1 |

The matrix grows from 20 rows to **21**. **The count of rows marking ourselves ✅ is unchanged
at 17**: one ✅ became one ✅ plus one 🟡.

## 3. Recorded rather than decided

The three peer columns for both new rows **carry the original merged values** (`❌ / 🟡 / ✅
成熟`). The original row stated those values for the merged capability only; this batch did not
check each of the three reference classes against each of the two capabilities separately, and
no value is back-filled for a review that did not happen.

## 4. What this erratum does not do

- It adds **no table, column, enum type, enum value, error code, endpoint, MCP tool, permission or
  RV**. Counts stay 41 / 67 / 78 / 26 / 7 / 166.
- It changes **no code** and makes no migration.
- It does **not** implement `yanked`, and it does not move §29.3 or §29.5.
- It does **not** move the version pointers; every validator and document still reads v6.40.

## 5. 中文摘要

v6.41 把 §29.2 的「不可变版本 + 版本撤销」一行拆成两行：原行把两件状态不同的事合并标 ✅——内容寻址在 19.2 / 20.3 / 24.5
确有实现，而版本撤销（`yanked`）按本章 §29.3 是 **P2 落后项**、按 §29.5 是**延后 v1.1**（理由：「yank 需要不可变版本语义配套，
别半成品上线」）。只读核对确认 `yanked` / 版本撤销 / 不可变版本 在第二十九章之外**零出现**。拆分后：「内容寻址（不可变对象）」标 ✅
并引用 19.2 / 20.3 / 24.5；「版本撤销 `yanked`」标 🟡，与 §29.3 / §29.5 一致。矩阵由 20 行变为 **21 行**，
**「我们 ✅」计数不变（17）**——一个 ✅ 换成一个 ✅ 加一个 🟡。**对标方三列沿用原合并值，本批未分别核对，
不补录未发生的复核**。**未新增任何表、列、枚举类型、错误码、端点、MCP 工具、权限项或 RV，不做迁移**；
契约计数 41 表 / 67 端点 / 78 错误码 / 26 枚举类型 / 7 MCP 工具 / 166 RV。**本勘误不移动版本指针**，指针批为下一批。
v6.40 文件顶部加历史版本注记，**正文未改写**。
