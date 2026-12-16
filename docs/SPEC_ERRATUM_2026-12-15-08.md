# Specification Erratum — v6.12 (2026-12-15)

| Field | Value |
|---|---|
| Erratum ID | `OGB-SPEC-ERRATUM-2026-12-15-08` |
| Date | 2026-12-15 (Asia/Shanghai) |
| From | `OpenGameBase技术规格书_v6.11_公开版.md` (adopted 2026-12-15) |
| To | `OpenGameBase技术规格书_v6.12_公开版.md` |
| Gap | §19.6 rules 1, 5, 6 and 8 contradicted each other for assets and for the header-note case (G-60, G-61) |
| Status | **ADOPTED — attribution line order and note position, no contract count change** |
| Contract counts | unchanged: 41 PG tables, 60 endpoints, 78 error codes, 25 enum types, 7 MCP tools, 158 RV |

> This is a **dated, versioned specification erratum**, not a silent edit. It is not legal advice.

## 1. What changed

Implementing §19.6 (the v6.11 implementation batch) surfaced two contradictions inside the v6.11
rules. v6.12 resolves both in the specification text, in the reading the implementation already
takes.

- **G-61, line order.** v6.11 rule 5 made `media` the primary facet for an asset, rule 6 required the
  first line of `attribution.txt` to equal `suggestedCitation`, and rule 1 fixed the line order as
  `code` → `media` → `font`. For an asset the three cannot all hold, because `media` is the second
  line. v6.12 states that rule 1 fixes the **generation** order, that rule 6 fixes the **output**
  order as **primary facet first, remaining facets still `code` → `media` → `font`**, and that an
  asset therefore reads `media` → `code` → `font` while game / skill / addon are unaffected.
- **G-60, header note.** v6.11 rule 6 required the **first line** to equal `suggestedCitation` while
  rule 8 required the CC0 / Unlicense note to sit at the **top** of the file exactly once. When the
  note is present the two cannot both hold. v6.12 states that the invariant binds the **first
  attribution line**, and that the note is a **preamble** above every attribution line, so the
  file's first line is the note in that case.
- Both acceptance items (chapter 19 RV and Appendix F) now say "first attribution line" and name
  the output order and the preamble.
- The §19.1 row is corrected: the generation function now exists
  (`apps/api/app/services/attribution.py`, landed in the v6.11 implementation batch), so the row no
  longer claims zero implementation. The `attribution.txt` endpoint and the static-catalogue fields
  `suggestedCitation` / `attributionTxt` are still not wired, so the row stays reserved for the
  export half.

## 2. Decisions recorded on 2026-12-15

| Question | Decision |
|---|---|
| Output line order | primary facet first; remaining facets keep `code` → `media` → `font` |
| Asset line order | `media` → `code` → `font` |
| First-line invariant | it binds the first **attribution line**, not the file's first line |
| Header note position | a preamble above every attribution line, exactly once |
| §19.1 row | generation implemented, export still reserved |

## 3. What this erratum does not do

- It adds no table, column, enum type, error code, endpoint or MCP tool.
- It does not change §16.2.1, §16.3, §16.3.1 or §3.3.
- It does not change the RV count (158).
- It does not change the implementation: `apps/api/app/services/attribution.py` already takes
  exactly this reading, and its tests already lock it.
- It does not wire `attribution.txt` or the static-catalogue fields.
- It does not change `machine/registered-gaps.json`.

## 4. Required follow-up

The Tier A whitelist (`machine/public-manifest.json`) gains the v6.12 specification and this erratum
in the same batch, because the v6.12 header and the v6.11 historical status note both reference them
and leaving them out would publish dangling links; the contract layer is regenerated accordingly.
The **version pointers** (`machine/contract-manifest.json` `specVersion`, `tools/verify_spec.py`,
`tools/check_alignment.py`, `scripts/check_enums.py`, `scripts/check_error_codes.py`,
`scripts/build_agent_layer.py`, AGENTS / README / docs) move to v6.12 in an **independent batch**.
No validator or regression test change is required by this erratum, because the implementation and
its tests already match the adopted reading.

## 5. 中文摘要

实现 §19.6 时（v6.11 实现批）撞出 v6.11 规则内部的两处自相矛盾，v6.12 在规格正文按实现已取的读法定死。**G-61 行序**：规则 1 固定的是**生成顺序**，规则 6 固定的是**输出行序**——主分面在前、其余分面仍按 `code` → `media` → `font`；因此 `asset` 读作 `media` → `code` → `font`，`game` / `skill` / `addon` 不变。**G-60 注记**：首行不变式约束的是**第一个署名行**；CC0 / Unlicense 注记是排在全部署名行之上的**前导行**，注记出现时文件首行是注记。两处验收项措辞同步。§19.1 行更正为「生成已实现 / 导出仍为【预留】」——v6.11 实现批已落地 `apps/api/app/services/attribution.py`，该行原先写的「零命中」已不成立；`attribution.txt` 端点与静态目录字段仍未接入，导出部分保持【预留】。不新增表、列、枚举类型、错误码、端点或 MCP 工具，RV 计数不变（158）；不改实现（实现与单测本就取该读法）；`machine/registered-gaps.json` 未同步。
