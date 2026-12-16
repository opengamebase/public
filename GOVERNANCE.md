# Governance & Decision Process

> **Status:** this describes how the project actually works today. It does not create a foundation,
> a legal entity, a voting body or a membership programme — none of those exist.

## 1. Source of truth

`OpenGameBase技术规格书_v6.45_公开版.md` is the **single source of truth**. If code, UI copy, a
document or a report disagrees with it, the discrepancy is a defect to be fixed — not a reason to
quietly relax a validator. A behaviour change is a **specification change first**, followed by code,
tests, alignment evidence and documentation.

## 2. How a change is made

1. **Raise the discrepancy** with a command, a clause reference and a reproducible result.
2. **Classify it**: a specification erratum (a genuine mistake in the document), an
   implementation gap, or a validator defect. These are fixed **separately**, never by loosening a
   check to erase a diff.
3. **Spec erratum first**, if needed: a versioned, public correction with a clear scope note.
4. **Implement** in an independently verifiable batch. Each batch has its own commit and its own
   before/after full validation run.
5. **Verify** with the repository's standard-library checks (see `CONTRIBUTING.md`), and run the
   GitHub Actions workflows. A check that parses nothing, lacks a dependency, or asserts against a
   comment is a **failure**, not a pass.
6. **Record** the outcome in a dated document. Historical audit reports are preserved verbatim;
   stale figures get a status note rather than being rewritten to look current.

## 3. Decision records

Decisions with lasting consequences are kept as dated records in `docs/` (for example
`决策记录_Q1-Q4.md`, the batch completion reports, and `docs/RISK_ASSESSMENT.md`). Each states the
question, the options, the decision, the evidence and its limits. An unresolved question is listed
as unresolved — unresolved items are never presented as settled.

## 4. Roles today

| Role | Current reality |
|---|---|
| Repository owner / maintainer | The `opengamebase` GitHub account; sets repository settings, visibility, Pages, Private Vulnerability Reporting and domain configuration |
| Contributors | Anyone submitting an issue or pull request under `CONTRIBUTING.md` and `CODE_OF_CONDUCT.md` |
| Reviewers (spec §11) | **Not staffed** — a pre-launch blocker in `docs/RISK_ASSESSMENT.md` |
| Legal / DPO / DMCA agent | **Not appointed** — explicit pre-launch blockers in `docs/LEGAL.md` §5 |

There is no elected council, no membership tiers and no formal voting. Maintainer capacity is
limited; the specification and reproducible checks are the mechanism that keeps decisions
consistent regardless of who is available.

## 5. Scope and direction

The project commits to keeping the published specification, reference implementation and open
content **permanently open source** (spec reading note 11) and to portable, self-hostable, forkable
data (§20–§22). Statements about what specification v6.2 does **not** implement are **version
scope**, not a declaration of the project's long-term direction, and equally not a "never
commercial" promise. Changing direction requires a formal, public specification revision.

## 6. Transparency and limits

- Repository history, CI results and validation reports are public once the repository is public.
- Operational details of the host, access keys and internal working files are **not** published.
- The project is pre-alpha: no API, catalog, account system or hosted service is running.
  Governance documents describe intended process, not an operating organisation.

See `docs/LEGAL.md` for disclaimers, `SUPPORT.md` for channels, and `docs/RISK_ASSESSMENT.md` for
the open blockers and their owners.
