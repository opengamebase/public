# Specification Erratum — v6.22 (2026-12-15)

| Field | Value |
|---|---|
| Erratum ID | `OGB-SPEC-ERRATUM-2026-12-15-18` |
| Date | 2026-12-15 (Asia/Shanghai) |
| From | `OpenGameBase技术规格书_v6.21_公开版.md` (adopted 2026-12-15) |
| To | `OpenGameBase技术规格书_v6.22_公开版.md` |
| Gap | G-65 (specification side): §12.2 described checks `scripts/check_error_codes.py` does not perform and named a file that does not exist |
| Status | **ADOPTED — §12.2 rewritten to the script's actual behaviour; log-chain MUST added; no contract count change** |
| Contract counts | unchanged: 41 PG tables, 60 endpoints, 78 error codes, 26 enum types, 7 MCP tools, 166 RV |

> This is a **dated, versioned specification erratum**, not a silent edit. It is not legal advice.

## 1. What changed

§12.2 said `scripts/check_error_codes.py` performs three checks. Two of them it does not perform, and
the file it named does not exist:

- it claimed the frontend `apps/web/src/lib/api-error.ts` has a `switch` covering every symbol below
  5000 — **that file does not exist**; the generated frontend artifact is `apps/web/lib/errors.ts`;
- it claimed a chapter-12-table-versus-`REGISTRY` comparison — **the script does not parse chapter 12**.

v6.22 rewrites §12.2 to the script's actual three checks: (1) §6.2 itself has one code per symbol and
one symbol per code; (2) the three **generated artifacts** — `apps/api/app/core/errors.py`,
`apps/mcp/app_api_errors.py`, `apps/web/lib/errors.ts` — match the specification's `code` / `symbol` /
`http` / `message` item by item, with the frontend artifact's `retryable` additionally checked against
HTTP ∈ {500, 502, 503, 504}; (3) every `AppException("X")` / `ForbiddenError("X")` /
`NotFoundError("X")` reference in the code resolves to a symbol in the authoritative table.

§12.2 also gains the **log-chain MUST** that RV-6.3 and RV-6.5 need: every error response must write
an error log line before returning, and that line must bind `trace_id` (the request id) together with
`error_symbol` and `error_code`, so an operator can take any 5xx sample's `error_symbol` and trace it
through the log back to the corresponding §6.2 row.

## 2. Decisions recorded on 2026-12-15

| Question | Decision |
|---|---|---|
| Fix the implementation or narrow the RV wording | fix the implementation; the RV texts are unchanged |
| §12.2 direction | describe what the script actually does; stop naming a non-existent file |
| Log chain | a MUST in §12.2, carried by RV-6.3 / RV-6.5 |
| `structlog` | **not** adopted in this batch; see the residual below |
| Contract counts | unchanged |

## 3. What this erratum does not do

- It adds no table, column, enum type, endpoint, error code, MCP tool or RV.
- It does not change the five RV texts.
- It does not change `machine/registered-gaps.json`.

## 4. Residual, stated honestly

RV-6.3 says 「结构化应用日志（structlog 或其继任者）」. The implementation writes standard-library
`logging` records carrying the required fields through `extra=`, **not** structlog. The binding
requirement — request id plus error-code symbol on every support-facing error line — is met; the
library named in the RV is not. Adopting structlog would change `apps/api/pyproject.toml` and
`apps/api/uv.lock` and is not part of this batch.

## 5. 中文摘要

§12.2 原称 `scripts/check_error_codes.py` 执行三项校验，其中两项它**并不做**，且点名的文件**不存在**：它写「前端 `apps/web/src/lib/api-error.ts` 的 `switch` 覆盖全部 `< 5000` 的符号」——该文件不存在，实际生成产物是 `apps/web/lib/errors.ts`；它写「文档本章表格与 `REGISTRY` 一致」——脚本根本不解析第十二章。v6.22 按脚本**实际行为**重写三项：① §6.2 表本身「一码一符号 / 一符号一码」；② 三处生成产物（`errors.py` / `app_api_errors.py` / `errors.ts`）与规格书的 `code` / `symbol` / `http` / `message` 逐项一致，前端产物的 `retryable` 另按 HTTP ∈ {500,502,503,504} 校验；③ 代码中所有 `AppException("X")` / `ForbiddenError("X")` / `NotFoundError("X")` 引用的符号都在权威表内。同时补上 RV-6.3 / RV-6.5 所需的**日志链 MUST**：每个错误响应返回前必须写一条错误日志行，绑定 `trace_id`（request id）与 `error_symbol` / `error_code`，使运维能从任一 5xx 样本的 `error_symbol` 经日志回溯到 §6.2 对应行。**五条 RV 文本一律未改**。**残留**：RV-6.3 写「结构化应用日志（structlog 或其继任者）」，实现用标准库 `logging` 通过 `extra=` 携带所需字段，**不是 structlog**——绑定要求已满足，RV 点名的库未采用；引入 structlog 会改 `pyproject.toml` 与 `uv.lock`，不在本批。**不新增表、列、枚举类型、错误码、端点、MCP 工具或 RV**，契约计数不变（41 / 60 / 78 / 26 / 7 / 166）；`machine/registered-gaps.json` 未同步。
