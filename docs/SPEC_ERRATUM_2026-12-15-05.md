# Specification Erratum — v6.9 (2026-12-15)

| Field | Value |
|---|---|
| Erratum ID | `OGB-SPEC-ERRATUM-2026-12-15-05` |
| Date | 2026-12-15 (Asia/Shanghai) |
| From | `OpenGameBase技术规格书_v6.8_公开版.md` (adopted 2026-12-15) |
| To | `OpenGameBase技术规格书_v6.9_公开版.md` |
| Gap | v6.2 delivery note open item: "§16.3 兼容性算法按分面判定" |
| Status | **ADOPTED — semantic addition, no contract count change** |
| Contract counts | unchanged: 41 PG tables, 60 endpoints, 78 error codes, 25 enum types, 7 MCP tools, 158 RV |

> This is a **dated, versioned specification erratum**, not a silent edit. It is not legal advice.

## 1. What changed

### 1.1 §16.3.1 facet-vector compatibility (the v6.2 open item)

The v6.2 delivery note registered that §16.3 still compared a **single licence pair** while §2.4
had already split the licence into five facets, so "open-source code + non-free media" could be
judged mixable — exactly the failure mode G-02 exists to prevent. v6.9 adds §16.3.1:

- new `check_facets(upstream_facets, downstream_facets=None)`; `check()` keeps its pair semantics;
- **non-free gate, unconditional**: any upstream facet that is `unlicensed` / `non-free` /
  `mixed`, or `data_freedom = commercial`, makes that facet `unknown` and **MUST NOT** be judged
  compatible, with a warning that the combined work must not be claimed open source;
- `not-applicable` facets impose no constraint; an **undeclared** upstream facet is `unknown` —
  never a silent pass;
- cross-facet pairing runs §16.3's 8 steps only when both sides declare a licence;
- facets combine by the **strictest** result (`incompatible` > `unknown` > `compatible`);
  `data_freedom` participates in the gate only;
- **counter-example lock**: code in the §16.2 whitelist with `non-free` / `unlicensed` / `mixed`
  media MUST NOT be judged compatible against any downstream, and a regression test must lock it.

No table, column, enum type, error code, endpoint or MCP tool is added; the facets already live on
the entity tables.

## 2. Decisions recorded on 2026-12-15

| Question | Decision |
|---|---|
| API shape | new `check_facets`; `check()` unchanged |
| Non-free facets | `unknown` plus warning — never `compatible`; not `incompatible`, to avoid rejecting lawful submissions on a heuristic |
| Undeclared upstream facet | `unknown`, no silent pass |
| Downstream facets | optional; without them only the non-free gate runs |

## 3. What this erratum does not do

- It adds no table, column, enum type, error code, endpoint or MCP tool.
- It does not touch the reference implementation: `license_compat` still exposes only `check()`,
  and `/api/v1/compose/precheck` still reads the legacy single licence.
- It does not change `machine/registered-gaps.json`.
- It does not resolve G-26, §19.6 expression attribution rendering, or the §3.3 multi-value /
  `osi_only` licence filter.

## 4. Required follow-up

Validators and regression tests move in an **independent batch**: `check_facets` in
`app/services/license_compat.py`, the counter-example test, wiring `/compose/precheck` to the facet
path, and the version pointers to v6.9.

## 5. 中文摘要

本勘误新增 §16.3.1 分面向量判定，收口 v6.2 交付说明登记的「§16.3 仍按单一许可对判定」开放项：新增 `check_facets(upstream_facets, downstream_facets=None)`，`check()` 单对语义不变；**非自由闸门无条件生效**——upstream 任一许可分面为 `unlicensed` / `non-free` / `mixed`，或 `data_freedom = commercial`，该分面判 `unknown` 且 **MUST NOT 判为兼容**，附「混合后整体不得声称开源」的 warning；`not-applicable` 不产生约束，**未声明**的分面按 `unknown`、不得默认放行；跨分面配对只在两侧都声明许可时按 §16.3 八条判定；各分面取**最严**结论，`data_freedom` 只参与闸门；**反例锁死**：代码命中白名单而 media 为非自由的条目，对任何 downstream 都不得判为兼容，须有回归测试。不新增表、列、枚举类型、错误码、端点或 MCP 工具；不触碰参考实现；校验器与回归测试在独立后续批次。
