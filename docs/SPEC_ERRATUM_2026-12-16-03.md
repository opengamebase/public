# Specification Erratum — v6.31 (2026-12-16)

| Field | Value |
|---|---|
| Erratum ID | `OGB-SPEC-ERRATUM_2026-12-16-03` |
| Date | 2026-12-16 (Asia/Shanghai) |
| From | `OpenGameBase技术规格书_v6.30_公开版.md` (adopted 2026-12-16) |
| To | `OpenGameBase技术规格书_v6.31_公开版.md` |
| Gap | G-69 — §28.1's 「默认状态」 column names three values that are not in the `claim_state` enum |
| Status | **ADOPTED — column rewritten to the real enum values; no contract change** |
| Contract counts | 41 PG tables, 67 endpoints, 78 error codes, 26 enum types, 7 MCP tools, 166 RV — **all unchanged** |

> This is a **dated, versioned specification erratum**, not a silent edit. It is not legal advice.

## 1. What changed

**§28.1's fourth column.** The header moves from 「默认状态」 to 「默认 `origin` / `state`」 and the
three cells are rewritten to the values that actually exist:

| Path | Before | After |
|---|---|---|
| P1 | `claimed`，待作者确认 | `origin='self_declared'`、`state='pending_author'` |
| P2 | `detected`，待作者确认 | `origin='manifest'`、`state='pending_author'` |
| P3 | `hint`，**仅内部**，不进任何对外面 | `origin='fingerprint'`；**不建对外可见状态**（仅入内部复核队列，见 §28.3）；**仅内部**，不进任何对外面 |

**§28.1 gains one MUST.** The `origin` values in this table must come from §28.2.1's `claim_origin` enum
and the `state` values from its `claim_state` enum; no word outside those two enums may be used as a
state value. P1 and P2 default to `pending_author`; P3 enters only the internal review queue and creates
no externally visible state.

**§28.1 gains a dated note** recording what the column used to say and why it changed.

**`OpenGameBase技术规格书_v6.30_公开版.md`.** Gains a dated historical-version note at the top. The body
is **not rewritten**.

## 2. Evidence read on 2026-12-16

| Source | What it says |
|---|---|
| §28.2.1 DDL | `CREATE TYPE claim_origin AS ENUM ('self_declared','manifest','fingerprint')`; `CREATE TYPE claim_state AS ENUM ('pending_author','confirmed','rejected','withdrawn','disputed')` — none of `claimed` / `detected` / `hint` appears in either |
| §28.3 state machine | `self_declared` and `manifest` both enter `pending_author`; `fingerprint` is annotated 「仅入内部复核队列，不建对外可见状态；经人工核验后可转为 manifest/self 路径」. The transition table's `— → pending_author` row is scoped to 「系统（P1/P2 入口）」 |
| §28.5 | A P2 claim is created with `origin='manifest'` and `state='pending_author'` |
| `apps/api/app/db/enums.py` | `ClaimOrigin` = `self_declared` / `manifest` / `fingerprint`; `ClaimState` = `pending_author` / `confirmed` / `rejected` / `withdrawn` / `disputed` — identical to the DDL |
| Full-text scan of the v6.30 body | `claimed` / `detected` / `hint` are used as claim state values **only** in this one column. Other hits are unrelated: the `review_claimed_by` / `review_claimed_at` columns, the authorised-intake invitation table's own `state IN ('new','invited','claimed',…)` CHECK, and §26's lifecycle stage list |
| `apps/` | No code uses `claimed` / `detected` / `hint` as a `usage_claims` state |

## 3. Decisions recorded on 2026-12-16

| Question | Decision |
|---|---|
| Are the three labels wrong, or conceptual? | **Conceptual descriptions, not state values.** The column is rewritten to the real enum values; the three words are removed as state values and recorded in a dated note |
| Fix the wording or the enum? | **The wording.** Adding enum values would be a contract change (26 enum types, plus a migration); the DDL and the implementation already agree with each other |
| What is P3's default state? | **None that is externally visible.** §28.3 says fingerprint only enters the internal review queue, and the `— → pending_author` row is scoped to P1/P2. The cell therefore states `origin='fingerprint'` and 「不建对外可见状态」 rather than inventing a `pending_author` row for P3 |
| New MUST? | **Yes, one** — the enum-consistency invariant, so the same drift cannot recur silently |
| New RV? | **No** — RV stays 166 |

## 4. What this erratum does not do

- It adds **no endpoint**: `spec_endpoints()` reads only §3.2, which this erratum does not touch, so the
  count stays 67 and `tools/check_alignment.py --strict` stays `ALL ALIGNED`.
- It changes **no code**. `apps/api/app/db/enums.py` already matches the DDL, and nothing in `apps/`
  used the three words as a claim state.
- It adds no table, column, enum type, enum value, error code, MCP tool, permission or RV.
- It does not touch `claim_state` or `claim_origin`: **no enum value is added, removed or renamed**.
- It does not move the version pointers. `tools/verify_spec.py`, `tools/check_alignment.py`,
  `scripts/check_enums.py`, `scripts/check_error_codes.py`, `scripts/check_docs_i18n.py`,
  `scripts/check_brand_guard.py`, `scripts/check_legal_guard.py`,
  `scripts/render_spec_html.py`, `AGENTS.md`, `CONTRIBUTING.md`, `GOVERNANCE.md`, both READMEs,
  `docs/SPECIFICATION-en.md`, `llms.txt` and the contract layer still read v6.30; moving them is the
  next batch.
- It does not touch `machine/public-manifest.json` (Tier A) or `machine/registered-gaps.json` (Tier A).
  The owner has reserved the `registered-gaps.json` synchronisation.

## 5. 中文摘要

v6.31 更正 §28.1 的「默认状态」列，**不新增端点、不新增 RV、不动任何枚举**。**问题**（登记册 G-69）：该列写
`claimed` / `detected` / `hint`，三个值在 §28.2.1 的 `claim_origin` 与 `claim_state` 两个枚举里**都不存在**。
**改动**：表头改为「默认 `origin` / `state`」，三行按 §28.2.1 的 DDL 与 §28.3 的状态机改写——P1 为
`origin='self_declared'`、`state='pending_author'`；P2 为 `origin='manifest'`、`state='pending_author'`；
P3 为 `origin='fingerprint'` 且**不建对外可见状态**（§28.3 写明 fingerprint 只入内部复核队列，迁移表的
`— → pending_author` 只适用 P1/P2）。§28.1 新增一条 MUST：取值必须来自两个枚举，**不得**把枚举之外的词当作
状态值；并加带日期注记记录原措辞与更正理由。v6.30 文件顶部加历史版本注记，**正文未改写**。
**契约计数不变**：41 表 / 67 端点 / 78 错误码 / 26 枚举类型 / 7 MCP 工具 / 166 RV。
**本勘误不改代码、不移动指针、不动 Tier A 的 `machine/public-manifest.json` 与
`machine/registered-gaps.json`**——后者按所有者裁决仍待 owner。
