# Name, Logo & Trademark Policy

> **Not legal advice.** This is a community usage policy, not a legal determination of trademark
> rights. Registration status is recorded honestly in [`brand-status.md`](brand-status.md).

## 1. Status, plainly

"OpenGameBase" and the open-frame logo are identifiers used by this project. **We do not assert
that they are registered trademarks in any jurisdiction**, and we do not claim exclusive rights
beyond what applicable law provides. The word mark, logo and domain are subject to third-party
clearance searches that have **not yet been completed** — see `docs/brand-status.md` and spec
§22.5. Nothing in the MIT or CC BY-SA 4.0 licences grants trademark rights.

## 2. Nominative / factual use — allowed without asking

- Referring to the project by name in articles, documentation, comparisons, issue reports,
  citations, academic work and search indexes.
- Stating a factual relationship: "based on OpenGameBase (MIT)", "compatible with the OpenGameBase
  specification v6.1", "a mirror of the OpenGameBase catalog" — provided the statement is true and
  the source is identified.
- Using the name in a URL path or repository description to identify what you are discussing.
- Linking to the official site or repository.

Do not use the name or logo in a way that suggests sponsorship, endorsement, certification,
partnership, or that your site is the official one.

## 3. Fork, self-host and mirror rules (spec §22.4)

| Situation | Requirement |
|---|---|
| Unmodified self-hosted instance | May keep the name; must label it "self-hosted instance, not officially operated" and link back to the canonical origin in the footer |
| Modified fork / redistribution | Rename to `OpenGameBase-<derivative>` or `<your-name>-GameBase`; **replace the logo**; change `projectName` in `identity.json` |
| Mirror of official content | `instanceRole=mirror` plus per-item source and author links; footer, detail pages and archive manifest must identify upstream |
| Commercial product built on the project | Same rules; no implied official endorsement; "based on OpenGameBase (MIT)" is acceptable |

Hiding the origin of mirrored content is treated as an admission-policy and copyright matter
(spec §11.1, §20.7), handled through `docs/COPYRIGHT.md` — not through technical countermeasures.
We do not do obfuscation, anti-scraping or hidden interfaces (spec §22.3).

## 4. Not allowed

- Registering or using confusingly similar domain names, social handles, app names or package
  names to impersonate the project or its maintainers.
- Using the primary logo as your own product mark, app icon, favicon or badge of certification.
- Selling merchandise or services that imply official affiliation.
- Removing the fork-renaming notice or the "self-hosted, not official" label.
- Claiming the project endorses a third-party product, service, token, fundraiser or campaign.
- Implying any particular commercial or non-commercial identity for the project. The project
  commits to keeping its published core open source; it makes no pledge about its long-term
  direction either way.

## 5. Third-party marks

GitHub, X, Microsoft, Google, Godot, Unity, Unreal and all other third-party names and marks used
in documentation belong to their respective owners. Their appearance is nominative and does not
indicate affiliation or endorsement. Do not reuse their marks under this policy.

## 6. Brand assets and reporting

Canonical assets live in `site/assets/`; the `brand/` directory holds derived exports and usage
rules. Do not add outlines, recolour, stretch or reconstruct the mark — see `brand/README.md`.

To report confusing use, impersonation or a suspected infringement of your own mark, use the
channel in `docs/COPYRIGHT.md` and select the trademark claim type. We will review and, where
appropriate, rename, delist or remove the material.

---

*Document status: pre-alpha baseline. Clearance search: not performed. Counsel review: pending.*
