# Privacy Notice

> **Not legal advice.** This notice describes the current static site and the *contract-level*
> design for a possible future service. Before any service that processes personal data goes live,
> this notice must be reviewed by counsel for GDPR / UK GDPR, PIPL, CCPA/CPRA and any other
> applicable regime.

## 1. Today — the static site

The site at `https://opengamebase.com` is a **static UI prototype**:

- No accounts, no sign-up, no login, no submission forms that transmit data, no comments, no
  payments, no advertising and no user profiles.
- No first-party analytics, advertising pixels, fingerprinting or cross-site tracking scripts.
- No cookies are set for tracking. The language switch stores your preference in your browser's
  `localStorage` **on your device only**; it is never sent to us.
- Forms on the prototype pages are **inert**: they are intercepted locally and only show a toast.
  Nothing is submitted, stored, emailed or validated against a server.
- All records, numbers, receipts and KPIs displayed are **sample data / format examples**.

**Server-side logs.** Like any web server, nginx may write ordinary access logs (request time,
requested path, status code, user agent, and IP address). We use these only for availability,
abuse mitigation and security incident handling, under the legitimate-interest basis where that
concept applies, and keep them only as long as operationally necessary. We do not build
advertising or behavioural profiles from them. Log retention and the hosting provider's own
processing must be confirmed before a production service launches.

**Third parties.** The site links to GitHub and to documentation. Following a link takes you to a
third party with its own privacy practices; we do not control those services. Brand assets are
served from our own origin — no third-party font or CDN is required to render the pages.

## 2. If a service is launched (design intent, not a current commitment)

The specification anticipates, but does not currently run: GitHub OAuth identity, author
submissions, signed source declarations, test results, usage metering, search and download
auditing. Those features would process personal data. The following are **pre-launch requirements**,
not current facts:

| Area | Contract-level design | Status |
|---|---|---|
| Lawful basis & notice | Explicit, per-purpose consent or another documented basis; notice at collection | Not implemented |
| Data minimisation | Only collect what each function needs; API keys shown once and stored as a hash | Spec §4, §12 — not deployed |
| Retention | `usage_events` retained 13 months with monthly partition drops; attribution evidence retained for the audit chain | Spec §17.3, §19 — not deployed |
| Deletion / erasure | Attribution rows are **not** physically deleted; holder fields are replaced with `[已按要求移除]` and a revocation timestamp, preserving the evidence chain | Spec §19 — not deployed |
| Portability | Signed `ogb-archive v1` export and `ogbctl` carry the catalog and attribution | Spec §20 — not deployed |
| Security | No secrets in logs, private items return 404 to others, sandboxed Skill execution | Spec §14, §8 — not deployed |
| Processors, cross-border transfer, DPO / representative, breach notification | To be determined with counsel per jurisdiction | **Open blocker** |

## 3. Your rights

Depending on where you live you may have rights to access, correct, delete, restrict, object to, or
receive a portable copy of your personal data, to withdraw consent, and to complain to a
supervisory authority (for example an EU data protection authority). Today we hold essentially no
personal data about visitors beyond routine server logs, so most requests will have nothing to act
on — we will tell you so rather than pretend otherwise.

To make a request, use the repository's issue or private reporting channels described in
`docs/COPYRIGHT.md` and `SECURITY.md`, and mark it **"Privacy request"**. Do not include identity
documents or unrelated personal data in a public issue. We do not sell personal data and do not
use it for automated decisions with legal effects.

## 4. Children

The site is not directed at children. There are no accounts and no child-facing features. If a
future service could be accessed by minors, an age-appropriate design, age assurance where
required, and verifiable parental consent where required (COPPA, GDPR-K, PIPL minor provisions,
UK Age Appropriate Design Code) are **pre-launch blockers**.

## 5. Changes and contact

This notice is versioned in the repository; material changes are visible in git history. A
production version must be published **on the site itself**, translated, and dated — a repository
file alone is not sufficient notice for a live service.

See `docs/LEGAL.md` for the overall disclaimer and the list of pre-launch blockers, and
`docs/RISK_ASSESSMENT.md` for the residual-risk register.

---

*Document status: pre-alpha baseline. Counsel review: pending.*
