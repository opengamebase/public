# Specification Erratum — v6.19 (2026-12-15)

| Field | Value |
|---|---|
| Erratum ID | `OGB-SPEC-ERRATUM-2026-12-15-15` |
| Date | 2026-12-15 (Asia/Shanghai) |
| From | `OpenGameBase技术规格书_v6.18_公开版.md` (adopted 2026-12-15) |
| To | `OpenGameBase技术规格书_v6.19_公开版.md` |
| Gap | G-63: §1.2 declared stack components the implementation does not have, and its pinning MUST did not match the build |
| Status | **ADOPTED — §1.2 narrowed to the implementation; no contract count change** |
| Contract counts | unchanged: 41 PG tables, 60 endpoints, 78 error codes, 26 enum types, 7 MCP tools, 161 RV |

> This is a **dated, versioned specification erratum**, not a silent edit. It is not legal advice.

## 1. What changed

The owner ruled on 2026-12-15 to **narrow the specification to the implementation and not to add the
missing components**.

- The `样式 / Tailwind CSS / 3.4.x` row is **deleted** — Tailwind is in neither `dependencies` nor
  `devDependencies` of `apps/web/package.json`.
- The `前端测试 / Jest + Playwright / Jest 29 / Playwright 1.48` row is **deleted** — neither is in
  `apps/web/package.json`.
- The queue row loses `RQ`: it becomes `Redis 7` / image `redis:7-alpine` / Python client `redis`
  8.2.x, with an explicit "无 RQ" note. `rq` is in neither `apps/api/pyproject.toml` nor
  `apps/api/uv.lock`.
- The dependency-pinning MUST is rewritten to the actual stack: `apps/api/pyproject.toml` **and**
  `apps/api/uv.lock` must be committed, **`uv.lock` is the authoritative pin** (`pyproject.toml`
  declares only `>=` floors), `apps/web/package-lock.json` must be committed, and CI **must install
  from the lockfile** rather than re-resolving the `>=` floors. The frontend still uses `npm ci`,
  never `npm install`.
- The v6.18 disclosure note is replaced by a ruling note.

## 2. What this erratum deliberately does not do

Reading `apps/api/Dockerfile` on 2026-12-15 shows lines 11–12:

```dockerfile
COPY apps/api/pyproject.toml ./apps/api/pyproject.toml
RUN uv pip install --system -r apps/api/pyproject.toml
```

The image build **neither copies nor uses `uv.lock`**; it re-resolves the `>=` floors at build time.
That **violates** the MUST this erratum has just written. Whether to fix the Dockerfile or to relax
the MUST is a decision, not a correction, so it is registered as **G-64** and left open.

## 3. Decisions recorded on 2026-12-15

| Question | Decision |
|---|---|
| Add the missing components or narrow the specification | narrow the specification; do not add them |
| Tailwind CSS row | deleted |
| Jest + Playwright row | deleted |
| RQ in the queue row | removed; Redis 7 stays |
| Pinning MUST | `pyproject.toml` + `uv.lock`, `uv.lock` authoritative, CI must install from the lockfile |
| The Dockerfile that ignores `uv.lock` | not decided here; registered as G-64 |
| Contract counts | unchanged |

## 4. What this erratum does not do

- It adds no table, column, enum type, endpoint, error code, MCP tool or RV.
- It does not change the implementation: no dependency is added, removed or pinned.
- It does not change `apps/api/Dockerfile`.
- It does not change `machine/registered-gaps.json`.

## 5. 中文摘要

所有者 2026-12-15 裁决：**按实现现状收窄规格，不补实现**。删除 §1.2 的 `样式 / Tailwind CSS / 3.4.x` 行（Tailwind 不在 `apps/web/package.json` 的 `dependencies` 或 `devDependencies`）与 `前端测试 / Jest + Playwright / Jest 29 / Playwright 1.48` 行（两者同样不在该文件）；队列行去掉 `RQ`，改为 `Redis 7` / 镜像 `redis:7-alpine` / Python 客户端 `redis` 8.2.x 并注明「无 RQ」（`rq` 不在 `pyproject.toml` 与 `uv.lock`）。依赖锁定 MUST 改写为实际口径：`apps/api/pyproject.toml` **与** `apps/api/uv.lock` 必须提交、**`uv.lock` 为权威 pin**（`pyproject.toml` 只声明 `>=` 下限）、`apps/web/package-lock.json` 必须提交、**CI 必须按 lockfile 安装**而不得按 `>=` 下限重新解析；前端仍用 `npm ci`、不用 `npm install`。v6.18 的披露注记替换为裁决说明。**本勘误不解决**：`apps/api/Dockerfile` 第 11–12 行 `COPY apps/api/pyproject.toml` + `uv pip install --system -r apps/api/pyproject.toml`——镜像构建**既不复制也不使用 `uv.lock`**，按下限现场解析，**违反**本版刚写下的 MUST；改 Dockerfile 还是放宽 MUST 是一次裁决，登记为 **G-64**，本批不做。**不新增表、列、枚举类型、错误码、端点、MCP 工具或 RV**，契约计数不变（41 / 60 / 78 / 26 / 7 / 161）；不改实现、不改 Dockerfile；`machine/registered-gaps.json` 未同步。
