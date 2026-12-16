# Specification Erratum — v6.38 (2026-12-16)

| Field | Value |
|---|---|
| Erratum ID | `OGB-SPEC-ERRATUM_2026-12-16-10` |
| Date | 2026-12-16 (Asia/Shanghai) |
| From | `OpenGameBase技术规格书_v6.37_公开版.md` (adopted 2026-12-16) |
| To | `OpenGameBase技术规格书_v6.38_公开版.md` |
| Subject | §29.1 comparison set refresh (G-11) — nine sources added, the engine entry replaced, an `asOf` column added |
| Status | **ADOPTED — no MUST is narrowed, relaxed or removed** |
| Contract counts | 41 PG tables, 67 endpoints, 78 error codes, 26 enum types, 7 MCP tools, 166 RV — **all unchanged** |

> This is a **dated, versioned specification erratum**, not a silent edit. It is not legal advice.

## 1. What was out of date

§29.1's comparison set listed twelve peers and named **Godot AssetLib** as the primary engine
entry. The register's G-11 row asked for nine further sources and for that entry to be replaced.

A read-only check of `machine/ecosystem-sources.json` (97 sources) found that **every source
G-11 names is already recorded there**, including the Godot Asset Store announcement of
2026-05-22. The source register's own notes already say what §29.1 did not: `godot-asset-library`
is 「Deprecated and becoming read-only; indexes rather than hosts binaries. Section 29 must stop
treating it as the primary engine entry」, and `godot-wild-jam` is 「missing from spec comparison
set」. What was missing was the normative table, not the research.

## 2. What changed

**§29.1 gains an `asOf` column.** Rows 4 and 13–21 carry `2026-11-29`, the
`provenance.verifiedOn` of the source register. Rows 1–3 and 5–12 carry `—`.

**Row 4 is replaced.** `Godot AssetLib` becomes `Godot Asset Store` (announced 2026-05-22, fully
in Godot 4.7). The row records that the old library is deprecated and becoming read-only — it
indexes rather than hosts binaries — and that the new store's roadmap includes future trade and
donation features and that **not every item there is open**.

**Nine rows are added** (13–21): Open Source Games List, Open Source Game Clones, Libregamewiki,
itch.io Open Source tag, Flathub Games, F-Droid, Godot Wild Jam, LibreGaming, FreeGameDev.

**Two dated notes are appended under the table**: the `asOf` convention, and the Godot Asset
Store replacement rationale.

## 3. The honesty boundary on `asOf`

The source register's `provenance` states `projectReverified: false` and that 「Counts such as
OSGL 1708/325 and itch 3229 are the sources' own statements, not project audit results」. The new
rows therefore carry those numbers **as the sources' own statements**, marked in the row, and
never as project audit results. The existing twelve rows are marked `—` rather than back-filled:
**no dated re-verification of them happened in this batch, and none is recorded as if it had.**

## 4. What this erratum does not do

- It adds **no table, column, enum type, enum value, error code, endpoint, MCP tool, permission or
  RV**. Contract counts stay 41 / 67 / 78 / 26 / 7 / 166.
- It changes **no code** and makes no migration.
- It does **not** build the §29.6 carriers. `docs/landscape/` still holds only
  `out_of_scope.yaml`, whose `spec_version` still reads `v6.1`; `peers.yaml`,
  `capabilities.yaml`, `README.md`, `scripts/landscape_check.py` and `ogbctl landscape refresh`
  do not exist, so RV-29.1 and RV-29.2 remain unsatisfiable. That gap is registered separately
  as **G-71**.
- It does **not** move the version pointers; every validator and document still reads v6.37.
- It does not touch `machine/public-manifest.json` or `machine/registered-gaps.json` (both Tier A).
- Per §29.6's MUST and G-12, no comparison conclusion is written into site copy.

## 5. 中文摘要

v6.38 只刷新 §29.1 的对标集表格（G-11 的规格侧）：新增 `asOf` 列；第 4 行由 `Godot AssetLib`
换为 `Godot Asset Store`（2026-05-22 公告，Godot 4.7 完整接入；旧库已弃用并转为只读、只索引
不托管二进制；新店路线图含未来交易与捐赠功能，且并非每个条目都开源）；新增第 13–21 行共 9 个
来源（OSGL、Open Source Game Clones、Libregamewiki、itch.io Open Source 标签、Flathub Games、
F-Droid、Godot Wild Jam、LibreGaming、FreeGameDev）；表下新增两条带日期注记。**asOf 口径**：
第 4、13–21 行取 `machine/ecosystem-sources.json` 的 `provenance.verifiedOn`（2026-11-29），
该登记的 `projectReverified` 为 `false` 并自述「OSGL 1708/325 与 itch 3229 等数字是来源自己的
陈述，不是项目审计结果」，因此新增行里的数字一律标注为来源自述，**不写成项目审计结果**；第
1–3、5–12 行的 `asOf` 为 `—`，**不补录本批未发生的复核**。**未新增任何表、列、枚举类型、错误
码、端点、MCP 工具、权限项或 RV，不做迁移**；契约计数 41 表 / 67 端点 / 78 错误码 / 26 枚举
类型 / 7 MCP 工具 / 166 RV。**本勘误不移动版本指针**，指针批为下一批。§29.6 的载体缺失
（`peers.yaml` / `capabilities.yaml` / `README.md` / `scripts/landscape_check.py` /
`ogbctl landscape refresh` 均不存在，`out_of_scope.yaml` 的 `spec_version` 仍写 `v6.1`）另立
**G-71**，本批不做。v6.37 文件顶部加历史版本注记，**正文未改写**。
