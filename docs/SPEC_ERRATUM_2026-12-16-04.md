# Specification Erratum — v6.32 (2026-12-16)

| Field | Value |
|---|---|
| Erratum ID | `OGB-SPEC-ERRATUM_2026-12-16-04` |
| Date | 2026-12-16 (Asia/Shanghai) |
| From | `OpenGameBase技术规格书_v6.31_公开版.md` (adopted 2026-12-16) |
| To | `OpenGameBase技术规格书_v6.32_公开版.md` |
| Gap | §28.1.1's dated note said the derivation's implementation 「实现属后续批次」; that batch has landed |
| Status | **ADOPTED — implementation note appended; no contract change** |
| Contract counts | 41 PG tables, 67 endpoints, 78 error codes, 26 enum types, 7 MCP tools, 166 RV — **all unchanged** |

> This is a **dated, versioned specification erratum**, not a silent edit. It is not legal advice.

## 1. What changed

**§28.1.1 gains one dated note, appended after the v6.30 note.** The v6.30 note's clause 「实现属后续
批次」 is now out of date; the original sentence is **not rewritten**. The new note records what landed
and what did not:

- the derivation is implemented in `app/services/ogb_raw_url.py` — `derive_raw_url(project_url,
  project_ref, file_name)`, a pure function whose host table registers **only** the row in this
  subsection's table;
- `resolve_raw_url` stays a **caller-injected** parameter, and `project_ref` is bound by the caller
  with a closure — the signature was deliberately not changed, because §28.1.1's own dated note states
  it;
- §28.1.2's evaluation is implemented in `app/services/ogb_robots.py` and wired into
  `app/services/manifest_fetch.py` as a gate, so the order is fixed **by construction**: derive
  **all** agreed file names → evaluate the other party's `robots.txt` per authority → only then send
  manifest requests;
- the entry point §28.5 is still 【预留】 and the fetch layer still has **no caller**, so nothing
  creates an `origin='manifest'` claim.

**`OpenGameBase技术规格书_v6.31_公开版.md`.** Gains a dated historical-version note at the top. The
body is **not rewritten**.

## 2. Why a version bump rather than an inline edit

The stale clause sits inside a **dated note** (v6.30, 2026-12-16). The project's rule is that dated
notes are appended to, never rewritten, so the correction had to be a **new dated note** — and a new
dated note in the body is a specification change, which is a versioned erratum.

## 3. What this erratum does not do

- It adds **no endpoint**: `spec_endpoints()` reads only §3.2, which this erratum does not touch, so
  the count stays 67 and `tools/check_alignment.py --strict` stays `ALL ALIGNED`.
- It changes **no code**. The implementation landed in an earlier batch; this erratum only records it.
- It adds no table, column, enum type, enum value, error code, MCP tool, permission or RV.
- It does not move the version pointers. `tools/verify_spec.py`, `tools/check_alignment.py`,
  `scripts/check_enums.py`, `scripts/check_error_codes.py`, `scripts/check_docs_i18n.py`,
  `scripts/check_brand_guard.py`, `scripts/check_legal_guard.py`,
  `scripts/render_spec_html.py`, `AGENTS.md`, `CONTRIBUTING.md`, `GOVERNANCE.md`, both READMEs,
  `docs/SPECIFICATION-en.md`, `llms.txt` and the contract layer still read v6.31; moving them is the
  next batch.
- It does not touch `machine/public-manifest.json` (Tier A) or `machine/registered-gaps.json`
  (Tier A).

## 4. 中文摘要

v6.32 只在 §28.1.1 追加一条带日期注记，**不新增端点、不新增 RV、不改任何代码**。**问题**：v6.30 的
带日期注记写着推导规则「实现属后续批次」，而该批次已落地。**改动**：在该注记**之后追加** v6.32 注记
（原句未改写），记录：推导实现在 `app/services/ogb_raw_url.py`（纯函数，主机表只登记本节表中的那一
行）；`resolve_raw_url` 仍是必须由调用方注入的参数、`project_ref` 由调用方用闭包绑定（签名刻意未改，
因为 §28.1.1 自己的带日期注记写的就是这个签名）；§28.1.2 的判定实现在 `app/services/ogb_robots.py`，
并已作为闸门接进 `app/services/manifest_fetch.py`，顺序由构造保证；**入口端点 §28.5 仍是【预留】，抓取
层仍无调用方，不会创建任何 `origin='manifest'` 的声明**。v6.31 文件顶部加历史版本注记，**正文未改写**。
**契约计数不变**：41 表 / 67 端点 / 78 错误码 / 26 枚举类型 / 7 MCP 工具 / 166 RV。
**本勘误不改代码、不移动指针、不动 Tier A 的 `machine/public-manifest.json` 与
`machine/registered-gaps.json`**。
