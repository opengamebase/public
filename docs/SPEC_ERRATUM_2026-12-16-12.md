# Specification Erratum — v6.40 (2026-12-16)

| Field | Value |
|---|---|
| Erratum ID | `OGB-SPEC-ERRATUM_2026-12-16-12` |
| Date | 2026-12-16 (Asia/Shanghai) |
| From | `OpenGameBase技术规格书_v6.39_公开版.md` (adopted 2026-12-16) |
| To | `OpenGameBase技术规格书_v6.40_公开版.md` |
| Subject | G-71 — §29.2's capability matrix references are normalised so a checker can verify them |
| Status | **ADOPTED — no MUST is narrowed, relaxed or removed; no ✅ mark was changed** |
| Contract counts | 41 PG tables, 67 endpoints, 78 error codes, 26 enum types, 7 MCP tools, 166 RV — **all unchanged** |

> This is a **dated, versioned specification erratum**, not a silent edit. It is not legal advice.

## 1. Why the references had to move first

§29.6 requires a `scripts/landscape_check.py` whose second assertion is that every
`us.status == done` entry's ref exists — an endpoint in the OpenAPI snapshot, a test file under
`tests/`, or a chapter heading. A read-only inventory of §29.2 found that 8 of the 17 rows marking
ourselves ✅ cited a **chapter range** (`5.x`, `19.x`, `20.x`, `23.x`, `24.x`, `26.x`, `27.x`,
`28.x`) and 2 rows cited **nothing at all**. A range cannot be verified mechanically — `19.x`
resolves to ten candidate sections — and a missing ref fails outright. Relaxing the assertion is
forbidden, so the references are normalised first.

## 2. What changed

| Before | After |
|---|---|
| `19.x` | `19.3` / `19.5` — `submission_attestations`; signing and verification with timestamps |
| `20.x` | `20.3` / `20.8` — C2 `ogb-archive v1`; the self-hosting downgrade matrix |
| `23.x` | `23.4` — the self-healing loop pseudocode |
| `24.x` | `24.1` / `24.6` — four media tiers and migration; capacity gate and cost ledger |
| `26.x` | `26.2` — the composition wizard |
| `27.x` | `27.4` / `27.5` — dashboard specification; API contract |
| `28.x` | `28.4` / `28.5` — dual opt-in wall flow; API contract |
| `5.x` | `19.2` / `20.3` / `24.5` — where content addressing actually lives |
| no ref | 「完整可运行游戏工程收录」→ §2.4 `games` + `GET /api/v1/search/games` |
| no ref | 「Agent Skill（MCP）收录」→ §8.1 + `GET /api/v1/search/skills` |

All 17 rows marking ourselves ✅ now carry at least one mechanically verifiable ref.

## 3. Three findings recorded rather than decided

1. **The old `5.x` ref pointed at the wrong chapter.** Chapter 5 is 「文件存储与资产管理」; its
   eight sections (5.0–5.8) contain **none** of the keywords 「不可变版本」, 「内容寻址」,
   「`yanked`」 or 「版本撤销」. Content addressing appears in 19.2, 20.3 and 24.5, and the ref
   now names those.
2. **The matrix contradicts this chapter's own backlog.** 「不可变版本 + 版本撤销」 is marked ✅
   in §29.2, while §29.3 lists 「版本撤销（`yanked`）语义」 as **P2 · 🟡 29.5 列为 v1.1** and
   §29.5 places it in the not-doing / deferred list. **This batch did not change the ✅ mark** —
   that is a specification conclusion and belongs to the owner.
3. **`yanked` has no implementation chapter at all.** The word occurs only in §29.1, §29.2,
   §29.3 and §29.5 — the benchmarking sections themselves. The cell's own `🟡` mark is therefore
   accurate.

## 4. What this erratum does not do

- It adds **no table, column, enum type, enum value, error code, endpoint, MCP tool, permission or
  RV**. Counts stay 41 / 67 / 78 / 26 / 7 / 166.
- It changes **no code** and makes no migration.
- It does **not** build the §29.6 carriers: `peers.yaml`, `capabilities.yaml`, `README.md`,
  `scripts/landscape_check.py` and `ogbctl landscape refresh` still do not exist, so RV-29.1 and
  RV-29.2 remain unsatisfiable.
- It does **not** move the version pointers; every validator and document still reads v6.39.
- It does not resolve the §29.2 / §29.3 contradiction in finding 2.

## 5. 中文摘要

v6.40 是 G-71 的引用规范化：§29.2 能力矩阵的「我们」列此前有 8 个模糊引用（`5.x` / `19.x` / `20.x` / `23.x` / `24.x` /
`26.x` / `27.x` / `28.x`）与 2 行完全没有引用，而 §29.6 要求的 `landscape_check.py` 会断言「`us.status == done` 的条目其 ref 必须存在」，
`X.x` 无法机械判定（`19.x` 对应十个小节）、缺 ref 直接失败，放宽断言又是红线禁止的——因此先规范化：
`19.x`→19.3 / 19.5、`20.x`→20.3 / 20.8、`23.x`→23.4、`24.x`→24.1 / 24.6、`26.x`→26.2、`27.x`→27.4 / 27.5、
`28.x`→28.4 / 28.5、`5.x`→19.2 / 20.3 / 24.5；两行无引用的行补上章节与端点引用。规范化后 17 行「我们 ✅」各有至少一个可机械验证的引用。
**三处如实记录、本批不替所有者裁决**：①原 `5.x` 指向的第五章（文件存储与资产管理）八个小节**不含**「不可变版本 / 内容寻址 / `yanked` / 版本撤销」任一关键词；
②本表「不可变版本 + 版本撤销」标 ✅，但 §29.3 把它列为 **P2 · 🟡 29.5 列为 v1.1**、§29.5 列在不做/延后清单——**本批未改动 ✅ 标记**；
③`yanked` 在规格正文零实现，只出现在 §29.1 / §29.2 / §29.3 / §29.5 四个对标小节内，该单元格自带的 `🟡` 因此准确。
**未新增任何表、列、枚举类型、错误码、端点、MCP 工具、权限项或 RV，不做迁移**；契约计数 41 表 / 67 端点 / 78 错误码 / 26 枚举类型 / 7 MCP 工具 / 166 RV。
**本勘误不移动版本指针**，指针批为下一批；§29.6 的载体仍未构建，RV-29.1 / RV-29.2 仍无法满足。v6.39 文件顶部加历史版本注记，**正文未改写**。
