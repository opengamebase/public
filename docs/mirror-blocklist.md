# Mirror blocklist (§11.1 MUST)

**Status: maintained. Version 1. Created 2026-12-07.**

Specification §11.1 carries this MUST:

> 已知第三方聚合站（明确不接受镜像的来源）域名名单维护在 `docs/mirror-blocklist.md`，命中即拒绝并提示作者自助投稿。

Until 2026-12-07 this file did not exist anywhere in the repository, so the MUST
had no implementation and no gate could enforce it. It exists now, and
`scripts/check_mirror_blocklist.py` parses it on every `make check`.

## Ownership

Maintained by the repository steward. A change to the list is a dated batch:
edit this file, regenerate `machine/mirror-blocklist.json`, and run the full
gate. No individual name is recorded here because none has been designated.

## Version

The `version` field below is the list revision, not the specification version.
`scripts/mirror_blocklist.py` refuses a file whose version is missing or is not
a positive integer, so an unversioned edit fails the gate rather than passing
silently.

```yaml
version: 1
updated: 2026-12-07
```

## Format

One lowercase hostname per line inside the `domains` fence. No scheme, no path,
no port, no wildcard. A source whose host equals a listed domain, or ends with
`.` plus a listed domain, is refused at admission.

```domains
```

## Why the list is empty

No third-party aggregator has been verified as explicitly refusing mirroring.
Adding a domain requires that verification. The gate does not invent entries,
and an empty list is a truthful state rather than a missing one.

## Scope

This list governs admission only. It is not a crawl policy, not a robots.txt
interpretation, and not a legal opinion.
