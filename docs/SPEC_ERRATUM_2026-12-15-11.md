# Specification Erratum — v6.15 (2026-12-15)

| Field | Value |
|---|---|
| Erratum ID | `OGB-SPEC-ERRATUM-2026-12-15-11` |
| Date | 2026-12-15 (Asia/Shanghai) |
| From | `OpenGameBase技术规格书_v6.14_公开版.md` (adopted 2026-12-15) |
| To | `OpenGameBase技术规格书_v6.15_公开版.md` |
| Gap | v6.14 §8.7 fixed the allowed frontmatter keys at six, which excludes `schema_version` and contradicts the project's own convention |
| Status | **ADOPTED — allowed-key set corrected; no contract count change** |
| Contract counts | unchanged: 41 PG tables, 60 endpoints, 78 error codes, 26 enum types, 7 MCP tools, 160 RV |

> This is a **dated, versioned specification erratum**, not a silent edit. It is not legal advice.

## 1. What changed

v6.14 §8.7 fixed the allowed frontmatter keys at exactly six — `name` / `description` / `license` /
`compatibility` / `metadata` / `allowed-tools` — and made any other key a `3024`. That excludes
`schema_version`, which is the project's own convention:

- `validate_skill_md` has long recommended writing `schema_version` in the head, emitting only a
  `SCHEMA_VERSION_MISSING` **warning** when it is absent;
- the repository's own `skills/opengamebase/SKILL.md` carries `schema_version: 1.0` in its
  frontmatter.

Implementing v6.14 therefore rejected the project's own Skill package with
`FRONTMATTER_KEY_UNKNOWN: schema_version`, which contradicts both the existing convention and the
existing warning. v6.15 corrects the allowed-key set to **seven**:

- `schema_version` is allowed, **optional**, and MUST be a string;
- it maps to no section and **does not change** the `SCHEMA_VERSION_MISSING` warning — absence is
  still a warning, never an error;
- the constraints on the other six keys are unchanged, and v6.15 explicitly forbids relaxing them
  to accommodate this one.

RV-8.10 is reworded to say "keys outside the seven allowed keys" and to name the
`schema_version`-must-be-a-string case. The RV count does not change.

## 2. Decisions recorded on 2026-12-15

| Question | Decision |
|---|---|
| Delete the key from the repository's own SKILL.md | rejected |
| Reverse the existing `SCHEMA_VERSION_MISSING` warning | rejected |
| Allow the key | adopted: seventh allowed key, optional, string, no section mapping |
| Does the warning become an error | no; absence stays a warning |
| Relax the other six keys | forbidden |

## 3. What this erratum does not do

- It adds no table, column, enum type, endpoint, error code, MCP tool or RV.
- It does not change §8.1's mandatory sections or §8.2's validator semantics.
- It does not change the `SCHEMA_VERSION_MISSING` warning.
- It does not decide G-62, the seven-section versus nine-section discrepancy.
- It does not change `machine/registered-gaps.json`.

## 4. Required follow-up

The **independent batch** updates the implementation's allowed-key set and its test, moves the
version pointers to v6.15 and regenerates the contract layer. The Tier A whitelist gains the v6.15
specification and this erratum in the same batch as the specification, so the published snapshot
carries no dangling link.

## 5. 中文摘要

v6.14 §8.7 把 frontmatter 允许键写死为恰好六个（`name` / `description` / `license` / `compatibility` / `metadata` / `allowed-tools`），多余键即 `3024`——这排除了 `schema_version`，而它正是本项目既有约定：`validate_skill_md` 早已建议在前言写明 `schema_version`（缺失只发 `SCHEMA_VERSION_MISSING` **warning**），仓库自带的 `skills/opengamebase/SKILL.md` 的 frontmatter 也确实带 `schema_version: 1.0`。按 v6.14 实现会把项目自己的 Skill 判为 `FRONTMATTER_KEY_UNKNOWN: schema_version`，与既有约定和既有 warning 自相矛盾。v6.15 把允许键更正为**七个**：

- `schema_version` 允许、**可选**、**必须为字符串**；
- 不映射到任何节，**不改变** `SCHEMA_VERSION_MISSING` 的语义——缺失仍只是 warning，绝不是 error；
- 其余六个键的约束不变，并明令**不得**为容纳它而放宽那六个键。

RV-8.10 措辞同步为「七个允许键之外的键」并点名 `schema_version` 非字符串的情形；RV 计数不变。**不新增表、列、枚举类型、错误码、端点、MCP 工具或 RV**；契约计数不变（41 表 / 60 端点 / 78 错误码 / 26 枚举 / 7 MCP / 160 RV）。不裁决 G-62；`machine/registered-gaps.json` 未同步。
