# Specification Erratum — v6.24 (2026-12-15)

| Field | Value |
|---|---|
| Erratum ID | `OGB-SPEC-ERRATUM_2026-12-15-20` |
| Date | 2026-12-15 (Asia/Shanghai) |
| From | `OpenGameBase技术规格书_v6.23_公开版.md` (adopted 2026-12-15) |
| To | `OpenGameBase技术规格书_v6.24_公开版.md` |
| Gap | §28.5 listed 12 endpoints that the §3.2 endpoint overview — the only input of `tools/check_alignment.py::spec_endpoints()` — never contained; §3.2 in turn registers the implementation-shaped paths. The two contracts disagreed, and no gate could see §28.5 at all |
| Status | **ADOPTED — §28.5 narrowed to §3.2 and the implementation; two endpoints added** |
| Contract counts | 41 PG tables, **62 endpoints (60 → 62)**, 78 error codes, 26 enum types, 7 MCP tools, 166 RV |

> This is a **dated, versioned specification erratum**, not a silent edit. It is not legal advice.

## 1. What changed

**§3.2 gains two rows.** `DELETE /api/v1/claims/{claimId}` (withdraw → `withdrawn`) and
`POST /api/v1/claims/{claimId}/dispute` (`confirmed` → `disputed`). The endpoint baseline moves from
60 to **62**. A dated note records the new total; the v6.1 note that says 59 is **not rewritten**.

**§28.5 is rewritten to the implementation.** The owner chose direction **P-B** on 2026-12-15: §3.2 and
the implementation are authoritative, and §28.5 follows them. The table now lists the nine paths that
exist or are declared, and marks the rest **【预留】** — case detail, author inbox, curation desk,
full governance view and anonymous registration with e-mail confirmation. **【预留】 is not a promise**:
it must not be read as an endpoint that exists, is live, or is coming.

**The MUST list follows the same decision.** The only public usage interface is
`GET /api/v1/items/{itemType}/{entityId}/usage`, returning `{downstreamCount}` only, with 0 below the
small-sample threshold of 3; project URLs, domains, counts of claims that lack either consent and any
other quantity detail are forbidden. Repeat registration returns the first `id` with `200` instead of
creating a row. Showcase consent can only be opened through `/visibility`; registration and author
confirmation must not open either switch. While endpoints are 【预留】, the surface must not be
advertised — this restates the existing §17.6 / V3-21 MUST for this table and adds no new obligation.

**Two RV texts follow.** RV-28.2 names the implemented path instead of `usage-summary`. RV-28.7 is
marked 【预留】 because anonymous registration is now 【预留】; the RV count stays 166.

**A dated status note is appended to the v6.1 delivery note.** The 「新增端点」 bullet there still names
the v6.0 drafting paths; the note records that v6.24 narrowed §28.5 and leaves the historical text
untouched.

## 2. Decisions recorded on 2026-12-15

| Question | Decision |
|---|---|
| §3.2 vs §28.5 | **P-B** — §3.2 and the implementation are authoritative; §28.5 is rewritten, unimplemented endpoints become 【预留】 |
| Public usage payload | tighten to §28.5: drop the count of claims without both consents, apply the <3 suppression |
| Mirror-blocklist matcher | move down into `packages/shared_schemas` so `scripts/mirror_blocklist.py` imports it — one implementation, no second copy |
| Next implementation scope | batch 1 (privacy tightening + blocklist + error code `2003`) and batch 2 (withdraw / dispute entries, terminal states, idempotent registration) |
| §28.3 / §28.4 / §28.6 / §28.7 / §28.8 | unchanged in this version |
| `machine/registered-gaps.json` | unchanged; the ledger stays unsynchronised |

## 3. What this erratum does not do

- It changes **no code**. The two declared endpoints do not exist yet; their implementation and
  regression land in the next batch, and until then `tools/check_alignment.py --strict` reports
  「缺 2」 against v6.24. That window is expected and closes with the implementation batch.
- It does not decide the public wall's data source: the implementation still aggregates `usage_claims`
  while §28.2.2 describes curated `showcase_cases`. That contradiction stays open.
- It does not implement anonymous registration, the author inbox, the curation desk, case detail,
  `incident` creation, the 「正在核查」 placeholder, the one-hour purge, the §28.6 points, the 30-day
  auto-reject, the one-time author notification, the P3 switch or the §28.8 CLI surface.
- It adds no table, column, enum type, error code, MCP tool or RV, and changes no RV count.
- It does not claim that any service, endpoint or catalogue is live.

## 4. 中文摘要

v6.24 只改第二十八章的 API 契约面。**问题**：§28.5 原列 12 条端点，而 `tools/check_alignment.py::spec_endpoints()`
的唯一输入 §3.2 端点总览登记的是实现形状的路径——两套契约长期不一致，且没有任何闸门能看见 §28.5。
**裁决（2026-12-15，所有者）**：以 §3.2 与实现为准（P-B），§28.5 照实现改写，未实现的标【预留】；
**【预留】不是承诺**，不得读作端点已存在、已上线或即将上线。**改动**：§3.2 新增 `DELETE /api/v1/claims/{claimId}`
（撤回 → `withdrawn`）与 `POST /api/v1/claims/{claimId}/dispute`（`confirmed` → `disputed`）两行，端点 60 → **62**；
§28.5 表按实现重写，案例详情、作者收件箱、策展台、全量治理视图、匿名登记 + 邮件确认全部标【预留】；
MUST 同步——唯一公开使用量接口是 `GET /api/v1/items/{itemType}/{entityId}/usage`，只返回 `{downstreamCount}`，
双 opt-in 不足 3 条返回 0，**禁止**返回项目 URL、域名、未经双方同意的声明数或任何数量明细；重复登记返回首次 `id` 与 `200`；
展示授权只能经 `/visibility` 打开；【预留】期间不得对外宣称这些端点（§17.6 / V3-21 既有 MUST 的具体化，不是新增义务）。
RV-28.2 更正为实现路径，RV-28.7 标【预留】，RV 计数仍为 166。§3.2 的 v6.1 注记（写 59）与交付说明的 v6.0 原文**一律未改写**，
改为追加带日期的状态注记。**本勘误不改任何代码**：两个新端点的实现与回归在独立后续批次落地，落地前
`tools/check_alignment.py --strict` 对 v6.24 会报「缺 2」，这是预期窗口。**未决定**：公开墙的数据源（实现仍聚合 `usage_claims`，
§28.2.2 写的是人工策展的 `showcase_cases`）——该矛盾仍然开放。**未实现**：匿名登记、作者收件箱、策展台、案例详情、`incident`、
「正在核查」占位、1 小时 purge、§28.6 积分、30 天自动 `rejected`、作者一次性通知、P3 开关、§28.8 CLI 表面。
契约计数：41 表 / **62 端点** / 78 错误码 / 26 枚举类型 / 7 MCP 工具 / 166 RV；`machine/registered-gaps.json` 未同步。