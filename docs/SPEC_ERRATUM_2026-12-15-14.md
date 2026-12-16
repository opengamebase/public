# Specification Erratum — v6.18 (2026-12-15)

| Field | Value |
|---|---|
| Erratum ID | `OGB-SPEC-ERRATUM-2026-12-15-14` |
| Date | 2026-12-15 (Asia/Shanghai) |
| From | `OpenGameBase技术规格书_v6.17_公开版.md` (adopted 2026-12-15) |
| To | `OpenGameBase技术规格书_v6.18_公开版.md` |
| Gap | G-21: §1.2's locked stack disagreed with the private reference implementation |
| Status | **ADOPTED — locked versions updated to the actual stack; no contract count change** |
| Contract counts | unchanged: 41 PG tables, 60 endpoints, 78 error codes, 26 enum types, 7 MCP tools, 161 RV |

> This is a **dated, versioned specification erratum**, not a silent edit. It is not legal advice.

## 1. What changed

§1.2 locked versions that the implementation had already moved past. The owner ruled on 2026-12-15
to update the specification to the **actual** stack and **not** to downgrade the implementation.
Every value below was read from the repository on 2026-12-15, not copied from the G-21 row's
2026-11-30 measurement.

| Layer | Was | Now | Evidence |
|---|---|---|---|
| Frontend framework | Next.js 14.2.x | **15.1.x** | `apps/web/package.json`: `next ^15.1.0` |
| Backend framework | FastAPI 0.115.x | **0.165.x** | `apps/api/uv.lock`: `fastapi 0.165.0` |
| Validation | Pydantic 2.9.x | **2.14.x** | `apps/api/uv.lock`: `pydantic 2.14.4` |
| ORM | SQLAlchemy 2.0.36 | **2.1.x** | `apps/api/uv.lock`: `sqlalchemy 2.1.9` |
| Migrations | Alembic 1.13.x | **1.20.x** | `apps/api/uv.lock`: `alembic 1.20.1` |
| Async driver | asyncpg 0.29.x | **0.32.x** | `apps/api/uv.lock`: `asyncpg 0.32.0` |
| Search | Meilisearch 1.10 | **1.12** | `deploy/docker-compose.yml`: `getmeili/meilisearch:v1.12` |
| Tests | pytest 8.3 | **9.2** | `apps/api/uv.lock`: `pytest 9.2.0` |
| Database | PostgreSQL 16-alpine | **16 (`postgres:16`)** | `deploy/docker-compose.yml` |

The FastAPI row's note "lock the minor version, do not cross minors" was **not** true of the
implementation — `pyproject.toml` declares `>=` floors and `uv.lock` is the authoritative pin — so
the note now says that.

Chapter 9's title said "Next.js 14 App Router" and now says 15.

## 2. What this erratum deliberately does not do

§1.2 declares components the implementation **does not have**. That is a different problem from
version drift, and it is not resolved here:

- `Tailwind CSS 3.4.x` is in neither `dependencies` nor `devDependencies` of `apps/web/package.json`;
- `Jest 29 / Playwright 1.48` are likewise absent from `apps/web/package.json`;
- `rq 1.16` is in neither `apps/api/pyproject.toml` nor `apps/api/uv.lock`.

Either the implementation gains them or §1.2 loses the rows; that is a decision, not a correction,
and it is registered as **G-63**.

§1.2's MUST also requires committing `requirements.txt` and installing with
`pip install --require-hashes`. The implementation uses `apps/api/pyproject.toml` +
`apps/api/uv.lock` instead (`apps/web/package-lock.json` does exist). That MUST is **not** changed
here and is registered under G-63 as well.

## 3. Decisions recorded on 2026-12-15

| Question | Decision |
|---|---|
| Update the specification or downgrade the implementation | update the specification; do not downgrade |
| Source of the new values | read from the repository on 2026-12-15, not from the 2026-11-30 measurement |
| Missing components (Tailwind / Jest / Playwright / rq) | not decided here; registered as G-63 |
| The `requirements.txt` MUST | not changed here; registered under G-63 |
| Contract counts | unchanged |

## 4. What this erratum does not do

- It adds no table, column, enum type, endpoint, error code, MCP tool or RV.
- It does not change the implementation.
- It does not change `machine/registered-gaps.json`.

## 5. 中文摘要

§1.2 锁定的版本已被实现超越。所有者 2026-12-15 裁决：**把规格更新到实际栈，不降级实现**。下列每个值都是 2026-12-15 从仓库实读的，不是照抄 G-21 行 2026-11-30 的测量：前端框架 Next.js 14.2.x → **15.1.x**（`apps/web/package.json` 的 `next ^15.1.0`）；后端框架 FastAPI 0.115.x → **0.165.x**（`uv.lock` 0.165.0）；校验 Pydantic 2.9.x → **2.14.x**（2.14.4）；ORM SQLAlchemy 2.0.36 → **2.1.x**（2.1.9）；迁移 Alembic 1.13.x → **1.20.x**（1.20.1）；异步驱动 asyncpg 0.29.x → **0.32.x**（0.32.0）；搜索 Meilisearch 1.10 → **1.12**（`getmeili/meilisearch:v1.12`）；测试 pytest 8.3 → **9.2**（9.2.0）；数据库 PostgreSQL 16-alpine → **16（镜像 `postgres:16`）**。FastAPI 行原注「锁定次版本，不跨 minor 升级」与实现不符（`pyproject` 声明 `>=` 下限、`uv.lock` 才是权威 pin），已改为如实表述。第九章标题由「Next.js 14 App Router」改为 15。**本勘误不解决另一类问题**：§1.2 声明了实现中不存在的组件——`Tailwind CSS 3.4.x` 与 `Jest 29 / Playwright 1.48` 不在 `apps/web/package.json`，`rq 1.16` 不在 `pyproject.toml` 与 `uv.lock`；补实现还是从 §1.2 移除是一次裁决，登记为 **G-63**。§1.2 的 MUST 要求提交 `requirements.txt` 并用 `pip install --require-hashes`，而实现用 `pyproject.toml` + `uv.lock`（`apps/web/package-lock.json` 存在），该 MUST 本批不改，一并登记在 G-63。**不新增表、列、枚举类型、错误码、端点、MCP 工具或 RV**，契约计数不变（41 / 60 / 78 / 26 / 7 / 161）；不改实现；`machine/registered-gaps.json` 未同步。
