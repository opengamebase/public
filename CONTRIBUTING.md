# Contributing to OpenGameBase

Thanks for looking. OpenGameBase is **pre-alpha**: the specification is frozen, contracts are
machine-checked, but there is no hosted service and no open contribution flow yet. During this phase
the most useful contributions are bug reports against the contract, specification corrections, and
review of the alignment evidence.

## The one rule

**The specification is the source of truth.** Code that disagrees with
[`OpenGameBase技术规格书_v6.4_公开版.md`](OpenGameBase技术规格书_v6.4_公开版.md) is changed — or the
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

## Local checks

Run what the change touches. The full list and known limitations live in
[`docs/ENGINEERING_STATUS.md`](docs/ENGINEERING_STATUS.md).

```bash
# 1. Specification self-consistency
python tools/verify_spec.py

# 2. Imports resolve across the tree
python tools/verify_imports.py

# 3. Eight contract sections vs. the specification (strict)
python tools/check_alignment.py --strict

# 4. Error-code registry and generated artifacts agree
python scripts/check_error_codes.py

# 5. Unit tests, including unittest-style cases and the target gates
python -m pytest tests/unit -q --timeout=60
```

If a check fails because of missing services (Postgres, Redis, Meilisearch, Docker), say so in the PR
instead of weakening the check.

## Change style

- **Commits:** Conventional Commits, e.g. `fix(api): reject revoked API keys`,
  `spec(§6.2): add 3024 SKILL_MD_INVALID`. Keep specification changes and code changes in separate
  commits when they are conceptually separate.
- **Error codes:** every `AppException` uses a registered code from §6.2; never invent one inline.
  Run `python scripts/check_error_codes.py` after touching `apps/api/app/core/errors.py`.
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
