# Specification Erratum — v6.35 (2026-12-16)

| Field | Value |
|---|---|
| Erratum ID | `OGB-SPEC-ERRATUM_2026-12-16-07` |
| Date | 2026-12-16 (Asia/Shanghai) |
| From | `OpenGameBase技术规格书_v6.34_公开版.md` (adopted 2026-12-16) |
| To | `OpenGameBase技术规格书_v6.35_公开版.md` |
| Gap | G-53 — §16.2 declares `is_fsf_free BOOLEAN NOT NULL DEFAULT FALSE`, so 「no positive source」 and 「the source says non-free」 are the same stored value |
| Status | **ADOPTED — specification text only; no migration in this batch** |
| Contract counts | 41 PG tables, 67 endpoints, 78 error codes, 26 enum types, 7 MCP tools, 166 RV — **all unchanged** |

> This is a **dated, versioned specification erratum**, not a silent edit. It is not legal advice.

## 1. Why the column must be nullable

The column's name asserts a fact about the FSF's position, but its `NOT NULL DEFAULT FALSE` made
two different situations indistinguishable:

- the source was read and says the licence is **not** free, and
- **no** positive source was found at all.

The seed already recorded the second case honestly — 「未取得正面来源，按 DDL 默认记 FALSE，不作猜测」 —
but a stored `FALSE` under a column named `is_fsf_free` reads as the first case. For
`LGPL-2.0-only` / `LGPL-2.0-or-later`, which the FSF itself publishes, that reading is very
likely wrong.

## 2. The bounded source check that preceded this erratum

Read on 2026-12-16, read-only:

| Row | SPDX `isFsfLibre` | FSF Various Licenses List | FSF Free Software Directory |
|---|---|---|---|
| `CC-BY-3.0` | absent | no entry (the list's `#ccby` covers CC BY **4.0** only) | page **does not exist** (`wgArticleId: 0`); not in `Category:Free license` |
| `CC-BY-SA-3.0` | absent | no entry (`#ccbysa` covers CC BY-SA **4.0** only) | not in `Category:Free license` |
| `LGPL-2.0-only` | absent | no entry (the list has `LGPLv2.1` and `LGPLv3`, not 2.0) | `wgCategories: ["License", "Free license"]` |
| `LGPL-2.0-or-later` | absent | no entry | categories include `Free license` |

`Category:Free license` was read in full (HTTP 200, 38,989 characters), which is what makes the two
negative rows conclusive rather than merely unverified.

## 3. What changed

**§16.2's DDL** — one line:

```sql
-    is_fsf_free          BOOLEAN NOT NULL DEFAULT FALSE,
+    is_fsf_free          BOOLEAN,   -- TRUE=来源判定为自由；FALSE=来源判定为非自由；NULL=未取得正面 FSF 来源
```

**§16.2 gains one dated note** recording the three-state meaning and why the old encoding was
ambiguous.

**`OpenGameBase技术规格书_v6.34_公开版.md`.** Gains a dated historical-version note. The body is
**not rewritten**.

## 4. What this erratum does not do

- It makes **no migration** and adds no table, column, enum type, enum value, error code, MCP tool,
  permission or RV. Table count stays **41**.
- It changes **no code** and **no seed value**. The migration that drops the `NOT NULL`, the ORM
  change to `Mapped[bool | None]`, and the seed's new values — `TRUE` for the two LGPL-2.0 rows on
  the Directory's evidence, `NULL` for the two CC 3.0 rows — are a **separate batch**.
- It does not move the version pointers; every validator and document still reads v6.34.
- It does not touch `machine/public-manifest.json` or `machine/registered-gaps.json` (both Tier A).
- It does not reclassify any licence. `OGA-BY-3.0` / `OGA-BY-4.0` are **not** in the four rows this
  erratum covers; they remain `FALSE` under the same 「no positive source」 condition, which is an
  inconsistency the implementation batch must surface rather than silently resolve.

## 5. 中文摘要

v6.35 是 **G-53 的规格侧**：§16.2 的 `licenses.is_fsf_free` 由 `BOOLEAN NOT NULL DEFAULT FALSE` 改为
`BOOLEAN`，三态语义为 **TRUE** = 已取得正面来源且该来源判定为自由软件；**FALSE** = 已取得来源且该
来源判定为非自由；**NULL** = 未取得正面来源。此前该列用 `FALSE` 同时承担「来源判定为非自由」与
「没有来源」两种含义。**前置有界查证（2026-12-16，只读）**：FSF Free Software Directory 的
`Free license` 分类含 `LGPL-2.0-only` 与 `LGPL-2.0-or-later`（页面 `wgCategories` 明确列出）；
`CC-BY-3.0` 的 Directory 页面**不存在**（`wgArticleId: 0`），`CC-BY-3.0` 与 `CC-BY-SA-3.0` 均不在
完整读取的 `Category:Free license` 列表中；FSF 许可清单页对四个标识符都没有条目（其 `#ccby` /
`#ccbysa` 只覆盖 4.0，`LGPL` 只覆盖 2.1 与 3）。**本勘误不做迁移、不改代码、不改种子值**：去掉
`NOT NULL` 的迁移、ORM 改 `Mapped[bool | None]`、以及种子取值（两个 LGPL-2.0 行按 Directory 证据记
TRUE，两个 CC 3.0 行记 NULL）属**独立批次**。**契约计数不变**：41 表 / 67 端点 / 78 错误码 /
26 枚举类型 / 7 MCP 工具 / 166 RV。v6.34 文件顶部加历史版本注记，**正文未改写**。
**本勘误不移动版本指针**，指针批为下一批。
