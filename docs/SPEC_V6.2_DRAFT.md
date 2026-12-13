# Specification v6.2 — adopted (record of the candidate text)

| Field | Value |
|---|---|
| Document type | **Adoption record**: the release-candidate text that became the operative v6.2 specification |
| Adopted version | v6.2 |
| Date drafted | 2026-11-29 (Asia/Shanghai) |
| Release candidate assembled | 2026-12-05 (Asia/Shanghai) |
| Adopted | 2026-12-05 (Asia/Shanghai), owner decision |
| Status | **ADOPTED** — the v6.2 body is now the operative specification |
| Current authority | Technical specification v6.2 (Chinese) — the v6.2 body is not part of this repository; the operative specification is v6.4 |
| Related records | [`RELEASE_SCOPE_ERRATUM.md`](RELEASE_SCOPE_ERRATUM.md) (decision `OGB-DR-2026-11-29-01`, adopted, **still not yet in force** as a publication boundary); [`SPEC_GAP_REGISTER.md`](SPEC_GAP_REGISTER.md) (G-01 / G-02 / G-07 `ADOPTED in v6.2`); `NOTICE_HISTORY_DRAFT.md` (private working draft, not published in Tier A) |

> **Status note (2026-12-13).** Decision `OGB-DR-2026-11-29-01` was carried out on 2026-12-13 by
> publishing the generated Tier A snapshot as `opengamebase/public`. The "still not yet in force"
> wording in the metadata table and in the body below is the 2026-12-05 wording and is kept
> verbatim as the adoption record of this draft.

> **Read this first.** This file is retained as the adoption record of the
> candidate text. The operative specification is now v6.4; the v6.2 body is not part of
> this repository. Adoption of v6.2 is a
> specification-authority change; it does **not** put the contracts-first
> publication boundary (OGB-DR-2026-11-29-01) into force, does not make the
> repository public, and does not close the counsel-review pre-publication
> blocker recorded in `NOTICE` and `RELEASE_SCOPE_ERRATUM.md`. This document is
> not legal advice.

---

## 1. Why a v6.2 is required

Decision `OGB-DR-2026-11-29-01` adopts a **contracts-first** publication
boundary (Tier A public; reference implementation, site appearance and
operations stay out of the public repository). That decision is already on
record, but it **conflicts** with v6.1 reading notes 10 and 11, with §20 / §22
self-hosting, and with §22.4 fork rules. The decision record itself says the
conflict cannot be hidden and cannot be described as "the commitment has not
changed". Closing it requires this revision.

Separately, the gap register records three contract changes that must precede
any real catalogue: a first-class `addon` type (G-01), a split of licence and
freedom facets (G-02), and a decision on the licence whitelist (G-07). Those
items are drafted here so they can be adopted together with, or immediately
after, the publication-scope wording — still only when the owner so decides.

---

## 2. Proposed resolution of C-1 … C-4

The proposed replacements below are **candidate v6.2 text**. They are not
substituted into the v6.1 file.

### C-1 — reading note 10 (no technical restriction on copying)

**v6.1 today:** no code obfuscation, anti-scraping or hidden interfaces; any
PR whose technical goal is *restricting copying* must be rejected.

**Proposed v6.2 note 10 (intent, not final legal wording):** keep the ban on
obfuscation, anti-scraping and hidden interfaces in every **published**
artifact and in any running service. Clarify that a dated *publication-scope*
decision about which trees belong in the official public repository is not a
technical anti-copy measure, is recorded separately (currently
`OGB-DR-2026-11-29-01`), and must not be used to justify obfuscation, hidden
APIs, or scraper traps. Material that *is* published — including the contract
layer and the site-published specification copy — still has no obfuscation
and no hidden interface. Withholding the reference implementation and site
source from the public repository is an explicit, dated narrowing of what is
published, and must be described as such.

### C-2 — §20 / §22 self-hosting as a first-class contract

**v6.1 today:** self-hosting, forking, mirroring and full export are
first-class; "an open-source project is naturally forked — that is a feature,
not a risk".

**Proposed v6.2 clarification:** the self-hosting *contract* (archive format,
`ogbctl`, mirror labelling, export, renaming rules) stays first-class. A
public repository that contains only the contract layer **cannot** be used as
a turn-key self-hosting kit from that repository alone. The contract remains
implementable: a third party may build a compatible instance from the public
specification without permission. The engineering mother copy, and any
already-distributed MIT tree, remain the channels from which the *current*
reference implementation can be obtained. v6.2 should say this in §20 and
§22 in so many words, so nobody is told they can "clone the public repo and
self-host" when that snapshot does not contain the implementation.

### C-3 — reading note 11 / README "reference implementation stays permanently open source"

**v6.1 today:** the published specification, **reference implementation** and
open content stay permanently open source under MIT / CC BY-SA 4.0.

**Proposed v6.2 note 11 (intent):** split three facts that v6.1 currently
joins into one sentence:

1. **Already published and already distributed material** keeps the licence
   under which it was obtained. Rights already granted are not withdrawn by a
   later publication-scope decision or by a repository rewrite. See the
   NOTICE history draft.
2. **The specification itself**, once published, stays under CC BY-SA 4.0 and
   remains the public, permanently open contract.
3. **Future official-repository publication**, from the moment
   `OGB-DR-2026-11-29-01` takes effect, follows the contracts-first (Tier A)
   boundary. The reference implementation remains MIT-licensed in the
   engineering mother copy and may be published later; it is **not** part of
   the public official repository at the moment the decision takes effect.
   That is a narrowing of the v6.1 long-term wording, not a claim that the
   wording never changed.

README, NOTICE, the English guide and site copy must be updated in the same
batch so they state both the residual v6.1-era commitment for already
distributed material and the narrowed future publication scope.

### C-4 — §22.4 fork renaming rules

**v6.1 today:** fork / self-hosted instances must rename or label according
to §22.4 and `docs/TRADEMARK.md`.

**Proposed v6.2 clarification:** those rules still bind anyone who obtained
the code or the brand assets through an authorised channel — including the
briefly public commits described in the NOTICE history draft, the engineering
mother copy, and any later publication of the implementation. They also bind
reuse of the public contract layer and of the site-published specification
copy. They are not void just because the public official repository, at the
effective moment, does not contain a turn-key implementation. They still do
not create a trademark registration.

### Validators and tests required in the adopting batch

If and when this revision is adopted: update `tools/verify_spec.py` and any
alignment / legal / brand guards that assert the current note 11 wording;
add a regression that the site and README present *both* the residual
already-distributed rights and the not-yet-or-now-in-force publication
boundary, and never describe the decision as "the commitment has not
changed". Do **not** loosen a checker to hide a remaining diff.

---

## 3. Proposed G-07 — licence whitelist

**Gap:** v6.1 §11.1 (policy summary) and §16.2 (authoritative `licenses`
table) are not the same list. Real sources such as OpenGameArt and
Game-icons.net are largely CC BY / BY-SA **3.0**. GPL `only` versus
`or-later` is not consistently represented.

**Observed mismatch (must be resolved in the adopting batch, not papered
over):**

| Topic | §11.1 summary today | §16.2 table today |
|---|---|---|
| CC BY / BY-SA 3.0 | not listed | not listed |
| CC BY / BY-SA 4.0 | accepted for assets | listed, assets only |
| OGA-BY-3.0 | accepted for assets | listed, assets only |
| OGA-BY-4.0 | accepted for assets | **missing** |
| GPL / LGPL / AGPL | `*-or-later` in the summary | `GPL-3.0-only`, `LGPL-3.0-only`, `AGPL-3.0-only`; no GPL-2.0 |
| Zlib | not in the summary | listed |
| OFL-1.1 | accepted (fonts) | listed, fonts only |

**Proposed decision (for the owner to adopt or amend):**

1. Treat §16.2 as the only machine-checked whitelist. §11.1 becomes a short
   pointer, not a second list. A parity test must fail the build if they
   drift.
2. **Admit** `CC-BY-3.0` and `CC-BY-SA-3.0` for assets, because they are the
   actual licences of major author-submitted sources. Do not rewrite 3.0 as
   4.0.
3. **Admit** `OGA-BY-4.0` in §16.2 so the table matches the §11.1 summary.
4. **Admit both SPDX variants** where they exist: `GPL-2.0-only`,
   `GPL-2.0-or-later`, `GPL-3.0-only`, `GPL-3.0-or-later`, and the same
   pattern for LGPL and AGPL. The identifier in the record must be the exact
   SPDX id; `only` and `or-later` must not be collapsed.
5. **Keep rejecting** any Creative Commons `-NC` / `-ND` variant, SSPL,
   Commons Clause, BUSL-style source-available, "free for learning" without
   an SPDX id, and a missing `LICENSE` on code entries.
6. Record `is_spdx_deprecated` honestly for 3.0 CC licences; deprecation
   does not by itself mean rejection.

This decision is deliberately conservative on *new* licence families and
liberal on *already common* open licences that the current table drops.
It is still a contract change and stays unapplied until adoption.

---

## 4. Proposed G-02 — split licence and freedom facets

**Gap:** a single `license_spdx` (§2.4) will display "GPL engine +
non-free original assets" as one open-source game. That is the failure mode
the provenance story exists to prevent.

**Proposed fields** (mandatory facets on first-class catalogue items; names
are candidates):

| Field | Meaning |
|---|---|
| `license_code` | SPDX id of the runnable / source-code licence |
| `license_media` | SPDX id (or explicit `unlicensed` / `non-free` / `mixed`) of art and audio |
| `license_font` | SPDX id or `not-applicable`; OFL and similar live here, not under media |
| `data_freedom` | `open` / `free` / `swappable` / `commercial` — can game data be replaced or redistributed? |
| `name_risk_note` | Free-text residual risk: third-party marks, confusing titles, "fan" branding |

**Proposed display rule:** a public "open-source game" badge or filter may
be applied only when *code and media* both meet the whitelist and
`data_freedom` is `open` or `free`. Otherwise the item may still be listed,
but the facets must be shown separately. Two external reference points
should both be expressible: osgameclones-style `content` notes, and
Libregamewiki's stricter "media must also be free" policy.

Schema, OpenAPI, MCP tool schemas, attribution export (§19), the
compatibility API (§16) and the admission policy must be updated together.
Current 40-table / 59-endpoint / 7-tool counts will change; the adopting
batch updates the checkers rather than relaxing them.

---

## 5. Proposed G-01 — engine add-on as a first-class type

**Gap:** v6.1 has only `games`, `assets`, `skills`. Engine add-ons are forced
into a Skill or a game.

**Proposed change:** add `addon` as a fourth `item_type` value, bound to an
`engine` identifier and an SPDX id (using the G-02 facets). The official
instance stores **metadata and provenance only** and **links out** to the
upstream official store or repository. No mirroring of third-party catalogues
or binaries (§11.1, §29.5 still hold). Unity, Unreal and RPG Maker remain
import / filter targets, not "open engines"; Defold is not labelled OSI-open
in this draft (its engine/editor licence is source-available / custom —
annotate, do not pretend).

Enums, PostgreSQL table set, endpoints, MCP tool schemas and the RV list are
updated in the adopting batch.

---

## 6. NOTICE history

The candidate publication-history and future-boundary wording is now present in
`NOTICE` for counsel review. The original working draft remains private as
`NOTICE_HISTORY_DRAFT.md` and is not published in Tier A. Including the candidate
wording does not make v6.2 or `OGB-DR-2026-11-29-01` effective and does not close
the counsel-review blocker.

---

## 7. What this release candidate does not do

- It does not amend the v6.1 file.
- It does not put `OGB-DR-2026-11-29-01` into force.
- It does not invent a legal or infringement contact, and it does not
  flip `contactLegalConfigured`.
- It does not implement a catalogue, compatibility query, sample pack,
  MCP integration, or any of the six later product phases.
- It is not counsel review. Counsel should review C-3, the NOTICE history,
  and the narrowing of "permanently open source" before adoption.

---

## 8. Adoption — conditions and what remains

This candidate became the operative v6.2 on 2026-12-05 (owner decision). Conditions
1–3 below were met in the adopting batch; condition 4 (the effective moment of the
publication boundary) remains intentionally deferred and is tracked separately.

1. The owner explicitly adopted it as v6.2. ✅ (2026-12-05)
2. The Chinese specification was revised, dated and versioned; validators and
   regression tests were updated in the same batch. ✅ (`OpenGameBase技术规格书_v6.2_公开版.md`)
3. README, NOTICE and the English guide are updated to match. ✅ (this batch)
4. The effective moment of `OGB-DR-2026-11-29-01`, if still intended, is
   stated again in that decision record. **⏳ deferred** — the publication
   boundary is adopted but **not yet in force**; the repository stays private.

---

## 9. 中文摘要

本文现为 **v6.2 采纳记录**：候选文本已于 2026-12-05 经 owner 决策采纳为正式
v6.2，`OpenGameBase技术规格书_v6.2_公开版.md`（中文）是唯一事实来源，v6.1 正文已被 v6.2 取代。
决策 `OGB-DR-2026-11-29-01`（只公开契约）仍是「已采纳、尚未生效」的**发布边界**；
它与阅读须知 10、阅读须知 11 / README「参考实现永久开源」、§20/§22 自托管、
§22.4 fork 规则的冲突，已在 v6.2 正文（阅读须知 10/11）收口，不再说「承诺没变」。

v6.2 对 C-1 至 C-4 的处理已写入正文；G-07（许可白名单扩容）、G-02（五许可分面）、
G-01（addon 一等类型）已随采纳批次落地为正文与代码/校验器同步。NOTICE 候选历史
措辞已写入 `NOTICE` 供律师复核；原始工作稿 `NOTICE_HISTORY_DRAFT.md` 仍为私有文件，
不进入 Tier A。**采纳 v6.2 是规格书权威变更，不令公开仓生效，也不关闭律师复核这一
pre-publication blocker（见 `NOTICE` 与 `RELEASE_SCOPE_ERRATUM.md`）。**

---

## Appendix D — proposed §1.2 pin update and RV-6.1…6.5 (2026-11-30)

| Field | Value |
|---|---|
| Status | **DRAFT — PENDING OWNER ADOPTION — NOT IN FORCE** |
| Authority | v6.1 remains the single source of truth. This appendix does **not** amend `OpenGameBase技术规格书_v6.1_校验修订版.md`. |
| Related register | [`SPEC_GAP_REGISTER.md`](SPEC_GAP_REGISTER.md) items **G-21** and **G-22** (`PROPOSED / NOT APPLIED`) |

> Validators and implementers must continue to treat v6.1 as in force. Adding this
> appendix must not be read as an adoption of v6.2, as a silent §1.2 edit, or as a
> requirement to downgrade the current reference implementation.

### D.1 Proposed §1.2 pin update (G-21)

**v6.1 today (unchanged):** Next.js 14.2.x (App Router); TypeScript 5.5+; Pydantic 2.9.x;
FastAPI 0.115.x; Meilisearch 1.10.

**Observed in the private reference implementation on 2026-11-30 (not a specification
claim):** Next.js ^15.1.0, React ^19.0.0, TypeScript ^5.7.0, Pydantic lock 2.14.4,
FastAPI lock 0.165.0, Meilisearch image `getmeili/meilisearch:v1.12`.

**Proposed v6.2 action, only if adopted in a dated batch:** update the §1.2 table to the
then-current, actually tested pins; update any checker that currently expects the v6.1
pins in the same batch; record the change in the revision log. Until that batch, the
implementation may stay on the newer pins, and the specification body stays on the v6.1
pins, with the drift visible in the gap register.

### D.2 Proposed RV-6.1…6.5 definitions (G-22)

**v6.1 today (unchanged):** chapter 6 defines the error-code table and exception policy
but has no `### RV` list. Chapter 15 Phase 0 item P0-4 uses `RV-6.1…6.5` as acceptance
criteria, so `tools/verify_spec.py` / `verify_report.json` report `RV-6.1` as referenced
without a definition line.

**Proposed v6.2 wording to add at the end of chapter 6, only if adopted:**

- **RV-6.1** The authoritative §6.2 table, the generated API error-code artifacts, and
  the frontend dispatch table have the same symbols and the same count; a missing or
  extra symbol fails the check.
- **RV-6.2** Every API error response uses a §6.2 symbol. An unmapped exception becomes
  a documented 5xx symbol, never a 200 or a bare stack trace to the client.
- **RV-6.3** The structured application log (structlog or its successor) binds a request
  id and the error-code symbol on every error line used for support.
- **RV-6.4** If an error sink (for example Sentry) is configured, 5xx events carry the
  same §6.2 symbol and do not include secrets or unnecessary personal data.
- **RV-6.5** A chapter 12 runbook path can take one sample 5xx from the error symbol
  through the log (and the sink, if configured) back to the corresponding §6.2 row.

Until adoption, do not treat the five bullets above as in-force acceptance tests, and do
not silence the current "referenced but undefined" report by relaxing the checker.


---

## Appendix E — proposed hosted-service, Agent-access and cost-boundary revision (2026-12-05)

| Field | Value |
|---|---|
| Status | **DRAFT — PENDING OWNER ADOPTION — NOT IN FORCE** |
| Registered gaps | G-36 / G-37 / G-38 / G-39, initially `PROPOSED / NOT APPLIED`; any private L2 reference implementation must be registered separately and must not be described as a deployed service |
| Authority | v6.1 remains the single source of truth. This appendix does not amend v6.1 reading notes 8 or 10, §17, §18.9 or §21.7 |
| Inputs | Owner direction on 2026-12-05 and two internal service-model studies preserved under `internal/research-input/service-model-2026-12-05/` |

### E.1 Open material and hosted computation are different promises

Published specifications, schemas, documentation and other material explicitly released under
an open licence remain usable under that licence. A hosted service is a separate, metered
operational activity. The proposed free baseline is ordinary public reading plus a limited
number of verification operations subject to published quotas, resource budgets and available
authorized entries. It is **not** a promise of unlimited sandbox compute, bulk export, a complete
private corpus, unrestricted crawling, or every future feature at no charge.

Higher-volume API access, team policy controls, private verification capacity, compliance exports
and support may be defined as future commercial capabilities only through an adopted, dated
revision and published terms. No checkout, price, billing integration or commercial availability
is created by this draft. Paid ranking, paid trust badges, paid review outcomes and sale of
unauthorized samples remain prohibited. Trust level must come from evidence, not payment.

### E.2 Abuse resistance is not a ban on copying

The proposed note-10 replacement distinguishes two things:

1. no obfuscation, scraper traps or hidden interfaces in published open artifacts; and
2. proportional protection of hosted resources against anonymous bulk harvesting, bypassed
   authorization, request floods, oversized jobs and compute-exhaustion attacks.

Rate limits must run before database, sandbox and other expensive work. Proxy headers are trusted
only from configured proxy networks. Costly route classes carry explicit weights; concurrency,
daily budgets and circuit breakers fail closed. Unavailable quota storage must not silently turn
into unlimited access. Exact defensive thresholds remain operational configuration; public docs
state the existence, purpose, scope, retry semantics and appeal/review channel rather than evasion
recipes. `robots.txt` is never represented as access control.

### E.3 Agent authorization and durable, revocable links

An Agent acts for its human or organizational controller; it does not become an independent user
or acquire publication rights. Before an Agent key is issued, the controller must confirm authority,
accept a versioned access agreement and disclaimer, choose least-privilege scopes, and receive the
revocation and data-handling paths. Service-update messages are a separate, optional opt-in and
can be withdrawn without losing core access. Security, revocation and task-response messages are
not marketing consent.

A revocable Agent Passport may bind an API identity to an Ed25519 public key. Requests use a
versioned, domain-separated canonical form containing method, path, timestamp, nonce and body
SHA-256. Servers enforce clock skew and one-time nonces, store only public keys and agreement
receipts, and support rotation and revocation. This pseudonymous key identity is not KYC, proof of
authorship, licence clearance or permission to publish. MCP remains at seven frozen tools; linkage
uses disclosed request metadata and receipts rather than an eighth tool or hidden caller field.

Durable linkage is based on artifacts that can be independently recomputed: public key, content
digest, signed event and timestamp. Offline copies, private forks and clients that emit no receipt
remain unobservable. No hidden beacon, undisclosed fingerprint, forced always-on channel or
claim of global adoption tracking is permitted.

### E.4 Verified two-way callbacks

A callback URL is inactive until its controller completes a cryptographic activation challenge.
Every connection and redirect revalidates DNS and resolved addresses; loopback, private,
link-local, multicast and other non-public destinations are rejected. Delivery signatures include
an event id, timestamp, nonce and body digest. Receivers use constant-time comparison, bounded
clock skew and one-time replay storage. Rotation, revocation, bounded retries, timeouts and
redaction are mandatory. URL control proves callback control only, not ownership of a submitted
resource. Delivery is not represented as implemented until the complete chain passes adversarial
tests.

### E.5 Adoption artifacts and retention without lock-in

A future adopted CLI should write a portable lockfile containing exact resource ids, versions,
licence facets, hashes and verification receipts. CI can reverify those records offline. Structured
`nextActions` may report `upgrade_available`, `license_conflict`, `stamp_stale` and
`missing_dependency` within the current task; they are not advertisements or forced reconnection.
Lockfiles, archives and receipts remain exportable and no client is required to maintain a long
connection. Proposed commands and lockfile fields require their own implementation contract and
tests before being shown as available.

### E.6 Public-service admission gate

A public verification service must not launch merely because its endpoints respond. It requires:

- authorized, reviewed public entries; discovery candidates and private evidence never leak into
  public responses;
- a stable read-only contract, measured cold-start recall for the announced vertical slice, and
  explicit empty-result semantics;
- versioned access terms, a real deliverable legal/contact route, required counsel review and
  published privacy/retention notices;
- early abuse/cost controls, signed and revocable Agent access, tested callback security, audit
  records and incident/revocation procedures;
- a complete runtime acceptance run and honest public status.

Until those conditions hold, public pages may offer only documentation, the empty approved catalog,
and a copyable instruction that tells an Agent to inspect current status and stop if service is
unavailable. They must not show private installation paths, internal corpus details or fictitious
hosted commands.

### E.7 中文摘要

公开开源材料与托管计算是两种承诺。拟议基础免费范围是普通公开读取加有限验证额度，不承诺
无限算力、批量导出、私有样本全集或未来功能全部免费；更高需求与未来商业能力必须另经正式
修订与公开条款，不实现结账，不出售排名、信任或审核结果。反滥用保护针对匿名批量搬运、
绕过授权和算力耗尽，不针对公开材料的合法复制。限流先于数据库与沙箱，代理头仅信任配置网段，
预算存储故障不得变成无限放行。

Agent 由其人类或组织控制者负责。发 key 前需确认控制权、接受版本化协议与免责声明、选择最小
权限；服务更新通知独立 opt-in／opt-out。Agent Passport 以 Ed25519 公钥、域名分隔请求签名、
时间戳和 nonce 建立可撤销假名身份，不是 KYC、作者证明或上架授权。持续链接落在公钥、摘要、
签名事件和时间戳上，不使用隐蔽追踪。回调须先完成所有权挑战，每次连接与重定向防 SSRF，
并具备签名、防重放、轮换、撤销和 bounded retry。

公开服务上线还需真实授权公开条目、稳定只读契约、法律与隐私阻断关闭、完整运行时验收。
未满足前，公开页只提供文档、空的已批准目录与会让 Agent 检查状态并在不可用时停止的复制指令。
