# Specification Erratum — v6.23 (2026-12-15)

| Field | Value |
|---|---|
| Erratum ID | `OGB-SPEC-ERRATUM_2026-12-15-19` |
| Date | 2026-12-15 (Asia/Shanghai) |
| From | `OpenGameBase技术规格书_v6.22_公开版.md` (adopted 2026-12-15) |
| To | `OpenGameBase技术规格书_v6.23_公开版.md` |
| Gap | Version-label drift found by an external read-only audit: the end-of-document markers of v6.21 and v6.22 both read 「文档结束（v6.20 公开版）」, and both READMEs still referenced v6.5 |
| Status | **ADOPTED — version labels only; no contract content change** |
| Contract counts | unchanged: 41 PG tables, 60 endpoints, 78 error codes, 26 enum types, 7 MCP tools, 166 RV |

> This is a **dated, versioned specification erratum**, not a silent edit. It is not legal advice.

## 1. What changed

v6.23 changes **no contract content**. It corrects version labels only.

**End-of-document markers.** `OpenGameBase技术规格书_v6.21_公开版.md` and
`OpenGameBase技术规格书_v6.22_公开版.md` both ended with 「**文档结束（v6.20 公开版）。**」 — each file
claimed to be v6.20. Both are now corrected to their own version, and v6.23 carries its own marker.
`v6.20` itself was already correct and was not touched. **This edits two already-committed historical
specification files, and only their final line**; their bodies and their historical status notes are
unchanged.

**README.md and README.zh-CN.md.** Both still referred to v6.5 in live statements. The eight
occurrences in each file are corrected to v6.23, with one exception each: the **dated status notes**
(`README.md` lines 115/117, `README.zh-CN.md` lines 116/118, and the two dated notes in
`docs/SPECIFICATION-en.md`) record the state on a specific date and are **not rewritten**; a new dated
note is appended instead.

**A stale count was found and corrected in the same pass.** The roadmap row in both READMEs read
「29 chapters, 13 appendices, **158** regression verification points」. The operative count is **166**;
the figure is corrected.

## 2. Decisions recorded on 2026-12-15

| Question | Decision |
|---|---|---|
| Scope | version labels only; no contract content changes |
| Historical files v6.21 / v6.22 | correct the final line only; bodies and status notes untouched |
| Dated status notes | not rewritten; a new dated note appended |
| The stale 158 RV figure | corrected to 166 |
| Contract counts | unchanged |

## 3. What this erratum does not do

- It adds no table, column, enum type, endpoint, error code, MCP tool or RV.
- It changes no contract text in any specification file.
- It does not change the implementation.
- It does not change `machine/registered-gaps.json`.

## 4. 中文摘要

v6.23 **不改变任何契约内容**，只更正版本标注。**文末标记**：`v6.21` 与 `v6.22` 两份规格文件的末行都写着「**文档结束（v6.20 公开版）。**」——各自声称自己是 v6.20；两份都已更正为各自版本，v6.23 带自己的标记；`v6.20` 本身原本正确，未触碰。**这修改了两份已提交的历史规格文件，且只改末行**，其正文与历史状态注记均未改写。**README.md 与 README.zh-CN.md**：两份文件的现行表述仍引用 v6.5，各 8 处已改为 v6.23；**例外是带日期的状态注记**（`README.md` L115/L117、`README.zh-CN.md` L116/L118、`docs/SPECIFICATION-en.md` 的两条）——它们记录特定日期的状态，**一律不改写**，改为追加新的带日期注记。**同批发现并更正一处过期计数**：两份 README 的路线图行写着「29 章、13 个附录、**158** 个回归验证点」，现行计数是 **166**，已更正。**不新增表、列、枚举类型、错误码、端点、MCP 工具或 RV**，契约计数不变（41 / 60 / 78 / 26 / 7 / 166）；不改实现；`machine/registered-gaps.json` 未同步。
