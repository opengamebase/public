# Security Policy

OpenGameBase is pre-alpha software. There is no hosted production service yet, and no version of the
API, MCP server or sandbox is considered production-ready. Even so, the project is specification-first:
security properties (signature verification, sandbox isolation, license enforcement, token handling)
are part of the contract, so reports about them are taken seriously.

## Reporting a vulnerability

**Please do not open a public issue for a security problem.**

> **Not the right channel?** Copyright / trademark infringement, removal or delisting requests are
> **not** security vulnerabilities. Use [`docs/COPYRIGHT.md`](docs/COPYRIGHT.md) and its takedown
> form instead. Privacy requests go to `docs/PRIVACY.md`.

Use GitHub's private reporting channel:

1. Go to the **Security** tab of this repository.
2. Click **Report a vulnerability** (GitHub Security Advisories).
3. Describe the issue with: affected component, reproduction steps or proof of concept, impact, and
   the version/commit you tested.

If Security Advisories are unavailable, contact the repository owner privately through GitHub
with the subject `[SECURITY] <short summary>`. **A dedicated security/legal mailbox is not
configured yet** — enabling Private Vulnerability Reporting and a monitored contact are explicit
pre-launch blockers in [`docs/LEGAL.md`](docs/LEGAL.md) §5. PGP is not required; do not send
secrets or credentials in any report.

## What to include

- Component: `apps/api`, `apps/mcp`, `apps/web`, `site/`, sandbox image, or the specification itself.
- Commit hash or version.
- Whether the issue is exploitable without authentication.
- Any suggested fix or mitigation.

## Scope

In scope:

- Authentication and authorization (JWT, API keys, role checks, rate limits).
- The Skill sandbox: container escape, network access, filesystem writes, resource exhaustion.
- License/SPDX bypass, unsigned or tampered content accepted as verified.
- Injection in search, uploads, archives (zip-slip, decompression bombs).
- Secrets exposure in logs, responses, or the repository.
- MCP tool behavior that lets a caller exceed its declared scope.

Out of scope (for now):

- Findings that require a running production deployment — none exists.
- Missing features, unimplemented endpoints, or documented pre-alpha gaps.
- Denial of service through sheer volume against a locally run instance.
- Vulnerabilities in third-party dependencies without a demonstrated impact on this project
  (please report those upstream; tell us if we pin an affected version).

## Our process

- We aim to acknowledge a report within **5 business days**.
- We will confirm the issue, agree on a disclosure timeline with you (default **90 days**), and credit
  you in the advisory unless you prefer to remain anonymous.
- There is no bug bounty.

## Supported versions

| Version | Supported |
| ------- | --------- |
| `main` (pre-alpha) | Best effort |
| Anything older | No |

## Safe harbor

We will not pursue legal action for good-faith research that follows this policy, stays within your
own accounts and infrastructure, and does not access, modify, or exfiltrate other people's data.
