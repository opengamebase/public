# Content / Admission Policy

> **Not legal advice.** This document restates specification §11.1 and §12.2 for a public audience.
> It describes **policy**, not a running submission pipeline. There is currently no way to submit
> content to OpenGameBase.

## 1. Current reality

The public site is a **static UI prototype**. The submission form and product pages are interface
demonstrations: they do not create accounts, do not persist anything, and do not transmit data.
Every record, download count, receipt and KPI shown is labelled as a **format example / sample data**. No third-party content is mirrored, crawled, scraped or re-hosted by this repository or
site (spec §11.1, §20.7).

## 2. Scope of a future catalog (spec §11.1)

When — and only when — a submission service exists, it is intended to accept **first-party,
original, openly licensed submissions** in three categories: games, art assets, and agent-ready
Skills. The design intent is:

- **Licence clarity is a gate, not fine print.** A valid SPDX expression and a `LICENSE` file are
  required. `NC`, `ND`, SSPL, Commons Clause, "free for learning only" notes and missing licences
  are rejected (error `3002`), with eight rejection samples in the contract tests.
- **One-way entry.** Content enters through the author's own submission. We do not bulk-import,
  scrape or mirror third-party libraries; mirrors of official content are allowed only with
  per-item source and author attribution and `instanceRole=mirror` (§20.7, §22.4).
- **Attribution travels with the artifact.** Signed `ogb-archive` exports carry `attribution.txt`
  and per-item attribution; downstream reuse must retain it (§19, §20).
- **A source declaration is not proof of ownership.** `submission_attestations` is a signed
  statement by the submitter, explicitly **not** a copyright registration, not notarisation and
  not a legal title (§19.7). It is an audit record.
- **Provenance is verifiable offline.** Content-addressed entries, hashes and signatures let a
  third party check a file without trusting a platform promise.
- **Compatibility checks** follow the eight-step decision order in the specification; `unknown`
  and `incompatible` stay distinguishable and responses carry a disclaimer.

## 3. Prohibited material (design intent)

| Category | Handling |
|---|---|
| Copyright-infringing, stolen or misattributed content | Reject; if published, delist via `docs/COPYRIGHT.md` |
| Malware, remote-execution payloads, credential stealers, cryptominers | Reject; sandbox runs network-off, read-only, non-root (§8.4) |
| Content without a licence, or with an incompatible / ambiguous licence | Reject at the SPDX gate |
| Personal data about third parties, doxxing, non-consensual intimate imagery | Reject and preserve evidence where required |
| Illegal content under applicable law; sanctioned or export-controlled material | Reject; escalate to counsel |
| Child sexual abuse material and child-exploitation content | Zero tolerance: reject, preserve evidence, report where legally required |
| Deceptive impersonation, phishing pages, fake "official" instances | Reject; handle as a trademark matter (`docs/TRADEMARK.md`) |
| Adult or age-restricted content without rating and access controls | Not accepted until an age-appropriate policy exists |

### AI-generated and model-derived material

The specification does not settle the copyright status of machine-generated assets, which varies
by jurisdiction. Until counsel provides a rule, submissions that are substantially generated
output must disclose that fact and the submitter remains responsible for having the rights needed
to publish it under the declared licence. We make no representation that generated output is
protectable or licensable.

## 4. Review, delisting and appeals (future contract, not current SLA)

- Review: automated licence / SKILL.md / test checks, then human review (§8, §11).
- Status transitions: `approved → delisted` requires a reason; delisted content leaves the search
  index immediately while its detail page remains reachable with a neutral "delisted" notice so
  external links do not break (RV-11.3).
- Rights notices: **delist within 4 hours, then verify** (§11.7), with `dmca_case_id` in
  `submission_events` and `attribution.txt` returning 410 (§19.7). Public pages never disclose
  the reporter's identity.
- Author appeals: a public issue with an admin final decision within 7 days (§11.7); a
  counter-notice path for rights claims (`docs/COPYRIGHT.md` §4).
- Audit: all delist / restore events are recorded; attribution rows are never physically deleted
  (§19).

## 5. Pre-launch conditions

Publishing this policy **on the site**, translating it, staffing two or more reviewers, rehearsing
the 4-hour takedown SLA and obtaining counsel sign-off are Go / No-Go items in Appendix F and
`docs/LEGAL.md` §5. Until closed, no real submissions are accepted and no content is hosted.

See also: `docs/COPYRIGHT.md`, `docs/PRIVACY.md`, `docs/TRADEMARK.md`, `docs/RISK_ASSESSMENT.md`.

---

*Document status: policy restatement, pre-alpha. Counsel review: pending.*
