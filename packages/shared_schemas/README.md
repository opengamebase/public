# ogb-shared-schemas

Offline validation helpers for OpenGameBase: `ogb-archive` v1 verification,
SKILL.md structure validation and local usage audit records.

Everything in this package runs locally. It opens no network connection, needs
no account and talks to no hosted service.

## Install

    pip install .

Python 3.12 or newer. `cryptography` is installed automatically because the
signature path needs it.

## Verify an archive

    ogb-verify path/to/archive --public-key path/to/public.pem

The command prints the verification report as JSON and exits 0 only when the
report is valid. Every failure path is closed, and each cause has its own
issue code:

| Situation | Issue code | `signature` |
|---|---|---|
| key file missing or unparsable | `SIGNATURE_KEY_UNREADABLE` | `key-unreadable` |
| verifier dependency unavailable | `SIGNATURE_VERIFIER_UNAVAILABLE` | `verifier-unavailable` |
| signature file unreadable | `SIGNATURE_UNREADABLE` | `signature-unreadable` |
| signature does not match | `SIGNATURE_INVALID` | `invalid` |
| signature present, no key given | `SIGNATURE_KEY_REQUIRED` | `unchecked` |
| no signature, `allow_unsigned` off | `SIGNATURE_MISSING` | `absent` |

Only a real mismatch reports `SIGNATURE_INVALID`. `--allow-unsigned` accepts an
archive that carries no signature at all; it never turns a failed signature
into a pass.

From Python:

    from shared_schemas.archive import verify_archive

    report = verify_archive(archive_dir, public_key=key_path)
    report["valid"], report["signature"], report["issues"]

## What the report contains

| Key | Meaning |
|---|---|
| `valid` | `True` only when no issue was recorded |
| `issues` | list of `{code, detail, path}` records |
| `signature` | one of the values in the table above, plus `valid` and `allowed-unsigned` |
| `itemCount` | items the archive actually carries |
| `fileCount` | payload files the archive actually carries |
| `bytes` | total payload size |

## Conformance suite and fixtures

`shared_schemas/fixtures/` ships synthetic archives built from an empty public
catalog and from a single synthetic payload. The signing key was discarded
after the fixtures were produced, so only the public key is present. The
fixtures are verification vectors; they cannot mint new signatures.

    python -m pytest packages/shared_schemas/tests -q

A separate implementation can run the same suite against its own verifier. The
vectors pin the observable verdicts, not any internal code structure.

## Modules

- `archive` — create, verify and import `ogb-archive` v1
- `verify_cli` — the `ogb-verify` entry point
- `skill_md` — SKILL.md structure validation
- `usage_audit` — local audit event log

## Limits

A verification report states what was checked and what was not. It is not a
safety guarantee, not legal advice and not a production certification. The
licence terms of any item inside an archive remain that item's own.
