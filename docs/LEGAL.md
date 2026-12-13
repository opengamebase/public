# Legal & Compliance Overview

> **This is not legal advice.** This document is an engineering and operations baseline prepared for
> a pre-alpha open-source project. It is not a legal opinion, does not establish an attorney-client
> relationship, and must be reviewed by qualified counsel in each target jurisdiction before any
> hosted service, user accounts, submissions or content distribution go live.

## 1. Current status — what exists today

OpenGameBase is **pre-alpha**. As of the date on this file:

- The public site at `https://opengamebase.com` is a **static introduction with an honest empty
  evidence surface**. It does not host a catalog, does not accept uploads or submissions, has no
  user accounts, no API, no MCP server and no database exposed to the public.
- It does not present candidate records, adoption claims, receipts or sample KPI values as public
  facts. The public catalog size is 0.
- The private engineering mother copy contains a specification, contract definitions, verification
  scripts, reference (not deployed) code, documentation and brand assets. The Tier A public snapshot
  contains only the allowlisted contract and knowledge layer.
- Nothing here is an availability, launch-date, pricing, performance or support commitment.

**Consequence:** most obligations that attach to a hosting provider, UGC platform or data
controller do not yet apply in full. We nevertheless adopt the corresponding standards voluntarily
now, so that the policies, intake channels and audit trail exist before — not after — the first
real submission. Appendix F of the specification makes these pages a Go / No-Go condition.

## 2. Disclaimer

- **As is.** Code and documentation are provided "AS IS", without warranty of any kind, express or
  implied, including but not limited to merchantability, fitness for a particular purpose,
  non-infringement and uninterrupted operation. See `LICENSE` (MIT) and `docs/LICENSE-DOCS`
  (CC BY-SA 4.0).
- **Specification vs implementation.** The specification is a *definition of a contract*. It is
  not a representation that any described component has been implemented, deployed, audited or
  found fit for production. Verification evidence in this repository is **static**: it proves
  parsed symbols, enums, error codes and document parity — not a running service.
- **Third-party material.** Links to GitHub, X, package registries, game engines, asset
  repositories and upstream projects are nominative references for identification only. We do not
  control, endorse or assume responsibility for their content, availability or licensing.
  Third-party names and marks belong to their respective owners.
- **User-submitted content (future).** When a submission service exists, each artifact keeps its
  own licence and its author's attribution. A source declaration is a signed statement by the
  submitter, **not** a copyright registration, not notarisation and not proof of ownership.
- **No professional advice.** Nothing in this repository is legal, financial, investment,
  security-certification or export-control advice. Obtain your own advice before relying on it.
- **No direction pledge.** Statements describing the *scope of specification v6.1* are version
  scope, not a declaration of the project's long-term direction, and equally not a "never
  commercial" promise. The one long-term commitment we do make is that the published
  specification, reference implementation and open content stay permanently open source.

## 3. Jurisdictional map (preparation checklist, not a legal conclusion)

The map below identifies regimes an open, globally reachable, author-submitted catalog may need to
satisfy. **Applicability, entity scope, representative and registration duties must be confirmed
by counsel.** "Now" describes what we can do at the static-site stage.

| Regime | Typical obligation | Our position |
|---|---|---|
| US DMCA 17 U.S.C. §512(c), §512(i) | Notice-and-takedown; a published repeat-infringer policy; a designated agent to retain safe-harbour eligibility | `docs/COPYRIGHT.md` publishes the process; **designated agent registration is an explicit pre-launch blocker** (§5) |
| EU DSA (Reg. (EU) 2022/2065) Art. 16/17/20 | Notice-and-action, statement of reasons, internal complaint handling for hosting services | Process drafted; applies in full only once a hosting service exists |
| EU / UK GDPR | Lawful basis, data minimisation, data-subject rights, retention, processor terms, possible representative | `docs/PRIVACY.md`; currently no personal-data processing beyond ordinary web-server logs |
| China — Civil Code art. 1194–1197; Regulations on Protection of the Right of Communication through Information Network art. 14–17 | Notice → removal, counter-notice → restoration, good-faith declaration, liability for wrongful notice | Mirrored in `docs/COPYRIGHT.md` (bilingual intake, counter-notice, audit trail) |
| China PIPL; Cybersecurity Law; Minors Protection Law | Consent, minimisation, cross-border transfer, minor protection | Addressed in `docs/PRIVACY.md`; no accounts or minor-directed features today |
| US CCPA/CPRA; COPPA | Consumer rights, notice at collection, verifiable parental consent for under-13 | No sale of data, no accounts, no child-directed features today |
| Brazil Marco Civil da Internet (Lei 12.965/2014) art. 19; India IT Act §79 / IT Rules 2021; Japan Provider Liability Limitation Act; Korea Copyright Act; Canada notice-and-notice; Australia safe harbour | Local notice / intermediary-liability variants | Single intake channel with a common evidence set; local deadlines and language support are pre-launch work |
| Trademark / unfair competition (Madrid system and national law) | No confusion, no implied endorsement, nominative use only | `docs/TRADEMARK.md`, spec §22.4 fork renaming rules |
| Accessibility — WCAG 2.2 AA, EN 301 549, ADA Title III, Section 508 | Perceivable, operable, understandable, robust interfaces | Static UI implements skip links, focus visibility, ARIA state, reduced motion, no-JS fallback; full audit is pre-launch work |
| Export control / sanctions (e.g. US EAR, EU dual-use) | Publication, encryption and destination restrictions | No controlled technology is distributed here; contributors must comply with their own local law. No promise of availability in any particular territory |
| Open-source licence compliance | SPDX declarations, attribution, share-alike on derivative documentation | §11.1 / §12.2 admission policy, `NOTICE`, `docs/CONTENT_POLICY.md` |

## 4. Rights-holder and user-facing documents

| Document | Purpose |
|---|---|
| `docs/COPYRIGHT.md` | Infringement notice, takedown, counter-notice, repeat-infringer policy, multi-jurisdiction notes |
| `docs/PRIVACY.md` | What data is collected today, what a future service would collect, rights and retention |
| `docs/TERMS.md` | Terms for using the repository and the static site; future service terms are explicitly out of scope |
| `docs/TRADEMARK.md` | Name, logo, fork renaming, nominative use |
| `docs/CONTENT_POLICY.md` | Admission policy, SPDX allowlist, attribution, prohibited material |
| `docs/RISK_ASSESSMENT.md` | Risk register with mitigations, residual risk and pre-launch blockers |
| `SECURITY.md` | Private vulnerability reporting and safe harbour |
| `CODE_OF_CONDUCT.md` | Community conduct and enforcement |

All of these are versioned in the repository; changes are public and reviewable.

## 5. Explicit pre-launch blockers (Go / No-Go)

These are **not done** and must be closed before any hosted service accepts real content:

1. Counsel review of this entire set for each target jurisdiction; entity/representative/DPO
   determination; DSA / GDPR / PIPL applicability opinion.
2. DMCA designated agent registration with the US Copyright Office and publication of the agent's
   contact details; verification that `contactLegal` in `identity.json` is a monitored mailbox.
3. Enabling GitHub Private Vulnerability Reporting and a monitored private intake for notices that
   contain personal data; the current public issue channel is a fallback, not a substitute.
4. A rehearsed takedown drill meeting the specification's §11.7 four-hour SLA, with
   `submission_events` audit records and `attribution.txt` handling per §19.7.
5. Terms, privacy notice and content policy translated and published **on the site itself** (not
   only in the repository), with an age-appropriate content policy and appeals workflow.
6. Full accessibility audit and remediation; dependency licence/SBOM review; export-control check.

Until these are closed, the project must continue to describe itself as **pre-alpha with no live
service**. See `docs/RISK_ASSESSMENT.md` for the scored register.

## 6. Contact

Use the channels listed in `docs/COPYRIGHT.md` and `SECURITY.md`. We do not accept legal notices via
social-media direct messages. We will not disclose the identity of a reporting party in a public
page; see the privacy note in `docs/COPYRIGHT.md`.

---

*Document status: engineering baseline, pre-alpha. Reviewed by counsel: **no** — pending.*
