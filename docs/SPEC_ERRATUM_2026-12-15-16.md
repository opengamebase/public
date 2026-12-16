# Specification Erratum — v6.20 (2026-12-15)

| Field | Value |
|---|---|
| Erratum ID | `OGB-SPEC-ERRATUM-2026-12-15-16` |
| Date | 2026-12-15 (Asia/Shanghai) |
| From | `OpenGameBase技术规格书_v6.19_公开版.md` (adopted 2026-12-15) |
| To | `OpenGameBase技术规格书_v6.20_公开版.md` |
| Gap | G-22: chapter 15 Phase 0 item P0-4 cites `RV-6.1…6.5` as acceptance criteria, but chapter 6 defined none |
| Status | **ADOPTED — five regression verification points added; RV count changes** |
| Contract counts | RV **161 → 166**; tables 41, endpoints 60, error codes 78, enum types 26, MCP tools 7 unchanged |

> This is a **dated, versioned specification erratum**, not a silent edit. It is not legal advice.

## 1. What changed

Chapter 6 defined the error-code table and the exception policy but had no `### RV` list, while
chapter 15's P0-4 (error codes and logging) used `RV-6.1…6.5` as its acceptance criteria.
`tools/verify_report.json` therefore reported 「被引用但无定义行: 1 个, 例 ['RV-6.1']」.

v6.20 adds the five points at the end of chapter 6, adopting the candidate wording drafted on
2026-11-30 in `docs/SPEC_V6.2_DRAFT.md` Appendix D.2:

- **RV-6.1** the authoritative §6.2 table, the generated API error-code artifacts and the frontend
  dispatch table have the same symbols and the same count; a missing or extra symbol fails;
- **RV-6.2** every API error response uses a §6.2 symbol; an unmapped exception becomes a documented
  5xx symbol, never a 200 or a bare stack trace to the client;
- **RV-6.3** the structured application log binds a request id and the error-code symbol on every
  error line used for support;
- **RV-6.4** if an error sink is configured, 5xx events carry the same §6.2 symbol and do not include
  secrets or unnecessary personal data;
- **RV-6.5** a chapter 12 runbook path can take one sample 5xx from the error symbol through the log
  (and the sink, if configured) back to the corresponding §6.2 row.

Appendix D.1 — the §1.2 pin update, G-21 — was already adopted in v6.18, so this completes the
appendix. The checker was **not** relaxed; the report must clear because the definitions now exist.

## 2. Decisions recorded on 2026-12-15

| Question | Decision |
|---|---|
| Define the five points, or fix the chapter 15 citation | define them (option a) |
| Source of the wording | `SPEC_V6.2_DRAFT.md` Appendix D.2, drafted 2026-11-30; not invented here |
| Relax the checker to silence the report | forbidden |
| Contract counts | RV 161 → 166; everything else unchanged |

## 3. What this erratum does not do

- It adds no table, column, enum type, endpoint, error code or MCP tool.
- It does not change the implementation.
- It does not change chapter 15's P0-4 row, which now resolves to real definitions.
- It does not change `machine/registered-gaps.json`.

## 4. Required follow-up

An **independent batch** moves the version pointers to v6.20, updates the hard-coded RV count from
161 to 166 in `scripts/build_agent_layer.py`, `scripts/check_agent_layer.py`,
`scripts/check_docs_i18n.py`, `docs/SPECIFICATION-en.md` and `AGENTS.md`, and regenerates the
contract layer. The Tier A whitelist gains the v6.20 specification and this erratum in the same batch
as the specification.

## 5. 中文摘要

第六章定义了错误码表与异常策略但没有 `### RV` 小节，而第十五章 Phase 0 的 P0-4（错误码与日志）以 `RV-6.1…6.5` 作验收标准，`tools/verify_report.json` 因此报「被引用但无定义行: 1 个, 例 ['RV-6.1']」。v6.20 在第六章末补齐五条，采纳 `docs/SPEC_V6.2_DRAFT.md` 附录 D.2 于 2026-11-30 起草的候选措辞（**非本批发明**）：RV-6.1 §6.2 权威表 / 生成的错误码产物 / 前端分派表符号与数量一致；RV-6.2 每个 API 错误响应都用 §6.2 符号，未映射异常落到有文档的 5xx、绝不返回 200 或裸堆栈；RV-6.3 结构化日志在每条支持用错误行上绑定 request id 与错误码符号；RV-6.4 若配置错误汇聚，5xx 事件携带同一符号且不含密钥或多余个人数据；RV-6.5 第十二章 runbook 能从错误符号经日志回溯到 §6.2 对应行。附录 D.1（§1.2 pin，G-21）已在 v6.18 采纳，本版把该附录做完。**不放宽检查器**——报告应当因为定义已存在而消失。**契约计数变化**：RV 161 → **166**；表 41 / 端点 60 / 错误码 78 / 枚举 26 / MCP 7 不变。不改实现、不改第十五章 P0-4 行（它现在指向真实定义）；`machine/registered-gaps.json` 未同步。
