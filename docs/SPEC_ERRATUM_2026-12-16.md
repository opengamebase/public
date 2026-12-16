# Specification Erratum — v6.29 (2026-12-16)

| Field | Value |
|---|---|
| Erratum ID | `OGB-SPEC-ERRATUM_2026-12-16-01` |
| Date | 2026-12-16 (Asia/Shanghai) |
| From | `OpenGameBase技术规格书_v6.28_公开版.md` (adopted 2026-12-15) |
| To | `OpenGameBase技术规格书_v6.29_公开版.md` |
| Gap | G-68 — §28.1 and §28.3 fix P2's parsing rules and its `pending_author` side effect, but §3.2 and §28.5 list no P2 entry point at all, so nothing can ever create an `origin='manifest'` claim |
| Status | **ADOPTED — P2 entry shape fixed as 【预留】; no contract change** |
| Contract counts | 41 PG tables, 67 endpoints, 78 error codes, 26 enum types, 7 MCP tools, 166 RV — **all unchanged** |

> This is a **dated, versioned specification erratum**, not a silent edit. It is not legal advice.

## 1. What changed

**§28.5.** One new row fixes the P2 entry point as **【预留】**: `POST /api/v1/admin/usage-scan`, admin
(`showcase:curate`), body `{projectUrl}`. The row writes the shape down in full — `projectUrl` must pass
`validate_repo` first (https + host allowlist + mirror-blocklist); the server sends **only** `GET` and reads
**only** the agreed file names (`ogb-manifest.json` / `THIRD_PARTY.md`); parsed entries become claims with
`origin='manifest'` and `state='pending_author'`; 429 / timeout / `5030` abandons that repository with **no
retry**; one request handles one repository, with no batching and no site-wide scanning. The row states
plainly that it is not implemented.

**§28.5 MUSTs.** Two are added: 【预留】期间**不得**对外宣称存在 P2 反查端点 (the same wording the
anonymous-registration row already carries, i.e. §17.6 / V3-21 made concrete here, not a new obligation), and
the fetch boundary itself — GET only, agreed file names only, no retry on 429 / timeout / `5030`, one
repository per request, no batching, no site-wide scan, and **no display switch may be opened as a side
effect**.

**§28.1.** A dated note points at the §28.5 row and states that 【预留】 is not a promise: the endpoint does
not exist and is not live, and although the parsing rules have a pure-parser implementation
(`app/services/ogb_manifest.py`), **no path creates an `origin='manifest'` claim**.

**RV-28.10.** Marked 【预留】: it needs the fetch layer, which does not exist.

**RV-28.11.** Gains a dated note: the parsing half is implemented and regression-covered
(`tests/unit/test_ogb_manifest_parser.py`, 23 assertions); 「不建 claim」 holds by construction because the
parser never returns a partial result, but no claim is created while the entry is 【预留】.

## 2. Decisions recorded on 2026-12-16

| Question | Decision |
|---|---|
| Entry shape | `POST /api/v1/admin/usage-scan`, admin `showcase:curate`, body `{projectUrl}` |
| Real endpoint or 【预留】 | **【预留】** — the endpoint count stays 67, so this is not a contract change |
| Trigger model | On demand, one repository per request — not a background job (unlike P3, which §28.1 marks 后台) |
| Fetch boundary | GET only; agreed file names only; `validate_repo` first; no retry on 429 / timeout / `5030`; no batching; no site-wide scan |
| Claim shape | `origin='manifest'`, `state='pending_author'`, and no display switch opened as a side effect |

## 3. What this erratum does not do

- It adds **no endpoint**: `spec_endpoints()` reads only §3.2, which this erratum does not touch, so the
  count stays 67 and `tools/check_alignment.py --strict` stays `ALL ALIGNED`.
- It changes **no code**. The parser landed in the previous batch; the fetch layer, the entry point and
  their regressions do not exist.
- It adds no table, column, enum type, enum value, error code, MCP tool, permission or RV, and changes no
  RV count.
- It does not prove anything at runtime: no request was issued against any third-party repository, and no
  claim was created.
- It does not move the version pointers. `tools/verify_spec.py`, `tools/check_alignment.py`,
  `scripts/check_enums.py`, `scripts/check_error_codes.py`, `scripts/check_docs_i18n.py` and
  `scripts/check_brand_guard.py` still read v6.28; moving them is the next batch.

## 4. 中文摘要

v6.29 把 P2 的**入口形态**定死，但**不新增端点**。**问题**（登记册 G-68）：§28.1 与 §28.3 写清了 P2 的解析规则与
`pending_author` 副作用，§3.2 与 §28.5 却没有任何 P2 入口端点，因此永远不会有 `origin='manifest'` 的声明被创建。
**改动**：§28.5 新增一条【预留】行——`POST /api/v1/admin/usage-scan`、admin（`showcase:curate`）、body `{projectUrl}`；
`projectUrl` 必须先过 `validate_repo`（https + 主机白名单 + mirror-blocklist）；服务端**只**发 `GET`、**只**读约定文件名
`ogb-manifest.json` / `THIRD_PARTY.md`；解析后按 `origin='manifest'`、`state='pending_author'` 建声明；429 / 超时 / `5030`
即放弃该仓库、**不重试**；一次请求一个仓库，不做批量、不做全网扫描。§28.5 新增两条 MUST（【预留】期间不得对外宣称该端点存在；
以及上述抓取边界，且建声明时**不得**顺带打开任一展示开关）。§28.1 加带日期指向注记并写明【预留】不是承诺。RV-28.10 标【预留】；
RV-28.11 加带日期注记（解析半边已实现并有 23 条回归，「不建 claim」由「解析失败不返回部分结果」构造保证）。
**契约计数不变**：41 表 / 67 端点 / 78 错误码 / 26 枚举类型 / 7 MCP 工具 / 166 RV——`spec_endpoints()` 只读 §3.2，本勘误未动 §3.2。
**本勘误不改任何代码、不移动版本指针**：指针仍在 v6.28，切换属下一批；`machine/registered-gaps.json` 未同步。
