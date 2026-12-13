# Getting Help & Where to Report

> **Support status:** OpenGameBase is **pre-alpha**. There is no hosted service, no support SLA, no
> on-call rotation and no paid support. Help is best-effort and community-based.

## Before you ask

1. Read the [README](README.md) (or [中文版](README.zh-CN.md)) and the honest status statement at
   the top.
2. Read the [technical specification](OpenGameBase技术规格书_v6.4_公开版.md) — it is the single
   source of truth. If your question is "what should happen?", the answer belongs there first.
3. Run the local checks listed in [CONTRIBUTING.md](CONTRIBUTING.md) and include the exact command
   and its output. A reproducible failure gets answered far faster than a description.
4. Check [Engineering status](docs/ENGINEERING_STATUS.md) for known limitations.

## Channels

| Need | Where |
|---|---|
| Bug in the code, spec inconsistency, improvement idea | GitHub Issues — use `bug_report.yml` or `feature_request.yml` |
| Question or open-ended idea | GitHub Issues → `issues/new/choose` (Discussions is not enabled yet) |
| **Security vulnerability** | **`SECURITY.md`** — private reporting only, never a public issue |
| **Copyright / trademark infringement, takedown or delisting** | **`docs/COPYRIGHT.md`** — current intake is a private message via the GitHub project profile; the structured `takedown.yml` form is prepared but not anonymously reachable while the official repository is private |
| Privacy or data request | Channel in `docs/PRIVACY.md`, marked "Privacy request" |
| Conduct concern | `CODE_OF_CONDUCT.md` reporting section |
| Legal / compliance overview and disclaimers | `docs/LEGAL.md` |

Do **not** send reports via social-media DMs, replies to release posts, or personal messages to
individual contributors. Those channels do not start any review or clock.

## What to include

- Exact version or commit, operating system, and Python/Node versions where relevant.
- The command you ran and the **complete** output (redact secrets).
- What you expected (with a specification clause if applicable) and what happened.
- For rights notices, the evidence set in `docs/COPYRIGHT.md` §2.

## What not to expect

- No guarantee of response time, roadmap commitment, or feature delivery date.
- No account recovery, billing or data-export assistance — none of those systems exist.
- No claim that the API, MCP server, catalog or sandbox is running. Static checks prove parsing
  and parity, not a live service.

For governance and how decisions are made, see [GOVERNANCE.md](GOVERNANCE.md).
