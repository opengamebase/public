# Synthetic fixtures

These archives are synthetic. They were built from a single synthetic payload,
signed with a throwaway Ed25519 key that was discarded after generation. Only
the public key is present, at `keys/public.pem`.

They are verification vectors. They cannot mint new signatures, and they carry
no real work, no real author and no real upstream source.

| Directory | Contents |
|---|---|
| `signed-one-item` | signed archive with 1 item and 1 payload file |
| `unsigned-one-item` | same shape, with no signature file |

The `sourceSite` recorded in each manifest is `http://127.0.0.1:8000`, a
loopback placeholder. It is not a claim that any service was running.

A zero-item archive is not shipped, because it necessarily produces empty
`attestations.jsonl` and `files.index.jsonl`, and the public snapshot builder
rejects empty source files. The conformance suite builds that vector in a
temporary directory instead.

To build your own fixtures, generate a fresh Ed25519 key pair and call
`shared_schemas.archive.create_archive` with your own catalog.
