# Brand & Domain Status

> **Not legal advice.** This is an honest status record required by specification §22.5. It records
> what has **not** been done as clearly as what has. No trademark clearance opinion is given.

| Item | Status | Since | Revisit / owner action |
|---|---|---|---|
| Word mark "OpenGameBase" clearance search (target jurisdictions) | **Not performed** | 2026-11-29 | Before any launch; counsel |
| Word mark / logo registration (Madrid / national) | **Not filed in any jurisdiction** | 2026-11-29 | Owner decision + counsel |
| Logo design | Original, committed in `site/assets/`; CC BY-SA 4.0; usage rules in `brand/README.md` | 2026-11-29 | Maintain on brand changes |
| `identity.json` | Committed at `packages/ogb-identity/identity.json`; `projectName`, `canonicalOrigin` and licence fields set | 2026-11-29 | CI `brand-guard` on change |
| `contactLegal` / `contactSecurity` | Point to GitHub channels; **no monitored mailbox configured** | 2026-11-29 | **Pre-launch blocker** — see `docs/LEGAL.md` §5 |
| DMCA designated agent | **Not registered** | 2026-11-29 | **Pre-launch blocker** — `docs/RISK_ASSESSMENT.md` R-02 |
| Domain `opengamebase.com` + `www` | Registered, resolving to the project host; valid TLS certificate | 2026-11-29 | Renewal monitoring |
| Domain `opengamebase.org` | Registered and resolving; currently served as a plain-HTTP default site | 2026-11-29 | Owner decision: separate certificate or 301 to `.com` (R-20) |
| Social account / handle | **Not verified as claimed or controlled** | 2026-11-29 | Claim and record per platform |
| Third-party marks | Nominative references only, no affiliation claims; see `docs/TRADEMARK.md` | 2026-11-29 | Quarterly review |
| Fork renaming / mirror labelling | Rules defined in spec §22.4 and `docs/TRADEMARK.md`; not yet enforced by a running service | 2026-11-29 | Before self-host / mirror support ships |

## Notes

- No acceptance number, registration number or filing receipt is recorded, because none exists.
  This file must not be edited to imply otherwise.
- Operational host details, panel URLs and access keys are deliberately **absent** here and must
  never be published. `scripts/check_brand_guard.py` scans publishable content for such material.
- Trademark rights are **not** granted by the MIT or CC BY-SA 4.0 licences (`NOTICE`,
  `docs/TRADEMARK.md`).

---

*Status: pre-alpha baseline. Counsel review: pending.*
