# Specification Erratum — v6.16 (2026-12-15)

| Field | Value |
|---|---|
| Erratum ID | `OGB-SPEC-ERRATUM-2026-12-15-12` |
| Date | 2026-12-15 (Asia/Shanghai) |
| From | `OpenGameBase技术规格书_v6.15_公开版.md` (adopted 2026-12-15) |
| To | `OpenGameBase技术规格书_v6.16_公开版.md` |
| Gap | G-62: §8.1 said seven mandatory SKILL.md sections while the shared validator requires nine |
| Status | **ADOPTED — mandatory-section set tightened to nine; no contract count change** |
| Contract counts | unchanged: 41 PG tables, 60 endpoints, 78 error codes, 26 enum types, 7 MCP tools, 160 RV |

> This is a **dated, versioned specification erratum**, not a silent edit. It is not legal advice.

## 1. What changed

§8.1 read 「七节必填」 and listed `## Dependencies` and `## Security` as optional; §8.2's code
skeleton `REQUIRED_SECTIONS` was also seven; but
`packages/shared_schemas/shared_schemas/skill_md.py:13` has required **nine** sections all along.
The §4.1 G-30 row additionally claimed §8.1 fixes nine mandatory sections, which the body never
said. v6.16 resolves G-62 **in favour of nine**:

- §8.1 now reads 「九节必填」 and `## Dependencies` and `## Security` are rows of the mandatory table;
- `## Dependencies`: write `无` / `none` / `n/a` / `-` when there is none; otherwise every dependency
  is `` - `kind/name@版本范围` `` in **backticks**, `kind` MUST be `skill` or `asset`, the version range
  MUST match `^[<>~^=]*\d+(\.\d+){0,2}$`, and the reference MUST contain `@` and MUST NOT start with it;
- `## Security`: MUST explicitly declare whether network is needed (the body contains `network` or
  `网络`) **and** MUST declare the file/path access scope (contains `file` / `文件` / `path`);
- the optional list keeps only `## Limitations` and `## Examples`;
- §8.2's skeleton `REQUIRED_SECTIONS` becomes nine;
- the chapter 7 request schema's 「七节」 wording becomes 「九节」;
- §8.7's disclosure note is replaced by the ruling: the frontmatter layer now maps onto a
  nine-section §8.1, and `allowed-tools` still MUST NOT widen what `## Security` declares.

**This is a tightening, not a relaxation.** `## Security` is the gate that declares network and file
scope; a record without it has no security declaration at all. A missing section is `3024` and MUST
NOT be downgraded to a warning.

**The implementation is not changed**: `skill_md.py` already required nine sections, so this erratum
makes the specification catch up with the implementation.

## 2. Decisions recorded on 2026-12-15

| Question | Decision |
|---|---|
| Seven or nine | nine; `Dependencies` and `Security` are mandatory |
| Is this a relaxation | no; it is a tightening, and a missing section stays `3024` |
| Does `## Security` stay a warning | no; absence is an error |
| Change the implementation | no; it already requires nine |
| Add an RV | not in this batch; the existing RV-8.1 already covers "missing section → 3024" |

## 3. What this erratum does not do

- It adds no table, column, enum type, endpoint, error code, MCP tool or RV.
- It does not change the implementation, the validators or the tests.
- It does not change the §8.7 frontmatter layer's own rules.
- It does not change `machine/registered-gaps.json`.

## 4. Required follow-up

The version pointers move to v6.16 in an **independent batch**; no validator or regression test change
is required, because the implementation already matches the adopted ruling. The Tier A whitelist
gains the v6.16 specification and this erratum in the same batch as the specification.

## 5. 中文摘要

§8.1 原写「七节必填」并把 `## Dependencies` / `## Security` 列为可选节，§8.2 骨架的 `REQUIRED_SECTIONS` 也是七节，而实现 `packages/shared_schemas/shared_schemas/skill_md.py:13` 一直是**九节**；登记册 G-30 行还声称 §8.1 固定九节，正文并无此说。v6.16 **以九节为准**裁决 G-62：§8.1 改为「九节必填」，`## Dependencies` 与 `## Security` 进入必填表；`## Dependencies` 无依赖时整段写 `无` / `none` / `n/a` / `-`，否则每条写作 `` - `kind/name@版本范围` ``（**反引号包裹**），`kind` 只能是 `skill` 或 `asset`，版本范围须匹配 `^[<>~^=]*\d+(\.\d+){0,2}$`，必须含 `@` 且不以 `@` 开头；`## Security` **必须**显式声明是否需要网络（出现 `network` 或 `网络`）**且必须**声明文件/路径访问范围（出现 `file` / `文件` / `path`）；可选节只剩 `## Limitations` 与 `## Examples`；§8.2 骨架改为九节；第七章请求 schema 的「七节」改为「九节」；§8.7 的披露注记改为裁决说明。**这是收紧而非放宽**——`## Security` 是网络/文件范围声明的闸门，缺它等于没有安全声明，缺失一律 `3024`，**不得**降级为 warning。**实现不改**（本就是九节），本批只让规格追上实现。**不新增表、列、枚举类型、错误码、端点、MCP 工具或 RV**，契约计数不变（41 / 60 / 78 / 26 / 7 / 160）。
