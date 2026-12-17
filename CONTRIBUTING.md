# Contributing to OpenGameBase

Thanks for looking. OpenGameBase is **pre-alpha**: the specification is frozen, contracts are
machine-checked, but there is no hosted service and no open contribution flow yet. During this phase
the most useful contributions are bug reports against the contract, specification corrections, and
review of the alignment evidence.

## The one rule

**The specification is the source of truth.** Code that disagrees with
[`OpenGameBase技术规格书_v6.45_公开版.md`](OpenGameBase技术规格书_v6.45_公开版.md) is changed — or the
specification is revised publicly first. "It works internally" is not a reason to keep a divergence.

Corollaries:

- A validator that parses nothing, or runs without its dependencies, must **fail**, never print PASS.
- Never loosen a check to erase a diff.
- No fake data: results come from the real source or are reported as unavailable.
- Historical audit reports stay verbatim with a status note; do not rewrite the past to look better.

## Before you open a pull request

1. Search existing issues and pull requests.
2. For anything larger than a typo, open a **feature request** or **specification change** issue first
   so the contract question is settled before the code.
3. Security issues go through [`SECURITY.md`](SECURITY.md), never a public issue.

## Submit or suggest a resource

There is no hosted submission API, no hosted catalog and no account system. If you want a game, art
asset, Skill or add-on considered for the public catalog, open a
[submission request](https://github.com/opengamebase/public/issues/new?template=submission_request.yml).

The form asks for the resource name, its type, a public link, the licence facets (or a single SPDX
identifier), data freedom, the attribution to carry, and an authorization declaration. It opens a
public issue and nothing else: submission is not listing, no review time is promised, and an entry
may be declined without being published.

## Local checks

Run what the change touches. The full list and known limitations live in
[`docs/ENGINEERING_STATUS.md`](docs/ENGINEERING_STATUS.md).

```bash
# 1. Specification self-consistency
python tools/verify_spec.py

# 2. Contract layer and snapshot integrity
python scripts/check_agent_layer.py --snapshot
```

The remaining checks (import graph, strict alignment, error-code registry, unit tests) run in the
engineering mother copy, which is not part of this repository.

If a check fails because of missing services (Postgres, Redis, Meilisearch, Docker), say so in the PR
instead of weakening the check.

## Change style

- **Commits:** Conventional Commits, e.g. `fix(api): reject revoked API keys`,
  `spec(§6.2): add 3024 SKILL_MD_INVALID`. Keep specification changes and code changes in separate
  commits when they are conceptually separate.
- **Error codes:** every registered code comes from §6.2; never invent one inline. The registry check
  runs in the engineering mother copy, which is not part of this repository.
- **API shape:** snake_case JSON on the wire, matching §6; the web client owns its own casing.
- **Types:** Python 3.12+, full type hints on public functions; no `Any` to silence a real mismatch.
- **Tests:** a behavior change ships with a test. Prefer a failing test first.
- **Language:** code, identifiers and comments in English. Documentation may be bilingual; English is
  canonical.
- **Secrets:** never commit `.env`, keys, tokens, or real customer data. `*.pem`, `*.key`, `secrets/`
  are ignored — keep it that way.

## Pull request checklist

- [ ] The change follows the specification, or the specification revision is part of this PR.
- [ ] The relevant checks above pass locally (or the failure is explained).
- [ ] New behavior has a test; fixed behavior has a regression test.
- [ ] No secrets, credentials, or personal data in the diff.
- [ ] Error codes, if any, are registered and documented.
- [ ] Public-facing copy does not claim a capability that is not implemented.

## Licensing of contributions

By contributing you agree that:

- code contributions are licensed under the repository's **MIT** license, and
- documentation, specification text and diagrams are licensed under **CC BY-SA 4.0**.

You keep your copyright; you grant the project the rights needed to distribute the work under those
licenses. Do not contribute material you cannot license this way.
