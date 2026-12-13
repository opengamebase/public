<div align="center">

<img src="docs/assets/ogb-mark.svg" width="76" height="76" alt="OpenGameBase mark" />

# OpenGameBase

**The Infrastructure for Open Game Development.**

A planned, specification-first catalog for games, art assets, and agent-ready Skills — intended to be author-submitted, license-checked, content-addressed, and signed. There are no verified public entries yet.

[![Spec v6.3](https://img.shields.io/badge/spec-v6.3-0B6E4F?style=flat-square)](OpenGameBase%E6%8A%80%E6%9C%AF%E8%A7%84%E6%A0%BC%E4%B9%A6_v6.3_%E5%85%AC%E5%BC%80%E7%89%88.md)
[![Status: pre-alpha](https://img.shields.io/badge/status-pre--alpha-9A6512?style=flat-square)](#status--roadmap)
[![Contract 8/8 aligned](https://img.shields.io/badge/contract-8%2F8%20aligned-0B6E4F?style=flat-square)](tools/alignment_report.json)
[![Code: MIT](https://img.shields.io/badge/code-MIT-blue?style=flat-square)](LICENSE)
[![Docs: CC BY-SA 4.0](https://img.shields.io/badge/docs-CC%20BY--SA%204.0-blue?style=flat-square)](docs/LICENSE-DOCS)

**[English](README.md)** · [简体中文](README.zh-CN.md) · [Website](https://opengamebase.com/)

</div>

---

> **Status, plainly:** OpenGameBase is **pre-alpha**. The specification is complete and the codebase is statically aligned to it, but the full service has **not** been started end-to-end on real infrastructure. There is no hosted catalog, no public API, no beta and no live catalog service. The public catalog size is **0**: there are no verified, author-authorized public entries yet, and discovery candidates are not listed. There is no public MCP service; the seven frozen tools have a real, locally tested stdio implementation, not a hosted endpoint. The public site at **[opengamebase.com](https://opengamebase.com/)** is a static introduction with an honest empty evidence surface, not a running catalog. Interface prototypes live under [`internal/web/`](internal/web/) and are **not** published on the website. Local tool availability and test evidence are scoped explicitly; neither is a public-service availability claim. See [Status & roadmap](#status--roadmap).

OpenGameBase is **open at the core and engineered to a commercial standard**: one public specification, machine-checked contracts, portable data and open licenses. It is built so studios, tool authors, researchers and future operators can adopt, fork or self-host it without asking permission — and without lock-in.

**Start here:** review the [machine-readable contract entry point](machine/contract-manifest.json) and verify its hashes, run the [offline checks](#what-you-can-do-today), then follow the [specification-first contribution path](CONTRIBUTING.md). For the exact boundary between static evidence and runtime readiness, read [Engineering status](docs/ENGINEERING_STATUS.md).

## Why this exists

Game development runs on other people's work, but the ecosystem has a **trust problem, not a scarcity problem**:

- **Licenses hide in the fine print.** A missing `LICENSE` or an ambiguous "free for learning" note turns downstream reuse into a legal guess.
- **Files change silently.** Without a content hash bound to the download URL, yesterday's verified artifact and today's artifact are not the same object — and nobody can tell after the fact.
- **Agents have no reliable signal.** Scraped HTML and self-reported test results give an AI agent no trustworthy way to distinguish a safe artifact from a trap.

Most catalogs optimise for volume. OpenGameBase optimises for **what you can prove**. Provenance is a property of the file — a signed, offline-verifiable record — not a promise from a platform.

## What the specification defines

Every capability below is defined in [specification v6.3](OpenGameBase%E6%8A%80%E6%9C%AF%E8%A7%84%E6%A0%BC%E4%B9%A6_v6.3_%E5%85%AC%E5%BC%80%E7%89%88.md) **before** it is implemented. That document is the single source of truth.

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
| Database schema | v6.1: 40 PG tables + 1 partition; plus 1 registered L2 extension `source_probes` (pending v6.2) | 40 + 1 + 1 registered | **aligned** (spec 40, migrations 41, unregistered extra 0) |
| Enum parity | 23 `CREATE TYPE` | 23 migrations / 23 Python | **23/23/23** · 8/8 ORM assertions |
| Third-party audit regressions | — | — | **12/12** locked |
| Unit tests | — | — | whatever `python -m pytest tests/unit` actually reports (unittest + pytest style, including `test_policy_v61.py`) |

The eight-section result must be taken from a real `python tools/check_alignment.py --strict` run (a registered L2 table extension does not rewrite the specification as 41 tables). **Read this precisely:** this is a *static contract result*. It does not start Docker / PostgreSQL / Redis / Meilisearch or prove the complete service end-to-end. The current engineering environment has some backend dependencies and a verified local MCP stdio path, but the full service has not passed runtime acceptance; static alignment does not mean it boots or is hosted.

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
- **Machine-checked diffs.** `tools/check_alignment.py` compares spec and implementation across eight independent sections in strict mode.
- **No false green.** A validator that parses nothing, or runs without its dependencies, must fail explicitly. Two such false-green defects have already been found and fixed — this is a written project rule, not a slogan.
- **No fake data.** Signed URLs come from real S3 presigning; missing configuration raises `STORAGE_ERROR`. The ETL returns `0` for an empty source table and never writes placeholder metrics.
- **History is preserved.** Older audit reports are kept verbatim with a status note, so stale numbers are never mistaken for the current state.
- **Every batch is independently verifiable.** Specification corrections and validator corrections are committed separately, never by loosening a check to erase a diff.

Full detail, commands and known limitations: **[Engineering status](docs/ENGINEERING_STATUS.md)** (maintained in Chinese).

## Open by design

| Design constraint | Where it is defined |
|---|---|
| One public specification is the single source of truth; eight independent contract diffs are machine-checked in strict mode | v6.3, `tools/check_alignment.py` |
| MIT for code, CC BY-SA 4.0 for documentation; no obfuscation, anti-scraping or hidden interfaces | `LICENSE`, `docs/LICENSE-DOCS` |
| Fork, mirror and self-host are first-class; signed `ogb-archive` export, `ogbctl` CLI and mirror semantics are in the contract | §20, §22 |
| No vendor lock-in: a versioned, signed export keeps the catalog and any derived instance portable | §20, §22 |
| Within the scope of v6.2: no checkout, billing or recurring-charge implementation, no paid placement or sponsored ranking, no paywall on core access; limits apply only to abuse quotas and sandbox compute | §1 note 8, §17.6, §18.9, §21.7 |
| The published specification, reference implementation and open content stay **permanently open source** under MIT / CC BY-SA 4.0 — forkable, self-hostable and exportable regardless of any future service | §1 note 11, `LICENSE`, `docs/LICENSE-DOCS` |
| No promotion of unimplemented capabilities — publish status instead of promises | §17.6, V3-21 |

> **Scope note.** The constraints above describe **specification v6.2**. They are engineering scope, not a declaration of the project's long-term direction, and equally not a "never commercial" promise. Any change belongs in a formal, public specification revision. What v6.2 does commit to is the open core: the published specification and open content stay permanently open source.

> **Publication scope (adopted; carried out 2026-12-13).** On 2026-11-29 the owner recorded decision `OGB-DR-2026-11-29-01`: a contracts-first publication boundary for the official repository. That decision was carried out on 2026-12-13 by publishing the generated Tier A snapshot as `opengamebase/public`; the reserve repository `opengamebase/opengamebase` stays private. It would narrow what the official public repository contains. The conflict between that decision and the prior v6.1 reading notes was resolved by adopting v6.2 on 2026-12-05 (see reading notes 10–11 of the v6.2 body); the specification is now v6.3 (adopted 2026-12-07). The reserve repository stays private, and we do not describe the decision as having been in force before 2026-12-13. See [`docs/RELEASE_SCOPE_ERRATUM.md`](docs/RELEASE_SCOPE_ERRATUM.md) and [`docs/SPEC_V6.2_DRAFT.md`](docs/SPEC_V6.2_DRAFT.md) (now the adoption record).

## Status & roadmap

| Phase | State | What it means |
|---|---|---|
| Specification v6.3 | **Complete** | 29 chapters, 13 appendices, 158 regression verification points |
| Static contract alignment | Take the committed `tools/alignment_report.json` from a full `--strict` run | 8 strict sections, 12/12 audit regressions; unit-test totals come only from the current complete run, with unmet target gates left failing |
| Runtime bring-up | **In progress** | The seven MCP tools have a real SDK 2.3 stdio smoke test; local CLI 6.1.0, Skill packaging and signed `ogb-archive v1` are implemented. The complete Docker / API / PostgreSQL / Redis / Meilisearch / live-ETL path is not accepted end-to-end. |
| Hosted catalog & public beta | **Planned** | Open submissions, review queue, public MCP endpoint, operator docs |
| Remaining acceptance | **Planned** | Item-by-item acceptance of the 214 historical audit checks, and the remaining 18 L2 analytics routes. Contract CI workflows (R2) and dependency lockfiles (R3) are already in the repository. |

The repository is currently pre-alpha while contracts stabilise. The public site is a **static introduction only** — the public catalog size is 0 and no runtime is hosted. Decision `OGB-DR-2026-11-29-01` (contracts-only publication) was carried out on 2026-12-13 through `opengamebase/public`; see [`docs/RELEASE_SCOPE_ERRATUM.md`](docs/RELEASE_SCOPE_ERRATUM.md). See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the specification-first change process and [`SECURITY.md`](SECURITY.md) for vulnerability reporting.

## What you can do today

There is no hosted service for external use. The local reference implementation, machine-readable contracts and offline validators are available to inspect. With Python 3.12+ and `uv` installed, the following quickstart runs entirely from this checkout. It installs editable local packages, checks the local catalog, writes a stdio MCP JSON configuration, installs the bundled Skill and exercises the seven tools with the official MCP client. It does not upload a private catalog, evidence, credentials or keys:

```bash
uv pip install --python .venv -e ./packages/shared_schemas -e ./apps/cli -e ./apps/mcp
uv run --python .venv python apps/cli/ogbctl.py doctor
uv run --python .venv python apps/cli/ogbctl.py mcp-config --client generic --out ./ogb-mcp.json
uv run --python .venv python apps/cli/ogbctl.py skill install ./skills/opengamebase --into ./.agents/skills
uv run --python .venv python scripts/smoke_mcp_stdio.py
```

The default `docs/catalog.json` is an empty public-format catalog, not an imported private trust list. Review `ogb-mcp.json` before importing it into an MCP client. `ogbctl` also provides `archive keygen/export/verify/import`, `skill validate/test/install` and loopback-only `selfhost init/up/down/doctor`; Skill execution requires an explicit offline Docker command, and the full self-hosted stack has not been accepted. Packages are installed from this checkout, not represented as published PyPI releases.

The offline contract checks remain available independently:

```bash
python tools/verify_spec.py                       # specification structure
python tools/verify_imports.py                     # internal import graph
python scripts/check_error_codes.py                # 78/78 ALL ALIGNED
python scripts/check_enums.py                      # 25/25/25 parity
python scripts/check_upstream_repos.py             # OK
python -m pytest tests/unit -q --timeout=60        # current unit-test total comes from the actual run
python tools/check_alignment.py --strict           # full static alignment gate
python tools/check_alignment.py --section=schema --strict
python scripts/check_site_ui.py                    # bilingual UI checks
python scripts/build_site.py --check               # Pages copies are current
```

`verify_imports.py` PASS only proves internal symbols resolve; it is not a runtime claim. See [Engineering status](docs/ENGINEERING_STATUS.md) for the full picture.

To preview the generated public static site locally, run `npm run dev` and open `http://127.0.0.1:7101/`. The zero-dependency preview checks that `docs/` is current first and serves its HTML byte-for-byte, with no-store and local-environment response headers. It does not inject a visible local banner, rewrite the title or deploy anything; the page is deliberately the same final surface intended for later publication. Use `npm run dev -- --host 127.0.0.1 --port 7101` to override the defaults.

## Product UI prototype

The marketing page is one surface of a larger product shell. Sign-in, a developer console, submission management and provenance receipts are designed as **one system**, following specification §26.4 and the `/users/me/submissions` contract.

> **Prototype, not a service.** These inner pages are static, zero-dependency interface prototypes. **No authentication service, database or catalog is connected.** No account is created, no submission is stored and no form is sent. Every record, hash, signature and number is explicitly labelled **sample data**. Specification §4 defines GitHub OAuth as the only sign-in path; the email/password interface beside it is a UI placeholder, not a second authentication contract.

| Page | What it shows | Contract basis |
|---|---|---|
| [Sign in](internal/web/login.html) · [Create account](internal/web/signup.html) (local prototypes; not on the public website) | GitHub OAuth primary path + email/password placeholder | §4 |
| [Console](internal/web/console.html) (local prototype; not on the public website) | Six developer-panel blocks | §26.4 |
| [My submissions](internal/web/products.html) (local prototype; not on the public website) | Status filters, search, empty / loading / error states | `/users/me/submissions`, §26.5 |
| [Submission detail](internal/web/product.html) (local prototype; not on the public website) | Status timeline, per-gate pass / fail, sample provenance receipt | §19, §21, §26.4 |
| [New submission](internal/web/submit.html) · [Account](internal/web/profile.html) (local prototypes; not on the public website) | Three-type submission form, profile, API keys, session rules | §12.2, §4, §22 |

Shared design system: `site/assets/app.css` / `app.js` — bilingual (EN primary, 中文 switch), `?lang=zh` and localStorage, responsive, no external dependencies. `python scripts/check_site_ui.py` verifies i18n parity, prototype disclosures and links; `python scripts/build_site.py` regenerates every Pages copy under `docs/`.

## Documentation

| Document | Purpose |
|---|---|
| [Specification v6.3](OpenGameBase%E6%8A%80%E6%9C%AF%E8%A7%84%E6%A0%BC%E4%B9%A6_v6.3_%E5%85%AC%E5%BC%80%E7%89%88.md) | **Single source of truth** — 29 chapters, 13 appendices |
| [Engineering status](docs/ENGINEERING_STATUS.md) | Validation commands, alignment detail, known limitations |
| [Batches 3-B → 5 report](docs/批次3-B至5完成报告.md) | Latest completion report and honest limitations |
| [Third-party audit cross-study](docs/第三方审计对照研究.md) | 12 P0 findings, 6 corrections, spec errata |
| [v6.1 alignment plan](docs/v6.1对齐实施方案.md) | Batch roadmap and acceptance criteria |
| [Landing page](site/index.html) | Bilingual marketing page (EN primary / 中文 switch), zero external dependencies |
| [Product UI prototype](internal/web/console.html) (local only; not on the public website) | Sign-in, console, submissions, detail and settings — **interface prototypes only** |
| [Pages-ready copies](docs/) | All site HTML + shared assets, generated byte-for-byte by `python scripts/build_site.py`; enables GitHub Pages via `main` / `docs`. **Pages is not enabled yet** |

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
> **Open-source commitment (current v6.3):** the published specification
> and open content stay permanently open source. Decision
> `OGB-DR-2026-11-29-01` (contracts-first publication) was carried out on 2026-12-13 through `opengamebase/public`;
> see `docs/RELEASE_SCOPE_ERRATUM.md` and the v6.2 adoption record
> `docs/SPEC_V6.2_DRAFT.md`. Statements about v6.2 scope
> are not a long-term direction pledge either way.

## Contributing

OpenGameBase is pre-alpha and the specification is the source of truth: a behavior change is a specification change first. Read [`CONTRIBUTING.md`](CONTRIBUTING.md) for the contract rules and the exact local checks, and report security issues privately per [`SECURITY.md`](SECURITY.md). The alignment report and the published engineering status are the right place to start — and to hold the project to its own claims.

## License

- **Code** (`apps/`, `packages/`, `scripts/`, `tools/`, `site/`): [MIT](LICENSE)
- **Documentation, specification, project copy and logo**: [CC BY-SA 4.0](docs/LICENSE-DOCS); name and logo are additionally subject to the fork-renaming rules in §22.4.
- **User-submitted content**: each artifact keeps its own LICENSE; export must carry attribution.

---

<div align="center">

**English (canonical)** · [简体中文](README.zh-CN.md)

*The Infrastructure for Open Game Development — an open, portable foundation built in the open.*

</div>
