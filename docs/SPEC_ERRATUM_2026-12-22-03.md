# Specification Erratum — v6.46 → v6.47 (2026-12-22, WP-10: the eighth MCP tool)

| Field | Value |
|---|---|
| Erratum ID | `OGB-SPEC-ERRATUM_2026-12-22-03` |
| Date | 2026-12-22 (Asia/Shanghai) |
| From | `OpenGameBase技术规格书_v6.46_公开版.md` |
| To | `OpenGameBase技术规格书_v6.47_公开版.md` |
| Subject | §7.1 grows from 7 to **8** MCP tools: `ogb_list_types` |
| Decision | `docs/DECISION_2026-12-22-03.md` |
| Status | **ADOPTED — owner-authorised; version bumped because a contract count changes** |
| Contract counts | 41 PG tables, 67 endpoints, 78 error codes, 26 enum types, **8 MCP tools (was 7)**, 166 RV |

> This is a **dated, versioned specification erratum**, not a silent edit. It is not legal advice.

## 1. What the owner authorised on 2026-12-22

Three rulings: bump the version to **v6.47** (every previous contract-count change came with a
version bump); counts come **only from the local public catalogue projection** (no new HTTP
endpoint); and the eighth tool is **`ogb_list_types`**, callable with no arguments.

## 2. What changed

§7.1's tool table gains row 8, `ogb_list_types` — 列出过滤字段的合法取值与公开目录计数, with
no HTTP endpoint. §7.3 gains the tool's `inputSchema` and `outputSchema` plus a dated note;
a dated note after §7.1's table records the six contract MUSTs. The introduction line, the §7.1
heading, RV-7.1 and the P2-1 task row record the count change **as dated additions**; the v6.2
statement that the frozen tool names stay at seven is historical text and is not rewritten.

The tool's contract, in short:

- legal values come only from the specification enums (`engine_type` / `game_kind` /
  `asset_type` / `skill_category` / `test_status`) and §16.2's SPDX table; `tags` / `platform` /
  `format` are **not** enums and get no invented value list (`valueSource = free_text`, empty
  `values`);
- counts come only from the local public projection (`docs/catalog.json` or
  `OGB_LOCAL_CATALOG`), never from a database or a live service, and the tool does not call `api`;
- when the public catalogue carries no such field the answer must be `inCatalog = false`,
  `entryCount = 0`, `values = []` with a note saying so — never something a caller can read as
  「有数据但 0 条匹配」;
- values present in the catalogue but outside the legal set must be listed in `unlistedValues`;
- an unavailable value source or catalogue must return an error, never an empty success;
- the tool returns no entries and writes neither the usage audit ledger nor local receipts.

## 3. What deliberately did not change

- **No HTTP endpoint** is added (§3.2 stays at 67 endpoints), and no error code, enum type, enum
  value, table, column, permission or RV is added; RV total stays 166.
- §7.3's frozen blocks and the existing 注意 block are untouched; notes are appended after them.
- No validation is relaxed.

## 4. What this erratum does not do

- It does **not** claim that any endpoint, tool or catalogue is live.
- It does **not** decide the separate observation that §3.3's parameter table lists no `cursor`
  row although the five search endpoints accept `cursor`.

## 5. 中文摘要

按所有者 2026-12-22 裁决，规格书升版至 **v6.47**：§7.1 工具清单由 7 个扩为 **8 个**，新增
`ogb_list_types`（列出过滤字段的合法取值与本地公开目录计数，**无 HTTP 端点**），§7.3 给出它的
inputSchema / outputSchema 与六条契约 MUST，RV-7.1 的计数由 7 改为 8；**不新增任何端点、错误码、
枚举类型、枚举值、表、列、权限项或 RV，不做迁移**；契约计数 41 表 / 67 端点 / 78 错误码 /
26 枚举类型 / **8 MCP 工具** / 166 RV。历史文本（v6.2 的「仍为 7 个」等）一律未改写，改为追加带日期注记。
