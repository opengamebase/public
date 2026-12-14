<div align="center">

# OpenGameBase

**The Infrastructure for Open Game Development.**
**开放游戏开发的公共基础设施。**

旨在成为以规格书为先的目录，面向游戏、美术素材与可供 Agent 使用的 Skill——条目应由作者投稿、经过许可证校验、内容寻址并签名。公开目录为 4 条已核验、已授权的项目自有条目。

[![Spec v6.4](https://img.shields.io/badge/spec-v6.4-0B6E4F?style=flat-square)](OpenGameBase%E6%8A%80%E6%9C%AF%E8%A7%84%E6%A0%BC%E4%B9%A6_v6.4_%E5%85%AC%E5%BC%80%E7%89%88.md)
[![Status: pre-alpha](https://img.shields.io/badge/status-pre--alpha-9A6512?style=flat-square)](#项目状态与路线)
[![Contract 8/8 aligned](https://img.shields.io/badge/contract-8%2F8%20aligned-0B6E4F?style=flat-square)](tools/alignment_report.json)
[![Code: MIT](https://img.shields.io/badge/code-MIT-blue?style=flat-square)](LICENSE)
[![Docs: CC BY-SA 4.0](https://img.shields.io/badge/docs-CC%20BY--SA%204.0-blue?style=flat-square)](docs/LICENSE-DOCS)

[English（规范版本）](README.md) · **[简体中文](README.zh-CN.md)** · [官网](https://opengamebase.com/)

</div>

---

> **状态，如实说明：** OpenGameBase 处于 **pre-alpha**。规格书已完成，代码已与它完成静态对齐，但完整服务**尚未**在真实基础设施上做端到端启动。目前没有托管目录、没有公开 API、没有 Beta，也没有运行中的目录服务。公开目录规模为 **4**：四条均为项目自有、已授权且已审核的条目，被发现的候选不列入公开目录。没有对公网提供的 MCP 服务；冻结的七个工具已有真实、已在本地联调的 stdio 实现，但不是托管端点。公开站点 **[opengamebase.com](https://opengamebase.com/)** 是带有诚实证据区的静态介绍，不是运行中的目录。本地工具可用性与测试证据均标明范围，**不等于公网服务可用性声明**。详见[项目状态与路线](#项目状态与路线)。

OpenGameBase **以开放为核心，并按商业级标准打造**：一份公开规格书、机器可核对的契约、可移植的数据与开放许可。它的设计目标是让工作室、工具作者、研究者与未来的运营方都能自由采用、fork 或自托管 —— 无需申请许可，也不被锁定。

**从这里开始：**先阅读[机器可读契约入口](machine/contract-manifest.json)并校验哈希，再运行[离线检查](#现在能做什么)，随后按[规格书优先的贡献流程](CONTRIBUTING.md)参与。静态证据与运行时就绪之间的准确边界见[工程状态](docs/ENGINEERING_STATUS.md)。

## 为什么需要它

游戏开发建立在别人的成果之上，但生态缺的**不是内容数量，而是确定性**：

- **许可证藏在附注里。** 缺 `LICENSE`、或一句含糊的「仅供学习」，都会让下游复用变成一次法律猜测。
- **文件会被静默替换。** 若下载 URL 没有绑定内容哈希，昨天验过的产物与今天的产物就不是同一个对象 —— 事后也没人说得清。
- **Agent 没有可信信号。** 抓取来的 HTML 与自报的测试结果，无法让 AI Agent 可靠地区分安全的产物与陷阱。

多数目录优化的是数量。OpenGameBase 优化的是**「你能证明什么」**。来源可证属于文件本身 —— 一份带签名、可离线校验的记录，而不是平台的一句承诺。

## 规格书定义了什么

下列每项能力都**先**由[规格书 v6.4](OpenGameBase%E6%8A%80%E6%9C%AF%E8%A7%84%E6%A0%BC%E4%B9%A6_v6.4_%E5%85%AC%E5%BC%80%E7%89%88.md)定义，**再**谈实现。该文档是唯一事实来源。

| 能力 | 契约保证 | 出处 |
|---|---|---|
| **一个目录，三类条目** | 带源码的游戏、美术素材与 Agent Skill 共用同一套投影、索引与来源模型 | §16、§3.2 |
| **许可证从构造上就清晰** | 投稿时强制 SPDX 白名单；`NC` / `ND`、SSPL、Commons Clause 与缺失 `LICENSE` 一律拒绝 | §12.2 |
| **来源可证是一种文件格式** | 签名归属声明、SHA-256 内容哈希与外部 RFC 3161 时间戳与产物绑定 | §19、§21 |
| **实测，而非自报** | Skill 在断网、只读、非 root 的沙箱中运行；服务端重跑测试；缺测试命令绝不悄悄通过 | §8、RV-8.4 |
| **Agent 可以信任的 API** | 7 个无状态 MCP 工具，带类型化 JSON Schema 与明确的失败语义（错误绝不伪装成空成功） | §7 |
| **为可迁移而设计** | 带签名的 `ogb-archive v1` 导出、`ogbctl`、自托管与 `instanceRole=mirror` 都是一等公民 | §20、§22 |
| **只读分析** | 分析库独立、只读且仅管理员可访问；业务路由绝不回写分析库 | §27、RV-27.11 |

## 用数字说话

这些是机器核对出的契约数量，不是营销估计值，来自 `tools/` 与 `scripts/` 下的只读校验器。

| 契约 | 规格书 | 代码 | 结果 |
|---|---|---|---|
| 错误码（§6.2） | 78 | 78 | **完全一致**、零漂移 · 134 处引用全部在界内 |
| REST 端点（§3.2） | 59 | 59 | **59/59**，缺 0 / 多 0 |
| MCP 工具（§7.1） | 7 | 7 | **7/7**，全部挂 input/output schema |
| 协议断言（§7.0） | — | — | **17/17** · MCP `2026-07-28` |
| 分析边界 | — | — | **9/9** · L1 违规 0 |
| 数据库 schema | v6.4：40 张 PG 表 + 一等公民表 `addons`（计 41 张），1 个分区；另有 2 张已登记 L2 扩展 `source_probes`、`agent_grants` | 41 张规格 + 已登记 2 | **对齐**（规格 41、迁移 43、未登记多出 0） |
| 枚举对齐 | 25 个 PG 枚举名 | 25 个 Python `StrEnum` 类 | **25/25** · 36 个映射列 · ORM 检查 10/10 |
| 第三方审计回归 | — | — | **12/12** 已锁定 |
| 契约层校验 | — | — | `python tools/verify_spec.py` 与 `python scripts/check_agent_layer.py --snapshot` 以实跑结果为准 |

八段检查的结论记录在已提交的 `tools/alignment_report.json` 中；strict 实跑本身在工程母版里（已登记的 L2 扩展单独计数，不算未登记多表）。**请精确理解：**这是**静态契约结论**。它本身不启动 Docker / PostgreSQL / Redis / Meilisearch，也不证明完整服务端到端可用。当前工程环境已具备部分后端依赖并完成本地 MCP stdio 联调，但完整服务仍未通过运行时验收，不能据此宣称服务能够启动或已经上线。

## 架构

```mermaid
flowchart LR
    A[作者投稿] --> B[SPDX 许可证门禁]
    B --> C[断网沙箱]
    C --> D[签名来源可证]
    D --> E[(PostgreSQL 目录)]
    E --> F[REST / Web]
    E --> G[Meilisearch]
    E --> H[MCP · 7 个工具]
    E --> I[S3 兼容对象存储]
    E -. 事件 .-> J[事件总线]
    J --> K[ETL]
    K --> L[(DuckDB · 只读 · 仅管理员)]
```

投稿经过门禁、验证与签名后才进入目录。分析路径刻意独立且只读，符合 RV-27.11。

## 像产品一样打造，像契约一样验证

一个达到商业标准的项目，应该能把它做过的事摊开给人看：

- **只有一份权威规格书。** 与它冲突的是代码被改，而不是给冲突找理由。
- **机器核对的差异。** 已提交的 `tools/alignment_report.json` 记录了 strict 模式下八个独立部分的比对结论；比对工具本身在工程母版里。
- **禁止假绿。** 解析不到任何东西、或缺依赖的校验器必须显式失败。已发现并修复两次此类问题，并写成项目铁律，不是口号。
- **不造假数据。** 签名 URL 由真实 S3 presign 生成，配置缺失显式抛 `STORAGE_ERROR`；ETL 源表为空返回 `0`，绝不写占位指标。
- **保留历史。** 旧审计报告原文保留并补状态注记，避免旧数字被误读为现状。
- **每批独立可验收。** 规格书勘误与校验器修正分开提交，绝不靠放宽检查来消掉差异。

完整细节、命令与已知局限见 **[工程状态](docs/ENGINEERING_STATUS.md)**（该文档以中文维护）。

## 开放设计，写进规格

| 设计约束 | 出处 |
|---|---|
| 一份公开规格书作为唯一事实来源；八段独立的契约差异在 strict 模式下由机器逐段核对 | v6.4、`tools/alignment_report.json` |
| 代码 MIT，文档 CC BY-SA 4.0；不做混淆、反爬与隐藏接口 | `LICENSE`、`docs/LICENSE-DOCS` |
| Fork、镜像与自托管是一等能力；带签名的 `ogb-archive` 导出、`ogbctl` CLI 与镜像语义都写进契约 | §20、§22 |
| 不制造锁定：版本化、带签名的导出让目录与派生实例始终可迁移 | §20、§22 |
| 在 v6.4 范围内：不含结算、账单与周期性扣费类实现代码，不设付费置顶与赞助排序，核心访问不设付费墙；限制只作用于防滥用配额与沙箱算力 | §1 阅读须知 8、§17.6、§18.9、§21.7 |
| 规格书、参考实现与开放内容在 MIT / CC BY-SA 4.0 下**永久开源** —— 无论未来是否提供任何服务，都可 fork、自托管与完整导出；参考实现不在本仓库内 | §1 阅读须知 11、`LICENSE`、`docs/LICENSE-DOCS` |
| 不宣传未实现的能力 —— 公布状态，而不是承诺 | §17.6、V3-21 |

> **范围说明。** 以上约束描述的是**规格书 v6.4** 的工程范围，不是对项目长期方向的宣示，同样也不是「永不商业化」的承诺。任何变更都应通过公开、正式的规格书修订进行。v6.4 确实作出的长期承诺是：规格书与开放内容永久保持开源；参考实现同样受该承诺覆盖，但不在本仓库内。

> **发布范围（已采纳，2026-12-13 落地执行）。** 2026-11-29，拥有者记录了决策 `OGB-DR-2026-11-29-01`：采用「只公开契约」的边界。该决策已于 2026-12-13 通过发布生成的 Tier A 快照（公开仓库 `opengamebase/public`）落地执行；工程母版仍为私有。与 v6.1 阅读须知 10–11 及 §20/§22 的冲突已在 2026-12-05 采纳 v6.2 时收口；现行规格书为 v6.4（2026-12-13 升版）。我们不把该决策说成在 2026-12-13 之前已经生效，也不把 v6.1 的承诺写成「从未作出」。详见 [`docs/RELEASE_SCOPE_ERRATUM.md`](docs/RELEASE_SCOPE_ERRATUM.md)。

## 项目状态与路线

| 阶段 | 状态 | 含义 |
|---|---|---|
| 规格书 v6.4 | **已完成** | 29 章、13 个附录、158 个回归验证点 |
| 静态契约对齐 | 以 `--strict` 实跑与本轮重写的 `tools/alignment_report.json` 为准 | 8 段 strict、12/12 审计回归；单测数量只取当前完整实跑结果，未达目标门禁必须保留失败 |
| 运行时联调 | **进行中** | 七个 MCP 工具已通过真实 SDK 2.3 stdio 冒烟联调；本地 CLI 6.1.0、Skill 包与签名 `ogb-archive v1` 已实现。完整 Docker／API／PostgreSQL／Redis／Meilisearch／真实 ETL 路径尚未完成端到端验收。 |
| 托管目录与公开 Beta | **计划中** | 开放投稿、审核队列、公开 MCP 端点、运维文档 |
| 剩余验收 | **计划中** | 已登记审计项的逐项验收与剩余分析路由。本仓库的契约层 CI 工作流运行 `tools/verify_spec.py` 与 `scripts/check_agent_layer.py --snapshot`。 |

仓库目前处于 pre-alpha，契约仍在稳定期。公开站点仅为**静态介绍**；公开目录规模为 4，运行时尚未托管。决策 `OGB-DR-2026-11-29-01`（只公开契约）已于 2026-12-13 通过 `opengamebase/public` 落地执行；见 [`docs/RELEASE_SCOPE_ERRATUM.md`](docs/RELEASE_SCOPE_ERRATUM.md)。修改流程与本地检查见 [`CONTRIBUTING.md`](CONTRIBUTING.md)，安全问题请按 [`SECURITY.md`](SECURITY.md) 报告。

## 现在能做什么

目前没有可供外部使用的托管服务。本仓库承载规格书、机读契约层、政策文件集与可安装的离线验证器包。
安装 Python 3.12+ 后，可在仓库根目录运行两道校验：

```bash
python tools/verify_spec.py                      # 规格书结构与回归验证点
python scripts/check_agent_layer.py --snapshot   # 契约层与快照完整性
```

两者都是静态契约校验：不会启动 API、目录、账号体系或 MCP 服务，也不构成运行时证据。
完整情况见[工程状态](docs/ENGINEERING_STATUS.md)。

## 文档

| 文档 | 用途 |
|---|---|
| [规格书 v6.4](OpenGameBase%E6%8A%80%E6%9C%AF%E8%A7%84%E6%A0%BC%E4%B9%A6_v6.4_%E5%85%AC%E5%BC%80%E7%89%88.md) | **唯一事实来源** —— 29 章、13 个附录 |
| [工程状态](docs/ENGINEERING_STATUS.md) | 校验命令、对齐细节、已知局限 |
| [批次 3-B → 5 完成报告](docs/批次3-B至5完成报告.md) | 最新完成报告与如实登记的局限 |
| [第三方审计对照研究](docs/第三方审计对照研究.md) | 12 项 P0、6 处纠正、规格书勘误 |
| [v6.1 对齐实施方案](docs/v6.1对齐实施方案.md) | 批次路线与验收标准 |

## 语言与规格书

本项目**以英文为对外与协作主语言**：站点与 README 双语（默认英文，`?lang=zh` 切换中文），
Issue、PR 与设计讨论使用英文。技术规格书目前**仅中文版为权威文本**；
[英文导览](docs/SPECIFICATION-en.md)（非规范性文件）提供章节地图、机器核验的契约数字、
术语表与状态说明，[英文文档索引](docs/README.md) 覆盖全部文档，包括原文保留的中文历史报告。
经人工审校的规格书全量英译属于独立后续批次，**尚未开始**；在此之前中文原版仍是契约的
唯一事实来源。

## 法律与合规

项目在**任何服务存在之前**就先发布一整套法律基线：免责声明、法域映射、侵权通知与下架流程、
隐私、使用条款、商标与内容政策，以及带评分的风险登记表。这些是工程与运营层面的文件，
**不构成法律意见**；各目标司法辖区的法务复核是明确的上线前阻断项（见
[`docs/LEGAL.md`](docs/LEGAL.md) 第 5 节）。

| 文档 | 内容 |
|---|---|
| [`docs/LEGAL.md`](docs/LEGAL.md) | 免责声明、法域映射、Go / No-Go 阻断项 |
| [`docs/COPYRIGHT.md`](docs/COPYRIGHT.md) | **侵权举报 / 请求删除或下架** —— DMCA、欧盟 DSA、中国通知—删除、反通知、重复侵权者 |
| [`docs/PRIVACY.md`](docs/PRIVACY.md) | 当前收集的数据（基本没有）与未来设计 |
| [`docs/TERMS.md`](docs/TERMS.md) | 仅适用于仓库与静态站的使用条款 |
| [`docs/TRADEMARK.md`](docs/TRADEMARK.md) | 名称、Logo、fork 改名、提名性使用 |
| [`docs/CONTENT_POLICY.md`](docs/CONTENT_POLICY.md) | 收录政策、SPDX 门禁、署名 |
| [`docs/RISK_ASSESSMENT.md`](docs/RISK_ASSESSMENT.md) | 风险登记表、残余风险与 P0 阻断项 |

> **免责声明。** Pre-alpha，无线上服务。全部内容依 MIT / CC BY-SA 4.0 按**「原样」**提供，
> 不作任何担保。规格书定义的是契约，不证明实现已完成、可用或适合生产；页面数值均为格式示意。
> 本文不构成法律、财务或可用性建议。**权利人**请通过
> [takedown 表单](.github/ISSUE_TEMPLATE/takedown.yml) 报告侵权或请求移除，或通过
> [GitHub 项目主页](https://github.com/opengamebase) 联系仓库所有者，并注明这是法律通知。详见
> [`docs/COPYRIGHT.md`](docs/COPYRIGHT.md)。本页不公布邮箱地址；受监控的法务邮箱与注册版权代理
> 仍是未完成的上线前阻断项。
>
> **开源承诺（现行 v6.4）**：规格书与开放内容永久保持开源；参考实现同样受该承诺覆盖，但不在本仓库内。决策
> `OGB-DR-2026-11-29-01`（只公开契约）已于 2026-12-13 通过 `opengamebase/public` 落地执行；见 `docs/RELEASE_SCOPE_ERRATUM.md`
> 与 v6.2 采纳记录。关于 v6.4 范围的表述既不是对项目长期方向的宣示，也不是「永不商业化」的承诺。

## 参与贡献

OpenGameBase 处于 pre-alpha，规格书是唯一事实来源：行为变更必须先落到规格书。修改规则与精确的本地检查见 [`CONTRIBUTING.md`](CONTRIBUTING.md)，安全漏洞请按 [`SECURITY.md`](SECURITY.md) 私下报告。规格书、对齐报告与已公布的工程状态，是理解这个项目并据其自身声明监督它的起点。

## 许可

- **代码**（`packages/`、`scripts/`、`tools/`）：[MIT](LICENSE)
- **文档、规格书、项目文案与 Logo**：[CC BY-SA 4.0](docs/LICENSE-DOCS)；名称与 Logo 另受 §22.4 的 fork 改名规则约束。
- **用户投稿内容**：各自保留其 LICENSE；导出必须带署名。

---

<div align="center">

[English（规范版本）](README.md) · **简体中文**

*开放游戏开发的公共基础设施 —— 以开放方式构建，可移植、不被锁定。*

</div>
