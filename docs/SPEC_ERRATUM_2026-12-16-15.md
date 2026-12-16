# Specification Erratum — v6.43 (2026-12-16)

| Field | Value |
|---|---|
| Erratum ID | `OGB-SPEC-ERRATUM_2026-12-16-15` |
| Date | 2026-12-16 (Asia/Shanghai) |
| From | `OpenGameBase技术规格书_v6.42_公开版.md` (adopted 2026-12-16) |
| To | `OpenGameBase技术规格书_v6.43_公开版.md` |
| Subject | §1.2's frontend-framework row states a version line the lockfile never resolved, and the table's pins are not normatively bound to their authoritative sources |
| Status | **ADOPTED — one MUST is added; no MUST is narrowed, relaxed or removed** |
| Contract counts | 41 PG tables, 67 endpoints, 78 error codes, 26 enum types, 7 MCP tools, 166 RV — **all unchanged** |

> This is a **dated, versioned specification erratum**, not a silent edit. It is not legal advice.

## 1. What the 2026-12-16 read-only measurement found

§1.2 locked the frontend framework at **Next.js 15.1.x**. Measured on 2026-12-16:

- `apps/web/package.json` declares `next ^15.1.0` and `eslint-config-next ^15.1.0`.
- `apps/web/package-lock.json` resolves **15.5.29** for both.
- `git log` shows `package-lock.json` has exactly **one** commit, `0688afb` (2026-11-29), and at
  that revision the resolved version was **already 15.5.29**.

So this is **not** a new drift that appeared after v6.18. The v6.18 erratum
(`docs/SPEC_ERRATUM_2026-12-15-14.md`) states its own source: 「Next.js 14.2.x → **15.1.x**
（`apps/web/package.json` 的 `next ^15.1.0`）」. It read the **manifest range**, not the
**lockfile's resolved value**. The same erratum read the nine Python values from `uv.lock`
(0.165.0 / 2.14.4 / 2.1.9 / 1.20.1 / 0.32.0 / 9.2.0), so the Python rows were measured correctly
and only the frontend row used the wrong file. The value then travelled through v6.19 … v6.42.

Every other §1.2 row was measured and matches: Python `python:3.12-slim` (api and mcp
Dockerfiles), TypeScript 5.9.3 against 「5.5+」, FastAPI 0.165.0, Pydantic 2.14.4, SQLAlchemy 2.1.9,
Alembic 1.20.1, asyncpg 0.32.0, pytest 9.2.0, `postgres:16`, `getmeili/meilisearch:v1.12`,
`redis:7-alpine` with the Python client `redis` 8.2.0, and the MCP SDK declared as
`mcp>=2.0,<3` in `apps/mcp/pyproject.toml` with `SDK_SPEC` matching in `apps/mcp/protocol.py`.

No gate compares §1.2 with anything: `scripts/check_lockfiles.py` verifies manifest ↔ lockfile
parity and the registry host allowlist only, and no test asserts a Next.js version.

## 2. What changed — one row and one MUST

**§1.2's frontend-framework row.** The locked-version cell becomes
`15.x（App Router；package-lock.json 为权威 pin，当前 15.5.29）`.

**§1.2 gains one MUST.** Every row that declares a version must have its authoritative source's
resolved value match the pattern that row declares: backend dependencies from
`apps/api/uv.lock`, frontend dependencies from `apps/web/package-lock.json`, service images from
`deploy/docker-compose.yml`'s `image:`, base images from the corresponding Dockerfile's `FROM`.
The match is by **pattern**, never by exact equality (`15.x` matches `15.5.29`, `0.165.x` matches
`0.165.0`, `5.5+` is a floor). A missing authoritative source or an empty parse **must not pass
silently** — either supply the source or register the row as a gap and list the reason explicitly
in the checker.

## 3. What deliberately did not change

- Historical text that says 「Next 15.1」 — v6.18's erratum, the v6.2 delivery-note table row 6 and
  this register's G-21 row — is **not rewritten**.
- **G-21's status is not changed.** Under the §0 legend `DONE` requires validators and tests, and
  the validator for the new MUST is a separate later batch.
- No code, no migration, no version-pointer move, no new RV.

## 4. Three adjacent observations — registered, not decided here

They were found by the same measurement and are registered as **G-72 / G-73 / G-74** in
`docs/SPEC_GAP_REGISTER.md` §4.14. This erratum does not decide them:

- §1.2 has **no Node row** while `apps/web/Dockerfile` builds on `node:20-alpine` (G-72).
- `deploy/docker-compose.yml` uses the floating tag `minio/minio:latest`, and `nginx:1.27-alpine`
  is not declared in §1.2 at all (G-73).
- `apps/mcp` has `pyproject.toml` but **no `uv.lock`**, so §1.2's 「`uv.lock` 为权威 pin」 does not
  cover the MCP service's SDK, which resolves at build time (G-74).

## 5. What this erratum does not do

- It adds **no table, column, enum type, enum value, error code, endpoint, MCP tool, permission or
  RV**. Counts stay 41 / 67 / 78 / 26 / 7 / 166.
- It changes **no code** and makes no migration.
- It does **not** move the version pointers; every validator and document still reads v6.42.
- It does **not** add the validator for the new MUST; that is the next batch.
- It does not touch `machine/public-manifest.json`; the Tier A include entry for v6.43 and this
  erratum belongs to the pointer batch, which must also add the `docs/README.md` index row.

## 6. 中文摘要

v6.43 更正 §1.2 前端框架行的锁定口径，并在 §1.2 新增一条 MUST。2026-12-16 的只读实测：§1.2 锁 `Next.js 15.1.x`，而
`apps/web/package.json` 声明 `^15.1.0`、`apps/web/package-lock.json` 解析为 **15.5.29**（`eslint-config-next` 同）；
`git log` 显示该 lock 只有一次提交 `0688afb`（2026-11-29），且当时解析值**已是 15.5.29**。因此这不是 v6.18 之后新出现的漂移，
而是 **v6.18 取错了来源**——`docs/SPEC_ERRATUM_2026-12-15-14.md` 自己写明「Next.js 14.2.x → 15.1.x（`apps/web/package.json` 的
`next ^15.1.0`）」，读的是 manifest 区间而非 lock 解析值；同一份勘误的九个 Python 值都读自 `uv.lock`，口径本来是对的，只有前端这一行读错了文件，
并已随 v6.19…v6.42 传了 24 个版本。其余各行实测全部一致（Python `python:3.12-slim`、TypeScript 5.9.3 对「5.5+」、FastAPI 0.165.0、
Pydantic 2.14.4、SQLAlchemy 2.1.9、Alembic 1.20.1、asyncpg 0.32.0、pytest 9.2.0、`postgres:16`、`getmeili/meilisearch:v1.12`、
`redis:7-alpine` 与客户端 `redis` 8.2.0、MCP SDK `mcp>=2.0,<3`）。**改动**：该行锁定版本改为
`15.x（App Router；package-lock.json 为权威 pin，当前 15.5.29）`；新增一条 MUST——表内每个声明版本的行，其权威来源的解析值必须命中该行声明的
**模式**（后端取 `apps/api/uv.lock`、前端取 `apps/web/package-lock.json`、服务镜像取 `deploy/docker-compose.yml` 的 `image:`、
基础镜像取 Dockerfile 的 `FROM`），**不作精确相等比较**，权威来源缺失或解析为空**不得静默通过**。**未改**：写「Next 15.1」的历史文字
（v6.18 勘误、v6.2 交付说明第 6 行、登记册 G-21 行）一律未改写；**G-21 状态不变**（§0 图例的 `DONE` 要求校验器与测试，新 MUST 的校验器属后续批次）；
不改代码、不做迁移、不移动版本指针、不新增 RV。同次实测发现的三处相邻问题**只登记不裁决**，见登记册 §4.14 的 **G-72 / G-73 / G-74**
（§1.2 无 Node 行而 Dockerfile 用 `node:20-alpine`；`minio/minio:latest` 为浮动 tag 且 `nginx:1.27-alpine` 未声明；`apps/mcp` 无 `uv.lock`）。
**未新增任何表、列、枚举类型、错误码、端点、MCP 工具、权限项或 RV**；契约计数 41 表 / 67 端点 / 78 错误码 / 26 枚举类型 / 7 MCP 工具 / 166 RV。
**本勘误不移动版本指针**，指针批为下一批；新 MUST 的校验器与回归测试为再下一批。
