# Specification Erratum — v6.11 (2026-12-15)

| Field | Value |
|---|---|
| Erratum ID | `OGB-SPEC-ERRATUM-2026-12-15-07` |
| Date | 2026-12-15 (Asia/Shanghai) |
| From | `OpenGameBase技术规格书_v6.10_公开版.md` (adopted 2026-12-15) |
| To | `OpenGameBase技术规格书_v6.11_公开版.md` |
| Gap | §16.2.1 requires per-leaf attribution rendering, but §19.6 had no rule for an expression facet |
| Status | **ADOPTED — attribution-text rules, no contract count change** |
| Contract counts | unchanged: 41 PG tables, 60 endpoints, 78 error codes, 25 enum types, 7 MCP tools, 158 RV |

> This is a **dated, versioned specification erratum**, not a silent edit. It is not legal advice.

## 1. What changed

§16.2.1 (adopted in v6.8) ends with a MUST: the attribution text renders **leaf by leaf** in the
written order of the expression, `OR` must convey "either may be chosen" and `AND` must list every
leaf. §19.6 (adopted in v6.5) had no branch for an expression facet at all, so that MUST had no rule
to land on. v6.11 closes the seam:

- rule 1 now states that lines are generated per facet in the fixed order `code` → `media` → `font`
  **and, inside a facet, per leaf in the written order of the expression**; a single-value facet is a
  one-leaf expression and has the same shape;
- rule 3 gains the expression branch: one line per leaf, `{SPDX}` holds that leaf's exact §16.2 id,
  `facetLabel` stays the facet, and the number of lines equals the number of leaves;
- new rule 4 fixes the connector wording as literal strings that MUST NOT be improvised: `OR` appends
  the fixed suffix `（可任选其一）` to **every** leaf line of that facet, `AND` appends nothing and
  simply lists every leaf, and a single leaf appends nothing;
- rule 5 now says that when the primary facet holds an expression, `suggestedCitation` is the
  **first leaf line** of that facet, including the `OR` suffix where it applies;
- rule 6 states the first-line invariant under expressions: the first line of `attribution.txt` is
  the first leaf line of the primary facet, and the overall order is `code` → `media` → `font` with
  the written leaf order inside a facet;
- rule 7 keeps the missing-field rules and keeps generating text for CC0 / Unlicense;
- new rule 8 defines when the header note 「本协议不要求署名，以下内容为作者建议」 appears. The note is a
  **global statement about the entry**, so it appears only when **every facet that produces a line
  has every leaf requiring no attribution** (judged by §16.2 `requires_attribution`), it appears
  exactly once, and it sits at the top of `attribution.txt`. If any leaf of any facet requires
  attribution, the note MUST NOT appear.

The chapter 19 RV item and the Appendix F item now name the expression case. The §19.1 row keeps the
reserved status and gains a note that the specification side is complete as of v6.11 while the
implementation is still outstanding.

## 2. Decisions recorded on 2026-12-15

| Question | Decision |
|---|---|
| Leaf rendering | one line per leaf, in the written order of the expression |
| `OR` wording | fixed suffix `（可任选其一）` appended to every leaf line of that facet |
| `AND` wording | no suffix; listing every leaf is the wording |
| First line under an expression | the first leaf line of the primary facet |
| CC0 / Unlicense header note | only when every leaf of every facet that produces a line requires no attribution |
| §19.1 row | stays 【预留】; a dated note records that the specification side is complete |

## 3. What this erratum does not do

- It adds no table, column, enum type, error code, endpoint or MCP tool.
- It does not change §16.2.1, §16.3, §16.3.1 or §3.3.
- It does not change the RV count (158).
- It does not touch the reference implementation: no attribution generator exists
  (`suggestedCitation` / `attributionTxt` / `attribution.txt` / `def …attribution` have zero hits in
  `apps/`, `scripts/` and `tests/`).
- It does not change `machine/registered-gaps.json`.
- It does not resolve G-48 or G-49, whose remaining work is implementation, and it does not touch the
  §3.3 `engine` multi-value parameter, which is still declared and unimplemented.

## 4. Required follow-up

Validators and regression tests move in an **independent batch**: a deterministic generator that
reuses `policy_v61._side` and `parse_expression` rather than a second copy, the per-leaf and
connector-suffix rules, the first-line invariant, the header-note condition, and the version pointers
to v6.11. Publishing `suggestedCitation` / `attributionTxt` into the public catalogue projection is a
separate, publication-visible step and is not part of that batch.

## 5. 中文摘要

本勘误让 §19.6 接住 §16.2.1 的表达式署名 MUST（v6.8 采纳时 §19.6 没有对应规则）。改动只在 §19.6 与两处验收项措辞：分面内**按叶子逐行**渲染，顺序为表达式书写顺序；`OR` 在该分面**每一个**叶子行末尾追加固定后缀 `（可任选其一）`，`AND` 不追加后缀、逐条列出即为措辞，单叶子不追加；主分面为表达式时 `suggestedCitation` 与 `attribution.txt` 首行 = 主分面**第一个叶子行**；CC0 / Unlicense 顶部注记「本协议不要求署名，以下内容为作者建议」是**全局陈述**，仅当**产生行的每一个分面、且每个分面的全部叶子**都不要求署名（按 §16.2 `requires_attribution`）时出现一次，任一叶子要求署名即不出现。§19.1 行保持【预留】，只加注记说明规格侧已补齐、实现仍待独立批次。不新增表、列、枚举类型、错误码、端点或 MCP 工具，RV 计数不变（158）；不触碰参考实现（当前无任何署名生成函数）；`machine/registered-gaps.json` 未同步。
