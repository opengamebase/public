# Specification Erratum — v6.21 (2026-12-15)

| Field | Value |
|---|---|
| Erratum ID | `OGB-SPEC-ERRATUM-2026-12-15-17` |
| Date | 2026-12-15 (Asia/Shanghai) |
| From | `OpenGameBase技术规格书_v6.20_公开版.md` (adopted 2026-12-15) |
| To | `OpenGameBase技术规格书_v6.21_公开版.md` |
| Gap | G-54: §16.2 marks `OFL-1.1` as not OSI-approved while OSI's own list includes it. G-55: `OGA-BY-3.0` / `OGA-BY-4.0` are used as `spdx_id` but are not SPDX identifiers |
| Status | **ADOPTED — two factual corrections in §16.2; no contract count change** |
| Contract counts | unchanged: 41 PG tables, 60 endpoints, 78 error codes, 26 enum types, 7 MCP tools, 166 RV |

> This is a **dated, versioned specification erratum**, not a silent edit. It is not legal advice.

## 1. What changed

### G-54 — the `OFL-1.1` OSI cell

The §16.2 row for `OFL-1.1` carried ❌ in the OSI column. **OSI's own approved-licenses page
(`https://opensource.org/licenses`) lists `SIL OPEN FONT LICENSE / OFL-1.1 / Special Purpose`**,
read on 2026-12-15; SPDX `license-list-data` reports `isOsiApproved: true` for the same id. The ❌
was an error in the specification, not a position held by OSI. The cell is now ✅.

**Behavioural consequence, which must be carried by the implementation batch:** `is_osi_approved`
for `OFL-1.1` becomes `TRUE`, so §3.3's `osi_only=true` now **matches** `OFL-1.1` font entries
where it previously did not. `0001_baseline.py` still seeds `FALSE` for that row and
`tests/unit/test_licenses_seed_alignment.py` still reads v6.20, so neither moves in this batch.

### G-55 — `OGA-BY-3.0` / `OGA-BY-4.0` are not SPDX identifiers

The first column of §16.2 is named `spdx_id`, but those two ids are **not SPDX identifiers**: SPDX
`license-list-data` has no `OGA-*` entry (both detail files return 404) and OSI's list has none
either. They are **project-owned ids**, handled per OpenGameArt's definition, which §11.1 already
states.

v6.21 does **not** delete the two rows, does **not** rename them and does **not** rename the column.
It writes the fact into the specification and aligns three wordings that called the whitelist a list
of 「精确 SPDX id」: §16.2.1's background, §16.2.1's leaf rule and §3.3's v6.10 note now say
「精确 id」, and the leaf rule names the two exceptions explicitly.

## 2. Decisions recorded on 2026-12-15

| Question | Decision |
|---|---|
| G-54 direction | follow OSI's own list; the ❌ was a specification error |
| Evidence standard | OSI's own approved-licenses page, read 2026-12-15; SPDX's `isOsiApproved` corroborates |
| G-55 direction | keep both rows; declare them non-SPDX project ids; do not rename the column |
| Delete or rename the OGA rows | rejected; they are real licences §11.1 admits |
| Implementation | unchanged in this batch; seed and parity test move in the next one |
| Contract counts | unchanged |

## 3. What this erratum does not do

- It adds no table, column, enum type, endpoint, error code, MCP tool or RV.
- It does not change the implementation: the seed still writes `FALSE` for `OFL-1.1`.
- It does not change `machine/registered-gaps.json`.
- It makes no claim about any licence beyond the two facts above, and is not legal advice.

## 4. Required follow-up

An **independent batch** updates the `OFL-1.1` `is_osi_approved` value in `0001_baseline.py`, moves
the version pointers to v6.21, and regenerates the contract layer. The Tier A whitelist gains the
v6.21 specification and this erratum in the same batch as the specification.

## 5. 中文摘要

**G-54**：§16.2 的 `OFL-1.1` 行 OSI 列原为 ❌。2026-12-15 实读 OSI 官方清单 `https://opensource.org/licenses`，其中列有 `SIL OPEN FONT LICENSE / OFL-1.1 / Special Purpose`；SPDX `license-list-data` 的 `isOsiApproved: true` 与之一致。**该 ❌ 是规格的错误，不是 OSI 的立场**，本版更正为 ✅。**行为后果**：`is_osi_approved` 对 `OFL-1.1` 变为 `TRUE`，§3.3 的 `osi_only=true` 自此**会命中** `OFL-1.1` 字体条目；`0001_baseline.py` 的种子仍按旧规格写 `FALSE`，与 parity 测试一并在独立后续批次更新。**G-55**：§16.2 首列名为 `spdx_id`，但 `OGA-BY-3.0` / `OGA-BY-4.0` **不是 SPDX 标识符**——SPDX `license-list-data` 无 `OGA-*` 条目（两个 detail 文件均 404），OSI 清单中也没有；它们是**项目自有 id**，按 OpenGameArt 的定义处理（§11.1 已如此写明）。本版**不删这两行、不改名、不改列名**，只把事实写进规格，并把 §16.2.1 背景、§16.2.1 叶子规则与 §3.3 v6.10 注记里「精确 SPDX id」的措辞改为「精确 id」，叶子规则显式点名这两个例外。**MUST NOT**：不得因为 `OGA-BY-*` 非 SPDX 就当作未收录而拒收。**不新增表、列、枚举类型、错误码、端点、MCP 工具或 RV**，契约计数不变（41 / 60 / 78 / 26 / 7 / 166）；不改实现；`machine/registered-gaps.json` 未同步。
