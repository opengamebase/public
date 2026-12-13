**OpenGameBase · Engineering Status & Verification** (archived document)

> **Status note (2026-12-13).** The repository was published as `opengamebase/public` on
> 2026-12-13. The body below was corrected on that date: the repository-visibility statements now
> describe the published repository, and the enum, ORM-enum and database-schema figures were
> updated to what `tools/alignment_report.json` records (25 enums, 36 mapped columns, 10 ORM enum
> checks, 7 schema checks, 41 spec tables, 43 migration tables, 0 unregistered extra tables).
> Every other figure and narrative line is the archived 2026-11/12 record.

> **Note (2026-11-29):** This is the former repository `README.md`, preserved as the archived engineering record except for the two relative link paths adjusted to its new location and the 2026-12-13 corrections listed in the status note above. It is maintained in Chinese and documents the engineering/contract-alignment status, validation commands and known limitations. The repository introduction is now a bilingual marketing page: [README.md](../README.md) (English, canonical) and [README.zh-CN.md](../README.zh-CN.md) (简体中文). All status claims here remain the authoritative technical detail behind the "Status" section of that page.
>
> **Caveat:** `ALL ALIGNED` below is a **static contract result**. Backend dependencies were not installed, no Docker / PostgreSQL / Redis / Meilisearch instance was started, and no end-to-end run was performed. It does not mean the service starts or that a hosted catalog exists.

> **Update (2026-11-29, R12):** The statements below that still list CI and lockfiles as hard gaps describe the state as of batches 3-B through 5. Those two gaps were closed later: **R2** added the contract CI workflows (`ci.yml`, `scheduled.yml`, `codegen-guard.yml`, `brand-guard.yml`; `site-check.yml` followed), and **R3** added `apps/api/uv.lock`, `apps/web/package-lock.json` and `scripts/check_lockfiles.py`. Runtime / end-to-end start-up, the 18 L2 analytics routes, and item-by-item acceptance of the 214 historical audit checks remain open. `ALL ALIGNED` is still a **static contract result**, not a runtime result. This note does not rewrite the historical batch narrative.

> **Update (2026-11-30):** A launch-readiness audit concluded that static contract gates are highly aligned, and that the official repository must stay private and no hosted service may be announced; the repository-visibility half was superseded on 2026-12-13 when the Tier A snapshot was published as `opengamebase/public`, while the "no hosted service may be announced" half still holds. Unit tests and some local integration have been run in this worktree's project `.venv` on the engineering machine. An audit machine without those packages (for example without FastAPI / SQLAlchemy / Pydantic / pytest) could not run the same tests — that is an environment gap, not a newly discovered runtime defect. Product end-to-end verification remains incomplete (the full Docker / PostgreSQL / Redis / Meilisearch / API / MCP / ETL path). In the last local integration pass, MinIO was not started. Implementation lockfiles and images currently differ from the pins in v6.1 §1.2 (Next.js 15.1 / React 19 / Pydantic 2.14 / Meilisearch 1.12 versus the specification's Next.js 14.2.x / Pydantic 2.9.x / Meilisearch 1.10); that drift is registered as G-21 and in the v6.2 draft, and is **not** a silent edit of v6.1 and not a reason to downgrade the implementation. This file still does not claim that a service is launchable.

> **Update (2026-11-30, launch-prep):** Parallel stage-4 work on the loopback stack is recorded in `internal/runtime/运行时验证记录_2026-11-30.md`. PostgreSQL / Redis / Meilisearch were reachable on 127.0.0.1; `tests/integration` passed 21 tests; public_stats stayed (0, 0, 0). MinIO could not be pulled (`minio/minio:latest` access denied). MCP SDK 2.x was probed in-process after a temporary venv install (not a lockfile change); there was no live API or live MCP HTTP transport. Sandbox images were not present locally. ETL empty-source batch returned 0 after a DSN normalization fix. This is not a launch announcement.

> **Update (2026-12-01, local agent toolchain):** The frozen seven MCP tools now have a real local stdio implementation backed by a selected `ogb-public-catalog-v1` JSON file; the official MCP SDK 2.3 client completed discovery, tool listing and tool calls in `scripts/smoke_mcp_stdio.py`. The default public-format catalog remains empty. A bundled Agent Skill, local `ogbctl` 6.1.0 package and signed `ogb-archive v1` implementation now provide static Skill validation, explicit offline-Docker-only execution, installation receipts, local Ed25519 keys, signed export, offline verification and trust-preserving import. Targeted adversarial tests cover malformed local catalogs, archive tampering, traversal, sensitive fields and unsigned trust demotion. `selfhost init` is implemented, but the complete Docker / API / live-ETL path has not been started and accepted in this batch; no hosted MCP, public submission service, PyPI release or public catalog is claimed. Private catalogs, evidence, credentials and keys remain local.

---

# OpenGameBase

> The Infrastructure for Open Game Development. 开放游戏基座：面向游戏开发素材、Skill 与工具链的开放收录与分发基础设施。

公开仓库（自 2026-12-13 发布为 `opengamebase/public`）。**当前基线：以权威规格书 v6.4 为准**；此前的 B 基线（以 v6.1 为准把代码整体对齐，2026-11-28 确认）保留为历史记录。用户交付的完整代码包已原样入库（`0f8e848`，109 文件 / 7583 行），此后每批改动都可 diff 追溯。

**状态（批次 3-B → 5 后）**：8 段契约严格断言全部通过，整体 **`ALL ALIGNED`** —— 错误码 78/78、MCP 工具 7/7、端点 59/59、协议 17/17、边界 9/9、schema 7/7、ORM 枚举 10/10、第三方 12 项 P0 回归 12/12；17 项单测真实通过。**但不伪称服务已可启动或已交付**：本机未装后端依赖与 MCP SDK 2.x、未起 Docker/PG/Redis/Meili，未做端到端联调；L2 路由与运行时联调仍是硬缺口（CI 与锁文件已在后续 R2 / R3 补上，见文首 2026-11-29 注记）。详见 `docs/批次3-B至5完成报告.md`。

## 仓库内容

| 路径 | 说明 |
|---|---|
| `OpenGameBase技术规格书_v6.4_公开版.md` | **唯一事实来源**。29 章 + 13 个附录标识；含 6.2 错误码权威表（78 码）、7.1 MCP 工具、3.2 端点、27.x 分析架构 |
| `docs/批次3-B至5完成报告.md` | **最新**：3-B / 3-C / 批次 4 / 批次 5 四批的改动、验收与局限 |
| `docs/第三方审计对照研究.md` | 第三方 12 项 P0 的逐项对照、6 处纠正、规格书自身勘误 |
| `docs/深度验证报告.md` | 技术规格书全文校验的发现清单、修订记录与遗留事项 |
| `docs/代码深度审计报告.md` | 对代码包的深度审计：25 项独立 P0、契约背离、复核修正 |
| `docs/审计报告_2026-11-28_复核.md` | 运行时冒烟复核：真实 `import app.main` + `TestClient`，12 项 P0 / 9 项 P1；原文保留，头部追加批次 3-A 处理状态 |
| `docs/v6.1对齐实施方案.md` | **B 基线执行清单**：权威源、初始契约快照、批次与验收标准、进度追踪（Q1–Q4 已决） |
| `docs/决策记录_Q1-Q4.md` | 四项疑点决策：MCP 协议版本事实核查、RV-27.7 权限分级、DuckDB 只读分析库、SSH 部署密钥 |
| `docs/错误码迁移映射.md` | 批次 2 的 21 条符号映射、11 项同名换码与 CI 保障 |
| `apps/analytics/etl.py` | 分析库**写侧**：3 张 DuckDB 表 + `aggregate()` 纯函数 + PG 抽取 + watermark 同事务；源表无新行返回 0，不造假数据 |
| `apps/mcp/registry.py` · `dispatcher.py` · `server.py` | MCP 零依赖分发核心 + SDK 2.x 低层 `Server` 适配层 |
| `apps/` · `packages/` · `deploy/` · `scripts/` · `tests/` · `.env.example` · `Makefile` | 用户交付的代码（原样入库后逐批对齐） |
| `docs/代码包原始README.md` | zip 自带 README 的归档，内容多有不实，勿作项目说明 |

### 校验工具（均只读，不改源码；`check_error_codes.py --sync` 是显式生成模式）

| 工具 | 作用 |
|---|---|
| `tools/verify_spec.py` | 规格书结构：围栏/语法、章节、RV、错误码撞号、交叉引用、环境变量、端点、元信息 |
| `tools/verify_imports.py` | 内部导入链静态可解析（无需安装第三方依赖） |
| `scripts/check_error_codes.py` | 从 6.2 生成并校验三处错误码产物，检查代码引用越界 |
| `scripts/check_enums.py` | 规格书 `CREATE TYPE` ↔ 迁移 `ENUMS` ↔ Python `StrEnum` 三方 parity |
| `scripts/check_upstream_repos.py` | 禁止硬编码外部仓库 URL |
| `tools/check_alignment.py` | B 基线契约 diff：errors / mcp / endpoints / protocol / boundary / schema / **orm_enum** / regression |
| `tools/verify_report.json` · `tools/alignment_report.json` | 两个检查器的**全量**输出（分段 `--section` 结果另存 `alignment_report_<section>.json`，不覆盖全量报告，且不入库） |

```bash
python tools/verify_spec.py                              # P0=0 / P1=0 / P2=37
python tools/verify_imports.py                          # PASS, 64 模块
python scripts/check_error_codes.py                     # 78/78 ALL ALIGNED
python scripts/check_enums.py                          # PARITY OK 25/25/25
python scripts/check_upstream_repos.py
python -m unittest discover -s tests/unit              # 17 项全通过
python tools/check_alignment.py                         # ALL ALIGNED
for s in errors mcp endpoints protocol boundary schema orm_enum regression; do \
  python tools/check_alignment.py --section=$s --strict || exit 1; done
```

## 当前对齐度

| 契约 | 规格书 | 代码 | 状态 |
|---|---|---|---|
| 6.2 错误码 | 78 码 | 78 码 | ✅ **完全一致**，零差异 |
| 7.0 MCP 协议 | `2026-07-28` | SDK 2.x 低层 Server | ✅ **17/17**（含 `server/discover`、snake_case wire 类型） |
| 7.1 MCP 工具 | 7 个 `ogb_` | 7 个 `ogb_` | ✅ **7/7**，全部挂 inputSchema / outputSchema |
| 27.x 分析边界 | 只读分析库 + admin 独占 | AnalyticsReader 分层 | ✅ 9/9、L1 违规 0；**18** 个 L2 路由待批次 7 |
| 第三方 12 项 P0 | — | 已处置 | ✅ 回归断言 **12/12** |
| 3.2 端点 | 59 | 59 | ✅ **命中 59 / 缺 0 / 多 0** |
| DB schema | PG 41 表（40 + 一等公民 `addons`）+ 1 分区 | 迁移 43 表（含 2 张已登记 L2 扩展）+ 1 分区 | ✅ **缺 0 / 未登记多表 0**；DuckDB 3 表 + ETL 已解锁 |
| 2.1 枚举 | 25 个 `CREATE TYPE` | 25 StrEnum / 36 ORM 列 | ✅ **25/25/25 parity + 10/10** |

整体为 **`ALL ALIGNED`**（8 段 strict 全绿）。**这是静态契约结论，不是运行时结论**：服务可启动性、MCP SDK 端到端、ETL 联调、18 个 L2 路由仍未完成，见 `docs/批次3-B至5完成报告.md` 第六节。CI 与锁文件已在后续 R2 / R3 补上，见文首 2026-11-29 注记。

> 说明：`verify_spec.py` 的 P0=0 / P1=0 **只覆盖结构维度**（编号、错误码、统计、引用），不代表技术语义或运行时已通过。语义与运行时结论见 `docs/第三方审计对照研究.md`、`docs/代码深度审计报告.md`。

## 版本沿革

| 版本 | 内容 |
|---|---|
| v1.0 → v2.0 | 补齐文件存储、认证授权、错误码三项 P0 缺陷 |
| v3.0 | 统一条目与许可证知识层、用量计量与能力分级、扩展点契约 |
| v4.0 | 来源可证、身份可迁、首发信任、品牌防混淆 |
| v5.0 | 无人值守、存储分层、全自动收录、零代码产品面 |
| v6.0 | 分析大屏、下游采用追踪、横向对标、引擎预设与客户端配置 |
| **v6.1** | **一致性校验修订**：重建第七章、错误码权威表补全与撞号消歧、章节/RV 归位、统计口径机器化、附录勘误；不新增功能。后续又修 6.2 计数 77→78、1.2 SDK 版本、2.2 `token_version`、8.4 沙箱示例、8.2 校验器路径 |

## 当前工作流（B 基线）

1. 每次改动前先确认规格书对应章节（6.2 错误码 / 1.4 配置 / 7.1 工具 / 3.2 端点），**不以代码内部自洽为由保留冲突实现**。
2. 按 `docs/v6.1对齐实施方案.md` 的批次推进；每批独立提交，跑完全部校验器再进入下一批。
3. 三条不可协商的约束：追踪与展示默认 opt-in；大屏只读分析库，业务路由层不得出现 `duckdb` / `clickhouse`；指纹比对仅内部提示，永不对外。
4. 沙箱必须真实运行用户测试命令（`entrypoint=""` + `detach/wait`），禁止「假 passing」；沙箱不可用必须留队报错，不得回落宿主机执行。
5. **禁止假绿**：任何校验器在解析结果为空或依赖缺失时必须显式失败，不得输出 PASS（见 `scripts/check_enums.py` 的自查记录）。

## 技术栈（锁定版本见规格书 1.2）

Python 3.12 · FastAPI 0.115 · Pydantic 2.12（MCP SDK 2.x floor） · SQLAlchemy 2.0 · PostgreSQL 16 · Redis 7 · Meilisearch 1.12 · S3 兼容对象存储 · Next.js 15 / React 19 App Router · TypeScript 5.7 · MCP SDK 2.x（协议 `2026-07-28`，官方 Current 修订；低层 `Server` + `httpx2`）。

## 许可证分层

- **代码**（`apps/`、`packages/`、`scripts/`、`tools/`）：MIT，见 [LICENSE](../LICENSE)。
- **项目文案 / 文档 / Logo**：CC-BY-SA-4.0，见 [docs/LICENSE-DOCS](LICENSE-DOCS)；名称与 Logo 另受商标规则约束，fork / 自托管须按规格书 22.4 改名或标注。
- **用户投稿内容**：各自 LICENSE，本站不做二次限制，导出必须带署名。
