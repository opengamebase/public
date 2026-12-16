# Specification Erratum — v6.25 (2026-12-15)

| Field | Value |
|---|---|
| Erratum ID | `OGB-SPEC-ERRATUM_2026-12-15-21` |
| Date | 2026-12-15 (Asia/Shanghai) |
| From | `OpenGameBase技术规格书_v6.24_公开版.md` (adopted 2026-12-15) |
| To | `OpenGameBase技术规格书_v6.25_公开版.md` |
| Gap | The public wall still aggregated `usage_claims` while §28.2.2 describes curated `showcase_cases`; case detail and the curation desk were 【预留】; §4.3 had no curation permission; §28.7 required an `incident` P1 that nothing wrote |
| Status | **ADOPTED — case wall and curation desk declared; 3 endpoints added; 1 permission added** |
| Contract counts | 41 PG tables, **65 endpoints (62 → 65)**, 78 error codes, 26 enum types, 7 MCP tools, 166 RV |

> This is a **dated, versioned specification erratum**, not a silent edit. It is not legal advice.

## 1. What changed

**§3.2 gains three rows.** `GET /api/v1/showcase/{slug}`, `POST /api/v1/admin/showcase` and
`PATCH /api/v1/admin/showcase/{id}`; the endpoint baseline moves from 62 to **65**. A dated note records
the new total; the v6.1 and v6.24 notes are **not rewritten**.

**§4.3 gains a curation row and a MUST.** Case curation (create / edit / feature / unpublish) is admin-only
through the new permission item `showcase:curate`, judged by `app/core/permissions.py::can` — the single
authorisation entry. Writing `if user.role == "admin"` in business code stays forbidden.

**§28.5 promotes three 【预留】 rows to implemented rows** and rewrites the wall row: the public wall
returns only published `showcase_cases` and no longer aggregates `usage_claims`. Case detail returns only
published cases and `404` for unpublished or `disputed` ones. Author inbox, full governance view and
anonymous registration stay 【预留】 — **【预留】 is not a promise**.

**New MUSTs.** The wall and case detail return only `published_at IS NOT NULL`; withdrawal or dispute
immediately unpublishes every published case referencing that claim (`published_at=NULL`, rows kept), and
a withdrawn case cascades `claim.author_showcase_opt_in=false` per §28.2.2; a dispute writes one
`incidents` row (`severity=P1`, `state=open`, de-duplicated by `fingerprint`) whose `detail` never leaves
the internal surface; the 「正在核查」 placeholder and the one-hour CDN purge are 【预留】 because this
repository has neither a public case page nor a CDN.

**Two RV texts follow.** RV-28.6 is marked 【预留】 (no purge target). RV-28.8 now requires `404` plus the
`incident` P1 and marks the placeholder 【预留】. The RV count stays 166.

## 2. Decisions recorded on 2026-12-15

| Question | Decision |
|---|---|
| Endpoint scope | wall reads cases + curation desk: `GET /showcase/{slug}`, `POST` / `PATCH /admin/showcase*` (62 → 65); the governance view is not in this batch |
| Curation authorisation | new `showcase:curate` permission in §4.3, admin only |
| Purge and 「正在核查」 placeholder | 【预留】; this batch guarantees only immediate database unpublishing and a public API that no longer returns the case |
| `incident` | written on dispute: P1, `state=open`, `fingerprint` de-duplicated |
| Old `usage_claims` aggregation | deleted in the implementation batch — no second wall |

## 3. What this erratum does not do

- It changes **no code**. The three declared endpoints do not exist yet; implementation and regression land
  in the next batch, and until then `tools/check_alignment.py --strict` reports 「缺 3」 against v6.25.
- It does not create any case: the wall will be empty until something is curated.
- It does not implement the author inbox, the governance view, anonymous registration, the §28.6 points,
  the 30-day auto-reject, the one-time author notification, the P3 switch, the §28.8 CLI or the §28.4 / §28.8
  front end.
- It does not prove the `check_showcase_claims` trigger at runtime: no migration was executed.
- It adds no table, column, enum type, error code, MCP tool or RV, and changes no RV count.
- It does not claim that any service, endpoint or catalogue is live.

## 4. 中文摘要

v6.25 把案例墙与策展台写进契约。**问题**：公开墙仍在聚合 `usage_claims`，而 §28.2.2 写的是人工策展的 `showcase_cases`；
案例详情与策展台是【预留】；§4.3 没有策展权限；§28.7 要求的 `incident` P1 无人写。**改动**：§3.2 新增 `GET /api/v1/showcase/{slug}`、
`POST /api/v1/admin/showcase`、`PATCH /api/v1/admin/showcase/{id}` 三行（端点 62 → **65**）；§4.3 新增策展能力行与 MUST——
策展只对权限项 `showcase:curate`（仅 admin）开放，判定仍走 `app/core/permissions.py::can`；§28.5 把三条【预留】升级为实现行，
公开墙改为**只返回已发布的 `showcase_cases`**、不再聚合 `usage_claims`，案例详情对下架或 `disputed` 一律 `404`；
新增 MUST——撤回或争议时立即下架引用该 claim 的已发布案例（`published_at=NULL`、行保留），案例被撤时按 §28.2.2 级联
`claim.author_showcase_opt_in=false`；`disputed` 写一条 `incidents`（`severity=P1`、`state=open`、`fingerprint` 去重），
`detail` 不进任何对外面；「正在核查」占位与 1 小时 CDN purge 标【预留】（本仓库没有公开案例页也没有 CDN）。
RV-28.6 标【预留】，RV-28.8 改为「`404` + `incident` P1 已建 + 占位【预留】」，RV 仍 166。作者收件箱、全量治理视图、
匿名登记仍是【预留】，**【预留】不是承诺**。**本勘误不改任何代码**：三条端点的实现与回归在独立后续批次，落地前
`tools/check_alignment.py --strict` 对 v6.25 报「缺 3」。**未创建任何案例**——在有人策展之前墙是空的。
契约计数：41 表 / **65 端点** / 78 错误码 / 26 枚举类型 / 7 MCP 工具 / 166 RV；`machine/registered-gaps.json` 未同步。

## 5. 更正注记（2026-12-15，追加，不改写上文）

v6.25 首次提交（`58d5145`）时，**标题、文档状态、版本、兼容性、修订清单与文末标记仍写 v6.24**——
应用脚本把头部改动写丢了，同批的正文改动（§3.2 三行、§4.3 策展权限、§28.5 案例面、§28.2.2 注记、
RV-28.6 / RV-28.8）全部正确。本次**只更正这 6 处标注**，上文任何结论不变；`tools/verify_spec.py`
报告 `title` 与 `last_line` 均为 v6.25，P0 0 / P1 0。

同批把 `scripts/check_docs_i18n.py` 与 `scripts/check_brand_guard.py` 的规格指针由 v6.4 改为 v6.25
（既有漂移）；两者对规格的断言是「头部有英文读者注记」与「永久开源承诺存在」，v6.25 均满足。

仍读 v6.4 的另外三处指针（`scripts/check_legal_guard.py`、`scripts/render_spec_html.py`、
`tests/unit/test_item_type_check.py`）本批**未修改**，待裁决。

## 6. 第二次更正注记（2026-12-15，追加，不改写上文）

上文与 v6.25 正文都写过「本仓库没有公开案例页也没有 CDN」——**这是事实错误**：
`apps/web/app/showcase/page.tsx` 与 `components/showcase/CaseWall.tsx` 存在，并消费
`GET /api/v1/showcase`（ISR `revalidate=120` 秒）。按所有者裁决，purge 与「正在核查」占位
**保持【预留】**，但事实前提改为如实描述：有公开案例页、最长约 2 分钟自然失效（满足
「1 小时内失效」），没有 CDN，也没有主动 purge 钩子。契约状态不变，只改这两处措辞
（§28.5 末条 MUST 与 RV-28.6）。

同批（批 4）把三处仍读 v6.4 的指针改为 v6.25：`scripts/check_legal_guard.py`、
`scripts/render_spec_html.py`、`tests/unit/test_item_type_check.py`。