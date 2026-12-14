<div align="center">

# OpenGameBase

**The Infrastructure for Open Game Development.**

A planned, specification-first catalog for games, art assets, and agent-ready Skills — intended to be author-submitted, license-checked, content-addressed, and signed. The public catalog contains 4 entries; all four are project-owned, author-authorized and verified.

[![Spec v6.4](https://img.shields.io/badge/spec-v6.4-0B6E4F?style=flat-square)](OpenGameBase%E6%8A%80%E6%9C%AF%E8%A7%84%E6%A0%BC%E4%B9%A6_v6.4_%E5%85%AC%E5%BC%80%E7%89%88.md)
[![Status: pre-alpha](https://img.shields.io/badge/status-pre--alpha-9A6512?style=flat-square)](#status--roadmap)
[![Contract 8/8 aligned](https://img.shields.io/badge/contract-8%2F8%20aligned-0B6E4F?style=flat-square)](tools/alignment_report.json)
[![Code: MIT](https://img.shields.io/badge/code-MIT-blue?style=flat-square)](LICENSE)
[![Docs: CC BY-SA 4.0](https://img.shields.io/badge/docs-CC%20BY--SA%204.0-blue?style=flat-square)](docs/LICENSE-DOCS)

**[English](README.md)** · [简体中文](README.zh-CN.md) · [Website](https://opengamebase.com/)

</div>

---

> **Status, plainly:** OpenGameBase is **pre-alpha**. The specification is complete and the codebase is statically aligned to it, but the full service has **not** been started end-to-end on real infrastructure. There is no hosted catalog, no public API, no beta and no live catalog service. The public catalog size is **4**: the four entries are project-owned, author-authorized and verified, and discovery candidates are not listed. There is no public MCP service; the seven frozen tools have a real, locally tested stdio implementation, not a hosted endpoint. The public site at **[opengamebase.com](https://opengamebase.com/)** is a static introduction with an honest evidence surface, not a running catalog. Local tool availability and test evidence are scoped explicitly; neither is a public-service availability claim. See [Status & roadmap](#status--roadmap).

OpenGameBase is **open at the core and engineered to a commercial standard**: one public specification, machine-checked contracts, portable data and open licenses. It is built so studios, tool authors, researchers and future operators can adopt, fork or self-host it without asking permission — and without lock-in.

**Start here:** review the [machine-readable contract entry point](machine/contract-manifest.json) and verify its hashes, run the [offline checks](#what-you-can-do-today), then follow the [specification-first contribution path](CONTRIBUTING.md). For the exact boundary between static evidence and runtime readiness, read [Engineering status](docs/ENGINEERING_STATUS.md).

## Why this exists

Game development runs on other people's work, but the ecosystem has a **trust problem, not a scarcity problem**:

- **Licenses hide in the fine print.** A missing `LICENSE` or an ambiguous "free for learning" note turns downstream reuse into a legal guess.
- **Files change silently.** Without a content hash bound to the download URL, yesterday's verified artifact and today's artifact are not the same object — and nobody can tell after the fact.
- **Agents have no reliable signal.** Scraped HTML and self-reported test results give an AI agent no trustworthy way to distinguish a safe artifact from a trap.

Most catalogs optimise for volume. OpenGameBase optimises for **what you can prove**. Provenance is a property of the file — a signed, offline-verifiable record — not a promise from a platform.

## What the specification defines

Every capability below is defined in [specification v6.4](OpenGameBase%E6%8A%80%E6%9C%AF%E8%A7%84%E6%A0%BC%E4%B9%A6_v6.4_%E5%85%AC%E5%BC%80%E7%89%88.md) **before** it is implemented. That document is the single source of truth.

| Capability | What the contract guarantees | Reference |
|---|---|---|
| **One catalog, three entry types** | Games with source, art assets and agent-ready Skills share one projection, index and provenance model | §16, §3.2 |
| **License-clear by construction** | An SPDX whitelist enforced at submission; `NC` / `ND`, SSPL, Commons Clause and missing `LICENSE` are rejected | §12.2 |
| **Provenance as a file format** | Signed authorship statements, SHA-256 content hashes and external RFC 3161 timestamps bound to the artifact | §19, §21 |
| **Tested, not self-reported** | Skills run in a network-off, read-only, non-root sandbox; the server re-runs tests; a missing test command never passes quietly | §8, RV-8.4 |
| **An API agents can trust** | 7 stateless MCP tools with typed JSON Schemas and explicit failure semantics (errors never masquerade as empty success) | §7 |
| **Portable by design** | Signed `ogb-archive v1` export, `ogbctl`, self-hosting and `instanceRole=mirror` are first-class | §20, §22 |
| **Read-only analytics** | The analytical store is separate, read-only and admin-gated; business routes never write back into it | §27, RV-27.11 |

## By the numbers

These are machine-verified contract counts, not marketing estimates. They come from the read-only validators in `tools/` and `scripts/`.

| Contract | Specification | Code | Result |
|---|---|---|---|
| Error codes (§6.2) | 78 | 78 | **Exact match**, zero drift · 134 in-bounds references |
| REST endpoints (§3.2) | 59 | 59 | **59/59**, missing 0 / extra 0 |
| MCP tools (§7.1) | 7 | 7 | **7/7**, all with input/output schemas |
| Protocol assertions (§7.0) | — | — | **17/17** · MCP `2026-07-28` |
| Analytics boundary | — | — | **9/9** · zero L1 violations |
| Database schema | v6.4: 40 PG tables + the first-class `addons` table (41 listed), 1 partition; plus 2 registered L2 extensions `source_probes`, `agent_grants` | 41 listed + 2 registered L2 | **aligned** (spec 41, migrations 43, unregistered extra 0) |
| Enum parity | 25 PG enum names | 25 Python `StrEnum` classes | **25/25** · 36 mapped columns · 10/10 ORM checks |
| Third-party audit regressions | — | — | **12/12** locked |
| Contract-layer checks | — | — | `python tools/verify_spec.py` and `python scripts/check_agent_layer.py --snapshot` report from the actual run |

The eight-section result is recorded in the committed `tools/alignment_report.json`; the strict run itself lives in the engineering mother copy (registered L2 extensions are counted separately and are not unregistered extra tables). **Read this precisely:** this is a *static contract result*. It does not start Docker / PostgreSQL / Redis / Meilisearch or prove the complete service end-to-end. The current engineering environment has some backend dependencies and a verified local MCP stdio path, but the full service has not passed runtime acceptance; static alignment does not mean it boots or is hosted.

## Architecture

```mermaid
flowchart LR
    A[Author submission] --> B[SPDX license gate]
    B --> C[Network-off sandbox]
    C --> D[Signed provenance]
    D --> E[(PostgreSQL catalog)]
    E --> F[REST / Web]
    E --> G[Meilisearch]
    E --> H[MCP · 7 tools]
    E --> I[S3-compatible storage]
    E -. events .-> J[Event bus]
    J --> K[ETL]
    K --> L[(DuckDB · read-only · admin only)]
```

Submission is gated, verified and signed before publication. The analytical path is deliberately separate and read-only, in line with RV-27.11.

## Engineered like a product, verified like a contract

A commercial-grade project should be able to show its work. This one does:

- **One authoritative specification.** Code that disagrees with it is changed, not excused.
- **Machine-checked diffs.** The committed `tools/alignment_report.json` records eight independent sections compared in strict mode; the comparison tool lives in the engineering mother copy.
- **No false green.** A validator that parses nothing, or runs without its dependencies, must fail explicitly. Two such false-green defects have already been found and fixed — this is a written project rule, not a slogan.
- **No fake data.** Signed URLs come from real S3 presigning; missing configuration raises `STORAGE_ERROR`. The ETL returns `0` for an empty source table and never writes placeholder metrics.
- **History is preserved.** Older audit reports are kept verbatim with a status note, so stale numbers are never mistaken for the current state.
- **Every batch is independently verifiable.** Specification corrections and validator corrections are committed separately, never by loosening a check to erase a diff.

Full detail, commands and known limitations: **[Engineering status](docs/ENGINEERING_STATUS.md)** (maintained in Chinese).

## Open by design

| Design constraint | Where it is defined |
|---|---|
| One public specification is the single source of truth; eight independent contract diffs are machine-checked in strict mode | v6.4, `tools/alignment_report.json` |
| MIT for code, CC BY-SA 4.0 for documentation; no obfuscation, anti-scraping or hidden interfaces | `LICENSE`, `docs/LICENSE-DOCS` |
| Fork, mirror and self-host are first-class; signed `ogb-archive` export, `ogbctl` CLI and mirror semantics are in the contract | §20, §22 |
| No vendor lock-in: a versioned, signed export keeps the catalog and any derived instance portable | §20, §22 |
| Within the scope of v6.4: no checkout, billing or recurring-charge implementation, no paid placement or sponsored ranking, no paywall on core access; limits apply only to abuse quotas and sandbox compute | §1 note 8, §17.6, §18.9, §21.7 |
| The specification, the reference implementation and open content stay **permanently open source** under MIT / CC BY-SA 4.0 — forkable, self-hostable and exportable regardless of any future service. The reference implementation is not part of this repository | §1 note 11, `LICENSE`, `docs/LICENSE-DOCS` |
| No promotion of unimplemented capabilities — publish status instead of promises | §17.6, V3-21 |

> **Scope note.** The constraints above describe **specification v6.4**. They are engineering scope, not a declaration of the project's long-term direction, and equally not a "never commercial" promise. Any change belongs in a formal, public specification revision. What v6.4 does commit to is the open core: the published specification and open content stay permanently open source.

> **Publication scope (adopted; carried out 2026-12-13).** On 2026-11-29 the owner recorded decision `OGB-DR-2026-11-29-01`: a contracts-first publication boundary. That decision was carried out on 2026-12-13 by publishing the generated Tier A snapshot as `opengamebase/public`; the engineering mother copy stays private. The conflict between that decision and the prior v6.1 reading notes was resolved by adopting v6.2 on 2026-12-05 (see reading notes 10–11 of the v6.2 body); the specification is now v6.4 (adopted 2026-12-13). We do not describe the decision as having been in force before 2026-12-13. See [`docs/RELEASE_SCOPE_ERRATUM.md`](docs/RELEASE_SCOPE_ERRATUM.md).

## Status & roadmap

| Phase | State | What it means |
|---|---|---|
| Specification v6.4 | **Complete** | 29 chapters, 13 appendices, 158 regression verification points |
| Static contract alignment | Take the committed `tools/alignment_report.json` from a full `--strict` run | 8 strict sections, 12/12 audit regressions; unit-test totals come only from the current complete run, with unmet target gates left failing |
| Runtime bring-up | **In progress** | The seven MCP tools have a real SDK 2.3 stdio smoke test; local CLI 6.1.0, Skill packaging and signed `ogb-archive v1` are implemented. The complete Docker / API / PostgreSQL / Redis / Meilisearch / live-ETL path is not accepted end-to-end. |
| Hosted catalog & public beta | **Planned** | Open submissions, review queue, public MCP endpoint, operator docs |
| Remaining acceptance | **Planned** | Item-by-item acceptance of the recorded audit checks and the remaining analytics routes. The contract-layer CI workflow in this repository runs `tools/verify_spec.py` and `scripts/check_agent_layer.py --snapshot`. |

The repository is currently pre-alpha while contracts stabilise. The public site is a **static introduction only** — the public catalog size is 4 and no runtime is hosted. Decision `OGB-DR-2026-11-29-01` (contracts-only publication) was carried out on 2026-12-13 through `opengamebase/public`; see [`docs/RELEASE_SCOPE_ERRATUM.md`](docs/RELEASE_SCOPE_ERRATUM.md). See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the specification-first change process and [`SECURITY.md`](SECURITY.md) for vulnerability reporting.

## What you can do today

There is no hosted service for external use. This repository carries the specification, the
machine-readable contract layer, the policy set and an installable offline verifier package.
With Python 3.12+, two checks run entirely from this checkout:

```bash
python tools/verify_spec.py                      # specification structure and regression points
python scripts/check_agent_layer.py --snapshot   # contract layer and snapshot integrity
```

Both are static contract checks. They do not start an API, a catalog, an account system or an
MCP server, and they are not evidence of a running service. See
[Engineering status](docs/ENGINEERING_STATUS.md) for the full picture.

## Documentation

| Document | Purpose |
|---|---|
| [Specification v6.4](OpenGameBase%E6%8A%80%E6%9C%AF%E8%A7%84%E6%A0%BC%E4%B9%A6_v6.4_%E5%85%AC%E5%BC%80%E7%89%88.md) | **Single source of truth** — 29 chapters, 13 appendices |
| [Engineering status](docs/ENGINEERING_STATUS.md) | Validation commands, alignment detail, known limitations |
| [Batches 3-B → 5 report](docs/批次3-B至5完成报告.md) | Latest completion report and honest limitations |
| [Third-party audit cross-study](docs/第三方审计对照研究.md) | 12 P0 findings, 6 corrections, spec errata |
| [v6.1 alignment plan](docs/v6.1对齐实施方案.md) | Batch roadmap and acceptance criteria |

## Language & the specification

English is the project's **primary outward and working language**. The site and the README
are bilingual (English by default, Chinese via `?lang=zh`), and issues, pull requests and
design discussions are conducted in English. The technical specification is currently
authoritative **in Chinese only**; a [non-normative English guide](docs/SPECIFICATION-en.md)
gives the chapter map, machine-verified contract numbers, terminology and status, and an
[English documentation index](docs/README.md) maps every document — including the
Chinese-only historical reports, which are preserved verbatim. A reviewed full English
translation is a separate batch that has **not started**; the Chinese original remains the
single source of truth for the contract.

## Legal & compliance

The project publishes a legal baseline **before** any service exists — disclaimers, a
jurisdictional map, an infringement notice and takedown process, privacy, terms, trademark and
content policies, and a scored risk register. These are engineering and operations documents,
**not legal advice**; counsel review in each target jurisdiction is an explicit pre-launch blocker
([`docs/LEGAL.md`](docs/LEGAL.md) §5).

| Document | Covers |
|---|---|
| [`docs/LEGAL.md`](docs/LEGAL.md) | Disclaimer, jurisdictional map, Go / No-Go blockers |
| [`docs/COPYRIGHT.md`](docs/COPYRIGHT.md) | **Report infringement / request removal or delisting** — DMCA, EU DSA, China notice-and-removal, counter-notice, repeat infringers |
| [`docs/PRIVACY.md`](docs/PRIVACY.md) | What is collected today (essentially nothing) and the future design |
| [`docs/TERMS.md`](docs/TERMS.md) | Terms for the repository and static site only |
| [`docs/TRADEMARK.md`](docs/TRADEMARK.md) | Name, logo, fork renaming, nominative use |
| [`docs/CONTENT_POLICY.md`](docs/CONTENT_POLICY.md) | Admission policy, SPDX gate, attribution |
| [`docs/RISK_ASSESSMENT.md`](docs/RISK_ASSESSMENT.md) | Risk register, residual risk and P0 blockers |

> **Disclaimer.** Pre-alpha, no live service. Everything is provided **AS IS** under MIT /
> CC BY-SA 4.0, without warranty of any kind. The specification defines a contract; it does not
> certify an implementation or availability. All figures shown are format examples. Nothing here
> is legal, financial or availability advice. **Rights holders:** report infringement or request
> removal via the [takedown issue form](.github/ISSUE_TEMPLATE/takedown.yml), or contact the
> repository owner through the [GitHub project profile](https://github.com/opengamebase) and
> state that the message is a legal notice. See [`docs/COPYRIGHT.md`](docs/COPYRIGHT.md).
> No mailbox address is published; a monitored legal mailbox and registered copyright agent
> remain open pre-launch blockers.
>
> **Open-source commitment (current v6.4):** the published specification
> and open content stay permanently open source. Decision
> `OGB-DR-2026-11-29-01` (contracts-first publication) was carried out on 2026-12-13 through `opengamebase/public`;
> see `docs/RELEASE_SCOPE_ERRATUM.md` and the v6.2 adoption record
> `docs/SPEC_V6.2_DRAFT.md`. Statements about v6.4 scope
> are not a long-term direction pledge either way.

## Contributing

OpenGameBase is pre-alpha and the specification is the source of truth: a behavior change is a specification change first. Read [`CONTRIBUTING.md`](CONTRIBUTING.md) for the contract rules and the exact local checks, and report security issues privately per [`SECURITY.md`](SECURITY.md). The alignment report and the published engineering status are the right place to start — and to hold the project to its own claims.

## License

- **Code** (`packages/`, `scripts/`, `tools/`): [MIT](LICENSE)
- **Documentation, specification, project copy and logo**: [CC BY-SA 4.0](docs/LICENSE-DOCS); name and logo are additionally subject to the fork-renaming rules in §22.4.
- **User-submitted content**: each artifact keeps its own LICENSE; export must carry attribution.

---

<div align="center">

**English (canonical)** · [简体中文](README.zh-CN.md)

*The Infrastructure for Open Game Development — an open, portable foundation built in the open.*

</div>
