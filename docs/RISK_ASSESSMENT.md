# Pre-Launch Risk Assessment & Register

> **This is an engineering risk assessment — not legal advice and not a legal opinion.** It was prepared without
> counsel and must be reviewed by qualified lawyers in each target jurisdiction before any hosted
> service, account system, submission pipeline or content distribution goes live. It identifies
> work that is **not done** rather than declaring the project safe.

**Assessment date:** 2026-11-29 · **Scope:** public repository, `opengamebase.com` static site,
brand/social material, and the *specified but not deployed* service design · **Status:** pre-alpha.

## 1. Method

Likelihood (L/M/H) × impact (L/M/H) → class:

- **P0 — blocker:** must be closed before the corresponding capability launches. Publishing a
  static site does not itself require these to be closed; running a hosted catalog does.
- **P1 — pre-launch:** must be closed or formally accepted with an owner before "official launch"
  is announced.
- **P2 — monitor:** tracked, with a review cadence and a named owner after launch.

Residual risk is stated explicitly. **No risk is recorded as "eliminated"** — a document, a policy
or a CI check reduces exposure; it does not remove it.

## 2. Risk register

| ID | Risk & scenario | Regime / source | L | I | Class | Mitigation in place | Residual risk / required action |
|---|---|---|---|---|---|---|---|
| R-01 | A rights holder claims a published asset, document, screenshot or (future) submission infringes copyright | DMCA §512; CN Civil Code 1194–1197; DSA; local copyright law | H | H | **P0** | `docs/COPYRIGHT.md` intake, notice elements, delist workflow; spec §11.7 / §19.7; no third-party content mirrored today | Full service requires the 4-hour takedown drill, case-id audit trail and counsel sign-off |
| R-02 | Safe-harbour / intermediary protection unavailable because no DMCA designated agent is registered and no implemented repeat-infringer policy exists | DMCA §512(c)(3), §512(i) | H | H | **P0** | Repeat-infringer policy published in `docs/COPYRIGHT.md` §5 | **Agent registration + monitored legal mailbox are open blockers** (`docs/LEGAL.md` §5) |
| R-03 | Fork, mirror or third-party product impersonates the project; name/logo clearance not performed | Trademark / unfair competition; spec §22.4 | M | H | **P1** | `docs/TRADEMARK.md`, §22.4 renaming rules, `identity.json`, `brand-guard` CI | **No trademark clearance search or registration**; status honestly recorded in `docs/brand-status.md` |
| R-04 | Personal data processed without a lawful basis, notice, retention limit or data-subject workflow | GDPR / UK GDPR, PIPL, CCPA/CPRA | L→H | H | **P1** | Static site collects essentially nothing; `docs/PRIVACY.md`; minimisation and 13-month retention in spec §17.3 | DPO/representative, cross-border transfer, processors, breach process undetermined |
| R-05 | Erasure request conflicts with the "attribution rows are never physically deleted" evidence-chain rule | GDPR art. 17 vs spec §19 | M | H | **P0** | Spec §19 substitutes holder fields with `[已按要求移除]` + `revoked_at`, preserving the chain | **Counsel must confirm this qualifies as erasure**; no implementation exists |
| R-06 | Minors access a future UGC service without age-appropriate design or consent | COPPA, GDPR-K, UK AADC, PIPL minors, CN Minor Protection Law | L→M | H | **P1** | No accounts, no child-directed features today; flagged in `docs/PRIVACY.md` §4 | Age assurance and rating/access controls are pre-launch work |
| R-07 | Accessibility barriers exclude users and trigger complaints | WCAG 2.2 AA, EN 301 549, ADA Title III, Section 508, EAA | M | M | **P1** | Skip link, focus-visible, ARIA menu state, Escape/outside-click, touch targets, reduced motion, no-JS fallback | No formal audit or assistive-technology test has been performed |
| R-08 | Malicious, illegal or unlicensed content enters a future catalog; Skills execute unsafe code | Platform liability, malware law, sandbox security | M | H | **P0** | `docs/CONTENT_POLICY.md`; SPDX gate, network-off/read-only/non-root sandbox in spec §8.4 | No running reviewer queue, no incident runbook, no content moderation staffing |
| R-09 | Misleading promotion: pre-alpha prototype described as a live catalog, or a future capability presented as available | Consumer protection / advertising law; spec §17.6, V3-21 | M | H | **P1** | Pre-alpha + no-live-service disclosure on every page; `check_site_ui.py` + `check_brand_guard.py` claim scanning; sample-data labels | Third-party reposts are outside our control; monitoring needed |
| R-10 | Wrongful or bad-faith takedown causes unjustified removal; counter-notice mishandled | DMCA §512(f), §512(g); CN Civil Code 1196 | M | M | **P1** | Required evidence elements, counter-notice path, no adjudication of ownership, audit trail | No legally trained reviewer; local waiting periods must be confirmed |
| R-11 | Open-source licence incompatibility: CC BY-SA share-alike on docs, MIT on code, per-artifact SPDX on submissions | Licence compliance | M | M | **P1** | Dual licensing documented, `NOTICE`, SPDX allowlist, attribution export in spec §19/§20 | Dependency-level licence review / SBOM not yet produced |
| R-12 | Supply-chain compromise: unpinned dependency, unexpected registry, malicious package | Software supply chain | M | H | **P1** | `uv.lock` + `package-lock.json` committed, `check_lockfiles.py` verifies registry hosts and manifest parity | No vulnerability scanning, no SBOM, no signature verification of packages |
| R-13 | VPS / panel / key material or private operational data leaks into a public repository | Data exposure | M | H | **P1** | Whitelist-only export to the public repo; `audit-release.py` and `check_brand_guard.py` scan for IPs, panel hosts and key material | Private working directory still holds untracked ops files; must stay out of the public repo |
| R-14 | Specification and implementation drift (e.g. the DMCA page said 48h while spec §11.7 says 4h) | Contract integrity | H | M | **P1** | This batch aligns the page to 4h and adds a legal guard to CI | 214 RV items and 18 L2 routes remain in later batches (§「Remaining work」) |
| R-15 | No governing law, venue or dispute-resolution clause; cross-border enforcement undefined | Contract / private international law | M | M | **P1** | `docs/TERMS.md` states explicitly that none is specified and registers it as a blocker | Counsel must choose; user base is global |
| R-16 | Export control / sanctions exposure, especially around encryption and submissions from restricted territories | US EAR, EU dual-use, local sanctions | L | H | **P2** | `docs/LEGAL.md` states no controlled technology is distributed and no territory availability is promised | No formal classification or screening policy |
| R-17 | AI-generated assets: unclear copyright ownership and training-data provenance | Divergent national copyright rules | M | M | **P2** | `docs/CONTENT_POLICY.md` requires disclosure and places responsibility on the submitter | No jurisdiction-specific rule; counsel input needed |
| R-18 | Backend declared available without end-to-end verification | Misrepresentation / operational | M | H | **P1** | Honest "statically aligned, not started end-to-end" wording in README and status docs | No Docker / PG / Redis / Meili / API / MCP / ETL integration test has been run |
| R-19 | Private reporting channel unavailable (PVR off), forcing sensitive notices into a public issue | Privacy / DSA | M | M | **P1** | Public takedown issue template + redaction guidance + interim Security-tab route | Owner must enable Private Vulnerability Reporting and publish a monitored legal contact |
| R-20 | Domain / TLS coverage for the secondary domain historically lagged the primary host | Transport security / user trust | L | M | **P2** | Certificate coverage was later expanded. As of the 2026-11-29 site audit, `https://opengamebase.org/` and `www` issue a single 301 to the canonical host, and TLS is managed by Certbot (also recorded on the site status page). Residual work is certificate renewal monitoring. Plain HTTP (non-TLS) 301 to HTTPS was not independently re-verified in batch R12 from the authoring environment (requests timed out or, earlier, a proxy returned 500); that check should be repeated from a direct vantage point, and is not evidence that nginx is broken. | Keep monitoring expiry / renewal; confirm HTTP→HTTPS 301 from a direct network path before treating the plaintext port as closed |
| R-21 | Third-party marks (GitHub, X, engines) used in a way that implies endorsement | Trademark / nominative use | L | M | **P2** | `docs/TRADEMARK.md` nominative-use statement and no-affiliation disclaimer | Periodic review of marketing material |

## 3. P0 blockers — explicit list

Before any **hosted service with real content** launches, all of these must be closed and
evidenced:

1. Counsel review of the full legal set for each target jurisdiction (entity, representative/DPO,
   DSA / GDPR / PIPL applicability).
2. DMCA designated agent registration + monitored `contactLegal` channel.
3. Private intake for notices containing personal data; PVR enabled.
4. Takedown drill meeting the 4-hour SLA, with `submission_events` / `dmca_case_id` evidence.
5. Counsel confirmation that the §19 attribution-retention approach satisfies erasure duties.
6. Reviewer staffing, content moderation runbook, incident escalation and age-appropriate design.
7. Terms, privacy and content policy published **on the site**, translated, dated and versioned.
8. End-to-end backend verification before any availability claim (spec §17.6, V3-21).

## 4. What is safe to publish now

Publishing the **static site, specification, contracts, documentation and brand assets** does not
by itself create a hosting or data-controller relationship: there is no user content, no account,
no submission pipeline and essentially no personal-data processing. The documents in this batch
make the intake channels, disclaimers and policies public ahead of time. This is a deliberate
choice: **policy before capability**, not a claim that the risks above are resolved.

## 5. Residual risk statement

Residual risk after this batch remains **material**, concentrated in: unregistered statutory
contacts, absence of counsel review, no implemented repeat-infringer enforcement, no running
moderation, and no end-to-end service verification. The project must continue to describe itself as
**pre-alpha with no live service** until the P0 list is closed. This register is not a
certification, an audit opinion or a compliance claim.

## 6. Review cadence and ownership

| Trigger | Action | Owner |
|---|---|---|
| Any new capability that accepts, stores or distributes content | Re-score R-01…R-08 before merge | Maintainer + counsel |
| Each specification version change | Re-run `check_legal_guard.py`, re-check R-14/R-15 | Maintainer |
| Quarterly | Review the full register, update residual risk and dates | Maintainer |
| Any rights notice or security report | Record the case, update the register after closure | Maintainer |

---

*Prepared as an engineering baseline on 2026-11-29. Legal review: **not performed — pending**.*
