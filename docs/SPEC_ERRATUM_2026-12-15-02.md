# Specification Erratum — v6.6 (2026-12-15)

| Field | Value |
|---|---|
| Erratum ID | `OGB-SPEC-ERRATUM-2026-12-15-02` |
| Date | 2026-12-15 (Asia/Shanghai) |
| From | `OpenGameBase技术规格书_v6.5_公开版.md` (adopted 2026-12-15) |
| To | `OpenGameBase技术规格书_v6.6_公开版.md` |
| Gap | `docs/SPEC_GAP_REGISTER.md` G-50, G-51, G-52 |
| Status | **ADOPTED — text correction only** |
| Contract counts | unchanged: 41 PG tables, 59 endpoints, 78 error codes, 25 enums, 7 MCP tools, 158 RV |

> This is a **dated, versioned specification erratum**, not a silent edit. It is not legal
> advice. It does not change any table, enum, error code, endpoint or MCP tool, so every
> already-counted contract number stays the same.

## 1. What changed

### 1.1 §16.3 decision order now covers all 28 rows (G-50)

v6.2 expanded the §16.2 whitelist from 16 to 28 rows but left §16.3's decision order enumerating
four identifiers, so every `2.0` / `2.1` series and `-or-later` variant fell to step 8 `unknown`.
v6.6 generalises the branches:

- step 4 downstream: `{GPL-3.0-only, AGPL-3.0-only}` → every §16.2 row with `category = copyleft`;
- step 5 upstream: `{LGPL-3.0-only, MPL-2.0}` → every row with `category = weak_copyleft`;
- step 6 is driven by the `share_alike` column and excludes every row whose §16.2
  share-alike cell is conditional — `LGPL-2.0-*` / `LGPL-2.1-*` / `LGPL-3.0-*` (「⚠️ 库边界」),
  `MPL-2.0` (「⚠️ 文件级」) and `OFL-1.1` (「⚠️ 字体自身」) — because their obligation does not
  extend to the combined work; firing step 6 on them would reject lawful combinations.

A new **reserved-pair** rule (MUST) makes the following combinations fall to step 8 `unknown` —
neither compatible nor incompatible:

- `Apache-2.0` upstream × `GPL-2.0-only` / `GPL-2.0-or-later` downstream;
- upstream and downstream both copyleft-family (`category ∈ {weak_copyleft, copyleft}`) where
  step 5 does not fire, including same-family upgrades such as
  `GPL-2.0-or-later → GPL-3.0-or-later` and `GPL-3.0-only → GPL-3.0-or-later`.

Step 8's `MUST NOT 判为兼容` fallback and the chapter 16 RV 「反例锁死」
(`LGPL-3.0-only → GPL-3.0-only` must be `copyleft-viral`) are unchanged. The performance note now
reads `28×28=784` instead of `16×16=256`.

### 1.2 §11.1 admission summary aligned with §16.2 (G-51)

The §11.1 summary table is now row-for-row identical to §16.2's `acceptable_for_code` /
`acceptable_for_assets` columns: 21 code identifiers and 14 asset identifiers, `OFL-1.1` instead
of `SIL OFL 1.1`, `CC-BY-3.0` / `CC-BY-SA-3.0` marked `is_spdx_deprecated`, and GPL / LGPL / AGPL /
MPL removed from the asset row. Shaders and other code-like assets are reviewed on the code side
(`kind=code`, G-10) and are no longer listed as assets.

### 1.3 Two acceptance items say 28 rows (G-52)

The chapter 16 RV item and the Appendix F (continued) Go/No-Go item read 28 rows instead of 16.
The RV count (158) is unchanged.

### 1.4 §16.4 batch-response example corrected

The example showed `GPL-3.0-only` into a `MIT` project with `reason: "copyleft-viral"`. Under the
decision order that pair is decided by step 6, so the reason is now `sa-mismatch`.

## 2. Decisions recorded on 2026-12-15

| Question | Decision |
|---|---|
| Same-family copyleft combinations | fall to `unknown`; step 6 does not apply |
| `Apache-2.0` × `GPL-2.0-only` / `GPL-2.0-or-later` | fall to `unknown`; not judged compatible or incompatible |
| §16.4 example vs decision order | the decision order wins; the example was corrected |
| `license_compatibility.compatible BOOLEAN NOT NULL` vs step 8 `compat=null` | not changed in this batch; registered as G-57 |

## 3. What this erratum does not do

- It does not create, rename or drop any table or column.
- It does not change the §16.2 table, the §16.4 endpoint table or any endpoint contract.
- It does not touch the reference implementation. `app/services/license_compat.py` still does not
  exist and `tests/unit/test_license_compat.py` still does not exist (G-56).
- It does not change `machine/registered-gaps.json`; G-50…G-57 stay `PROPOSED_NOT_APPLIED` until
  the validator and regression batch lands, following the G-46 precedent.
- It does not resolve G-53, G-54, G-55 or G-57.

## 4. Required follow-up

Validators and regression tests move in an **independent batch** after this erratum:
`tools/verify_spec.py`, `tools/check_alignment.py`, `scripts/build_agent_layer.py`, the machine
exports, the public manifest and `tests/unit/test_v62_review_isolation.py` still point at v6.5 and
must move to v6.6 together. `machine/contract-manifest.json` `specVersion` follows the
specification version; the export build date is not advanced by this erratum. The 28 × 28 = 784
combination regression required by §16.3 belongs to the implementation batch (G-56).

## 5. 中文摘要

本勘误把 §16.3 的兼容性决策顺序扩张到覆盖 §16.2 全部 28 行（第 4 条 downstream 扩为全部 `category = copyleft` 行，第 5 条 upstream 扩为全部 `category = weak_copyleft` 行，第 6 条按 `share_alike` 列生效，并排除 §16.2 中「相同方式」标为 ⚠️ 的 LGPL/MPL/OFL 各行），并新增「保留组合」MUST 规则：`Apache-2.0 × GPL-2.0-only / GPL-2.0-or-later`，以及 upstream 与 downstream 同为 copyleft 家族且第 5 条未命中的组合（含同族升级），一律落第 8 条 `unknown`，不判兼容也不判不兼容。第 8 条「MUST NOT 判为兼容」的兜底与第十六章 RV「反例锁死」不变；性能注记由 `16×16=256` 改为 `28×28=784`。§11.1 收录政策摘要与 §16.2 的 `acceptable_for_code` / `acceptable_for_assets` 逐行对齐（代码 21 个、素材 14 个，`SIL OFL 1.1` 改为 `OFL-1.1`，CC 3.0 两条标注 `is_spdx_deprecated`，GPL/LGPL/AGPL/MPL 移出素材行，着色器按代码侧审查）。第十六章 RV 与附录 F（续）的「16 行」改为「28 行」，RV 总数 158 不变。§16.4 批量判定示例中 `GPL-3.0-only → MIT` 的 reason 依决策顺序由 `copyleft-viral` 改为 `sa-mismatch`。不新增、不改名、不删除任何表或列；不改动端点契约；不触碰参考实现；`machine/registered-gaps.json` 维持 `PROPOSED_NOT_APPLIED`，待校验器与回归批次。
