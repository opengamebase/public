# Specification Erratum — v6.34 (2026-12-16)

| Field | Value |
|---|---|
| Erratum ID | `OGB-SPEC-ERRATUM_2026-12-16-06` |
| Date | 2026-12-16 (Asia/Shanghai) |
| From | `OpenGameBase技术规格书_v6.33_公开版.md` (adopted 2026-12-16) |
| To | `OpenGameBase技术规格书_v6.34_公开版.md` |
| Gap | G-57 — §16.3 step 8 requires `compat=null`, but the DDL declares `compatible BOOLEAN NOT NULL` |
| Status | **ADOPTED — specification text only; no migration in this batch** |
| Contract counts | 41 PG tables, 67 endpoints, 78 error codes, 26 enum types, 7 MCP tools, 166 RV — **all unchanged** |

> This is a **dated, versioned specification erratum**, not a silent edit. It is not legal advice.

## 1. Why the column must be nullable

§16.3 makes three statements that only hold together when `compatible` is nullable:

1. Step 8: 「其余 → 未知，`compat=null`，`reason='unknown'`（MUST NOT 判为兼容）」.
2. The DDL comment lists `'unknown'` among the `reason_code` values, so an unknown row is expected to exist.
3. The performance paragraph says the full `(upstream_spdx, downstream_spdx)` set is 28×28 = 784 rows,
   loaded into an LRU cache at startup — which includes the unknown combinations.

`compatible BOOLEAN NOT NULL` contradicts all three: no unknown row can be written at all. The
implementation never hit this because **nothing reads or writes the table**: the single
implementation is the pure function `app/services/license_compat.py::check()`, which already returns
`compatible=None` for an unknown verdict, and the only external surface that exposes a verdict —
`POST /api/v1/compose/precheck` — returns the `verdict` **string**, not the boolean.

## 2. What changed

**§16.3's DDL** — one line:

```sql
-    compatible      BOOLEAN NOT NULL,
+    compatible      BOOLEAN,
```

**§16.3's DDL comment** — the `reason_code` value list gains `'same'`, which step 2
(`upstream = downstream`) produces and which the implementation returns
(`license_compat.py` builds `CompatResult("compatible", "same", True, …)`). The comment
previously listed five values and omitted it.

**§16.3 gains one dated note** recording why the column is nullable and that `'same'` was missing.

**`OpenGameBase技术规格书_v6.33_公开版.md`.** Gains a dated historical-version note. The body is
**not rewritten**.

## 3. What this erratum does not do

- It makes **no migration** and adds no table, column, enum type, enum value, error code, MCP tool,
  permission or RV. Table count stays **41**; `tools/check_alignment.py --strict` compares table and
  column **names**, so it is unaffected.
- It changes **no code**. The migration that drops the `NOT NULL`, the ORM change to
  `Mapped[bool | None]` and the column-gate verification are a **separate batch**.
- It does not move the version pointers. `tools/verify_spec.py`, `tools/check_alignment.py`,
  `scripts/check_enums.py`, `scripts/check_error_codes.py`, `scripts/check_docs_i18n.py`,
  `scripts/check_brand_guard.py`, `scripts/check_legal_guard.py`, `scripts/render_spec_html.py`,
  `AGENTS.md`, `CONTRIBUTING.md`, `GOVERNANCE.md`, both READMEs, `docs/SPECIFICATION-en.md`,
  `llms.txt` and the contract layer still read v6.33; moving them is the next batch.
- It does not touch `machine/public-manifest.json` (Tier A) or `machine/registered-gaps.json`
  (Tier A).
- It does not populate `license_compatibility`, and it does not implement §16.4's
  `GET /api/v1/licenses/check-compatibility` or `POST /api/v1/items/compatibility`, which have no
  route in `apps/api/app/api`.

## 4. 中文摘要

v6.34 是 **G-57 的规格侧**：§16.3 的 `license_compatibility.compatible` 去掉 `NOT NULL`，并在 DDL
注释里补上此前遗漏的 `reason_code` 取值 `'same'`。**为什么必须可空**：§16.3 的三条陈述只有在可空
时才同时成立——第 8 条要求未知组合以 `compat=null` 落库；`reason_code` 的取值含 `'unknown'`，即
unknown 行应当存在；性能段写明全组合为 28×28=784 行并启动时全量载入，其中包含 unknown 组合。
`NOT NULL` 会让任何 unknown 行无法写入。实现侧从未撞上这一点，因为**该表无任何读写方**：单一实现
是纯函数 `app/services/license_compat.py::check()`，对未知早已返回 `compatible=None`；唯一暴露判定
的对外面 `POST /api/v1/compose/precheck` 返回的是 `verdict` **字符串**，不是布尔。**本勘误不做迁移、
不改任何代码**：去掉 `NOT NULL` 的迁移、ORM 改 `Mapped[bool | None]` 与列级门禁复核属**独立批次**。
**契约计数不变**：41 表 / 67 端点 / 78 错误码 / 26 枚举类型 / 7 MCP 工具 / 166 RV。v6.33 文件顶部加
历史版本注记，**正文未改写**。**本勘误不移动版本指针**，指针批为下一批。
