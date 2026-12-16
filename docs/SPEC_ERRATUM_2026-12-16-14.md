# Specification Erratum — v6.42 (2026-12-16)

| Field | Value |
|---|---|
| Erratum ID | `OGB-SPEC-ERRATUM_2026-12-16-14` |
| Date | 2026-12-16 (Asia/Shanghai) |
| From | `OpenGameBase技术规格书_v6.41_公开版.md` (adopted 2026-12-16) |
| To | `OpenGameBase技术规格书_v6.42_公开版.md` |
| Subject | Smithery's outdated positioning in §29.1 and §29.3 |
| Status | **ADOPTED — no MUST is narrowed, relaxed or removed** |
| Contract counts | 41 PG tables, 67 endpoints, 78 error codes, 26 enum types, 7 MCP tools, 166 RV — **all unchanged** |

> This is a **dated, versioned specification erratum**, not a silent edit. It is not legal advice.

## 1. What the quarterly re-verification found

The 2026-12-16 quarterly peer re-verification read Smithery's own announcement: its **MCP proxy
and managed identity services shut down on 2026-10-31**. The site remains as a public,
non-proxied MCP directory now powered by Arcade.dev; the `run.tools` and `server.smithery.ai`
URLs, the Smithery API / Connect / Toolbox, accounts and API keys, and the CLI and SDKs all stop
working, and paid plans were refunded and cancelled. The live page is titled 「Smithery · MCP
servers, now part of Arcade」.

## 2. What changed — two rows

**§29.1 row 7.** The category moves from 「MCP 托管」 to 「MCP 目录（Arcade 旗下）」, the
relationship cell records the shutdown, and the `asOf` column becomes `2026-12-16` — the date
the row was actually re-verified.

**§29.3's P3 row.** 「远程托管网关（`ogb://gateway`）」 named Smithery as its reference. That
reference no longer holds: Smithery's hosted gateway is closed. The row now says so and **does
not substitute another reference**, per the owner's ruling.

## 3. What deliberately did not change

The specification names Smithery in six places. Four of them still stand:

- **§29.2** marks 「客户端配置片段一键复制」 as a Smithery strength. It still is — Smithery
  remains a directory that hands out client config; what it no longer is, is a hosted gateway.
- **§29.3's P1 row** cites Smithery for the same capability, and that row is already ✅.
- **§29.5** records 「自建托管运行 Skill（Smithery 模式）」 as not done. The decision rests on
  sandbox cost and security responsibility, not on whether Smithery still operates.
- **Appendix L** quotes Smithery as the motivation for client config snippets. That is a
  historical quotation.

## 4. What this erratum does not do

- It adds **no table, column, enum type, enum value, error code, endpoint, MCP tool, permission or
  RV**. Counts stay 41 / 67 / 78 / 26 / 7 / 166.
- It changes **no code** and makes no migration.
- It does **not** move the version pointers; every validator and document still reads v6.41.
- It does not find a replacement reference for §29.3's P3 row.

## 5. 中文摘要

v6.42 更正 Smithery 在 §29.1 与 §29.3 的过时定位。2026-12-16 的季度对标复核读到 Smithery 自己的公告：其 **MCP 代理与托管身份服务于
2026-10-31 关闭**，站点改为由 Arcade.dev 驱动的公开（非代理）MCP 目录；`run.tools` 与 `server.smithery.ai` 的 URL、
Smithery API / Connect / Toolbox、账号与 API key、CLI 与 SDK 全部停止工作，付费计划已退款并取消；现页面标题为
「Smithery · MCP servers, now part of Arcade」。**§29.1 第 7 行**的 category 由「MCP 托管」改为「MCP 目录（Arcade 旗下）」，
关系列注明关闭，`asOf` 记 `2026-12-16`（该行实际复核的日期）。**§29.3 的 P3 行**「远程托管网关（`ogb://gateway`）」原以 Smithery 为参照，
该参照已失效，本版如实标注且**不另找参照**。规格共六处提到 Smithery，其余四处**不改**：§29.2 的「客户端配置片段一键复制 · Smithery 强项」仍成立
（它仍是发配置片段的目录，只是不再是托管网关）；§29.3 的 P1 行已 ✅；§29.5 的「不做」理由是执行沙箱成本与安全责任，与 Smithery 是否仍在运营无关；
附录 L 是历史引述。**未新增任何表、列、枚举类型、错误码、端点、MCP 工具、权限项或 RV，不做迁移**；契约计数 41 表 / 67 端点 / 78 错误码 /
26 枚举类型 / 7 MCP 工具 / 166 RV。**本勘误不移动版本指针**，指针批为下一批。v6.41 文件顶部加历史版本注记，**正文未改写**。
