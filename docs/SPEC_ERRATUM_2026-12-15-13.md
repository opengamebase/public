# Specification Erratum — v6.17 (2026-12-15)

| Field | Value |
|---|---|
| Erratum ID | `OGB-SPEC-ERRATUM-2026-12-15-13` |
| Date | 2026-12-15 (Asia/Shanghai) |
| From | `OpenGameBase技术规格书_v6.16_公开版.md` (adopted 2026-12-15) |
| To | `OpenGameBase技术规格书_v6.17_公开版.md` |
| Gap | G-31: verification depth is binary, so a record cannot say which checks ran |
| Status | **ADOPTED — verification depth tiers; contract counts change** |
| Contract counts | RV **160 → 161**; **4 new columns**; tables 41, endpoints 60, error codes 78, enum types 26, MCP tools 7 unchanged |

> This is a **dated, versioned specification erratum**, not a silent edit. It is not legal advice.

## 1. What changed

v6.17 adds verification depth tiers. A record can now say **which checks ran, when, against which
digest, and what the run does not prove**.

- **Six tiers, each recorded independently**: `static_shape` (method `static_check`, and explicitly
  **not** a runtime claim), `smoke_run`, `deterministic_simulation`, `sandbox_execution`,
  `preview_generation`, `pre_publish_recheck`. The five-step upstream chain combines "static check
  and short smoke run" into one step; this erratum **splits them**, because keeping static and
  runtime apart is what makes "a static check must not be read as runtime verification" enforceable.
- Each tier's record follows `machine/contracts/verification-record.json`: `status`
  (`not_run` / `passed` / `failed` / `blocked` / `stale`), `verifiedOn`, `testedVersion`,
  `testedDigest`, `runId`, `method`, `checks[]`, `coverage`, `limitations[]`, `evidenceFiles[]`.
- **A higher tier passing never implies a lower one passed.** A tier that did not run must say
  `not_run` and must not be inferred from any other tier.
- `blocked` means the environment or authorisation was missing and is **not** `failed`; `stale` means
  the artefact changed after the check. When the digest changes, the old record **must** become
  `stale` with a fresh `runId`; it must never be relabelled as new evidence.
- Every record **must** state what it does not prove; absence of a failure is not proof of
  correctness.
- `runtime_verification` keeps its meaning and must stay truthful: only a `passed` `sandbox_execution`
  tier may move it off `not_run`, and a static pass **must not** change it.
- Storage is `verification_records JSONB NOT NULL DEFAULT '[]'` on `games` / `assets` / `skills` /
  `addons` — 4 columns, **no new table**, and **no new enum type** (the value sets live in the JSON).
- **RV-2.10** is added, so the RV count moves from 160 to 161.

## 2. Decisions recorded on 2026-12-15

| Question | Decision |
|---|---|
| Five steps or six tiers | six; static and smoke are split so a static pass cannot read as runtime |
| Does a higher tier imply a lower one | no; tiers are independent claims |
| Storage | one JSONB array column per entity table; no new table, no new enum |
| `runtime_verification` | unchanged; only `sandbox_execution` passed may move it off `not_run` |
| Execution during collection | still forbidden; tiering authorises nothing |
| Quality floor | unchanged; tiering is not a relaxation |

## 3. What this erratum does not do

- It adds no table, endpoint, error code, enum type or MCP tool.
- It does not relax any licence or quality floor.
- It does not authorise executing upstream code.
- It does not change the implementation: no column, migration, ORM mapping or test exists yet.
- It does not promote `machine/contracts/verification-record.json` out of its `PROPOSED / NOT APPLIED`
  status, and does not move it into the Tier A include list; both are a separate follow-up, because
  that file is hand-maintained and outside the generator.
- It does not change `machine/registered-gaps.json`.

## 4. Required follow-up

An **independent batch** adds the four columns in a migration, maps them in the ORM, updates the
column-level validator, moves the version pointers to v6.17 and regenerates the contract layer. The
Tier A whitelist gains the v6.17 specification and this erratum in the same batch as the
specification.

## 5. 中文摘要

v6.17 新增验证深度分层：记录现在能说**哪几项检查跑过、什么时候跑的、对哪个摘要跑的、以及这次验证不证明什么**。**六层，每层独立记录**：`static_shape`（method `static_check`，**明确不构成运行验证**）、`smoke_run`、`deterministic_simulation`、`sandbox_execution`、`preview_generation`、`pre_publish_recheck`。上游登记的五步链把「静态检查 + 短冒烟运行」合为一步，本版**拆成两层**——把静态与运行分开，「静态检查不得被读作运行验证」才可执行。每层记录遵循 `machine/contracts/verification-record.json`：`status`（`not_run` / `passed` / `failed` / `blocked` / `stale`）、`verifiedOn`、`testedVersion`、`testedDigest`、`runId`、`method`、`checks[]`、`coverage`、`limitations[]`、`evidenceFiles[]`。**更高层通过不得推断更低层通过**；没跑的层必须如实 `not_run`。`blocked` 表示环境或授权缺失，**不是** `failed`；`stale` 表示产物在检查后变了——摘要变化后旧记录必须 `stale` 且 `runId` 换新，**不得**重贴标签当作新证据。每条记录**必须**写明它不证明什么；「没有失败」不等于「正确」。`runtime_verification` 语义不变且必须真实：只有 `sandbox_execution` 层 `passed` 才能让它离开 `not_run`，静态层通过**不得**改变它。承载方式是四张实体表各一个 `verification_records JSONB NOT NULL DEFAULT '[]'`——**4 列、不新增表、不新增枚举类型**（取值写在 JSON 里）。新增 **RV-2.10**。**契约计数变化**：RV 160 → **161**，新增 4 列；表 41 / 端点 60 / 错误码 78 / 枚举 26 / MCP 7 不变。不是许可或质量门槛的放宽，不授权在采集期间执行上游代码；`machine/contracts/verification-record.json` 的状态提升与 Tier A 纳入属独立后续批次；`machine/registered-gaps.json` 未同步。
