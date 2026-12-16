# Specification Erratum — v6.14 (2026-12-15)

| Field | Value |
|---|---|
| Erratum ID | `OGB-SPEC-ERRATUM-2026-12-15-10` |
| Date | 2026-12-15 (Asia/Shanghai) |
| From | `OpenGameBase技术规格书_v6.13_公开版.md` (adopted 2026-12-15) |
| To | `OpenGameBase技术规格书_v6.14_公开版.md` |
| Gap | G-30: Agent Skill frontmatter and package-directory contract are absent from the skill shape rules |
| Status | **ADOPTED — optional additional layer; RV count changes** |
| Contract counts | RV **159 → 160**; tables 41, endpoints 60, error codes 78, enum types 26, MCP tools 7 unchanged; no new table or column |

> This is a **dated, versioned specification erratum**, not a silent edit. It is not legal advice.

## 1. What changed

v6.14 adds §8.7: SKILL.md frontmatter as an **optional additional layer**, plus a package-directory
contract.

- **It never replaces a section.** §8.1's mandatory sections stay mandatory and a missing one is
  still `3024 SKILL_MD_INVALID`. `## Keywords` (trigger selection) and `## Security` (declared
  network/file scope) carry information frontmatter does not, and MUST NOT be dropped or weakened
  because frontmatter exists.
- **Exactly six keys are allowed** — `name` / `description` / `license` / `compatibility` /
  `metadata` / `allowed-tools` — and any other key is `3024`.
- **Value constraints and mapping**: `name` matches `^[a-z0-9-]+$`, no leading, trailing or doubled
  hyphen, at most 64 characters, and MUST equal the package directory name; `description` is
  non-empty, at most 1024 characters, and MUST NOT contain `<` or `>`; `compatibility` is a string of
  at most 500 characters; `allowed-tools` is an inline list; `license` is a string; `metadata` is a
  flat map with at most one level of indentation. None of them overrides a section or the item's
  licence facets; `allowed-tools` MUST NOT widen the scope `## Security` declares.
- **Standard-library constraint**: the validators use only the Python standard library and MUST NOT
  pull in PyYAML, so frontmatter supports single-line scalars, inline lists and a flat `metadata` map
  only. Anchors, aliases, block scalars (`|` / `>`), nested maps, flow maps and tags are rejected.
- **Package-directory contract**: the package root may contain only `SKILL.md` plus `references/`,
  `scripts/` and `assets/`; referenced paths MUST exist; there MUST NOT be a symlink escaping the
  package root, a `.git` directory or a hidden file; the catalogue index and the directory tree MUST
  agree.
- **Migration scope**: because the layer is optional, existing records keep passing without
  migration, and that MUST NOT become a de-facto forced migration. The 2026-12-03 measurement is
  4,849 internal candidates, of which the skills category holds **643** with
  `skill_md_validation = not_run` (that value records that the sandbox never ran, not that the
  static shape was never checked). Before any record enables frontmatter, a **read-only inventory**
  MUST be produced per record; the inventory MUST NOT modify anything, and frontmatter MUST NOT be
  generated in bulk, because that would manufacture declarations the author never made.
- **RV-8.10** is added, so the RV count moves from 159 to 160.

## 2. Decisions recorded on 2026-12-15

| Question | Decision |
|---|---|
| Replace or add | add; frontmatter never replaces a §8.1 section |
| Required or optional | optional; existing records keep passing |
| Allowed keys | exactly six; any other key is `3024` |
| `name` | `^[a-z0-9-]+$`, ≤ 64, no leading/trailing/doubled hyphen, MUST equal the directory name |
| `description` | non-empty, ≤ 1024, no `<` or `>` |
| Parser | standard library only; a restricted subset, no PyYAML |
| Evidence gate | unchanged; frontmatter does not turn `not_run` into `passed` |
| Migration | read-only inventory first; no bulk generation |

## 3. What this erratum does not do

- It adds no table, column, enum type, endpoint, error code or MCP tool.
- It does not change §8.1's mandatory sections or §8.2's validator semantics.
- It does not change the implementation: `skill_md.py` still parses no frontmatter.
- It does not decide the §8.1 seven-section versus `skill_md.py` nine-section discrepancy, which is
  registered separately as G-62.
- It does not relax any evidence gate and does not run any sandbox.
- It does not change `machine/registered-gaps.json`.

## 4. Required follow-up

An **independent batch** adds the restricted frontmatter parser and the package-directory checks to
  `packages/shared_schemas/shared_schemas/skill_md.py`, keeps the standard-library-only rule, moves
  the version pointers to v6.14 and regenerates the contract layer. The Tier A whitelist gains the
  v6.14 specification and this erratum in the same batch as the specification, so the published
  snapshot carries no dangling link.

## 5. 中文摘要

v6.14 新增 §8.7：SKILL.md frontmatter 作为**可选附加层**，外加包目录契约。**永不替代** §8.1 的任何一节——必填节仍必填，缺任一节仍 `3024`；`## Keywords`（触发选择）与 `## Security`（声明的网络/文件范围）承载 frontmatter 不承载的信息，**不得**因有 frontmatter 而省略或弱化。**恰好六个允许键**：`name` / `description` / `license` / `compatibility` / `metadata` / `allowed-tools`，多余键即 `3024`。取值：`name` 须 `^[a-z0-9-]+$`、不得首尾或连续连字符、≤ 64 且**必须等于包目录名**；`description` 非空、≤ 1024、**不得**含 `<` / `>`；`compatibility` 为 ≤ 500 字符串；`allowed-tools` 为行内列表且**不得放宽** `## Security` 声明的范围；`license` 不映射任何节且**不得**覆盖许可分面；`metadata` 为至多一层缩进的扁平映射且**不得**承载许可 / 安全 / 权限 / 署名语义。**标准库约束**：校验器只用 Python 标准库、**不得**引入 PyYAML，故只支持单行标量、行内列表与扁平 `metadata`；锚点、别名、块标量、嵌套映射、流式映射、标签一律拒绝。**包目录契约**：根目录只允许 `SKILL.md` 与 `references/` / `scripts/` / `assets/`；引用路径必须存在；不得有逃逸包根的符号链接、`.git` 或隐藏文件；目录索引与目录树必须一致。**迁移范围**：因是可选层，既有记录无需迁移即可继续通过，且**不得**变成事实强制；2026-12-03 实测 4,849 条内部候选中 skills 品类 **643 条**为 `skill_md_validation = not_run`（该值记录沙箱未跑，不是静态形状未检）；启用前**必须**先出**只读盘点**，盘点不得修改任何记录，**不得**批量自动生成 frontmatter。新增 **RV-8.10**。**契约计数变化**：RV 159 → **160**；表 41 / 端点 60 / 错误码 78 / 枚举 26 / MCP 7 不变，无新增表或列。本勘误**不裁决** §8.1 七节与 `skill_md.py` 九节的分歧（另登记为 G-62）。
