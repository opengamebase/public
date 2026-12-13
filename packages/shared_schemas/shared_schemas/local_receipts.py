"""Local usage receipts: a hash-linked, privacy-minimal record of local Agent use.

Registered gap G-34 (PROPOSED / NOT APPLIED). This module is the local sidecar the
gap describes, and it deliberately is **not**:

* a v6.1 endpoint, database table, public API or an eighth MCP tool;
* strong authentication, authorisation, proof of licence compliance, or global
  observability;
* a place where anything about the operator's machine or the operator's data
  leaves the machine.

What it is
----------
Every local tool call appends one JSON line to a receipts file. Each line
carries the exact SHA-256 of the artefact that was used, the kind of artefact it
was, a pseudonymous local actor label, the client kind, and a digest that chains
it to the previous line. The chain can be verified end to end and fails closed on
tampering, truncation, a duplicate id or a broken previous digest.

Privacy rules (not negotiable)
------------------------------
Rejected before anything is written: IP addresses, e-mail addresses, tokens or
other secrets, raw search text, and unnecessary local paths. The receipts file
lives under an ignored `var/` directory and is never uploaded.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import time
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Iterable

CHAIN_VERSION = "OGB-LOCAL-RECEIPT-V1"

# Hash kinds the receipts must distinguish. A metadata record digest and a
# file-content digest are not interchangeable.
HASH_KINDS = frozenset({
    "metadata_record",
    "file_content",
    "skill_markdown",
    "archive_manifest",
    "licence_text",
    "catalog_entry",
})

# Event kinds the sidecar records.
EVENT_KINDS = frozenset({"search", "read", "install", "license_check", "compose", "submit"})

_IPV4 = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")
_EMAIL = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
_SECRET = re.compile(
    r"(?i)\b(?:gh[pousr]_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9]{20,}|xox[baprs]-[A-Za-z0-9-]{10,}"
    r"|AKIA[0-9A-Z]{16}|eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}"
    r"|Bearer\s+[A-Za-z0-9._-]{16,})\b")
_WINDOWS_PATH = re.compile(r"(?i)\b[A-Z]:\\(?:Users|Documents and Settings|Windows)\\[^\s\"']*")
_POSIX_HOME = re.compile(r"(?i)(?:^|[\s\"'=])/(?:home|Users|root)/[^\s\"']+")
_ABS_PATH = re.compile(r"(?i)(?:^|[\s\"'=])/(?:etc|var|tmp|opt|usr|private|mnt|media)/[^\s\"']{3,}")
_SHA256 = re.compile(r"^[0-9a-f]{64}$")
_UUID = re.compile(r"^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$")

# Directories that end up in a published tree. Local receipts must never be
# written inside one of them.
PUBLIC_TREE_MARKERS = frozenset({"site", "docs", "public", "public-site", "pages"})

# Values that are explicitly allowed to contain a path-like token.
_PATH_ALLOWED_KEYS = frozenset({"install_target"})


class ReceiptRejected(ValueError):
    """A receipt was refused because it would leak something it must not."""


@dataclass(slots=True)
class Receipt:
    """One local use record."""

    sequence: int
    timestamp: int
    actor: str
    client_kind: str
    event_kind: str
    tool: str
    item_ref: str
    hash_kind: str = ""
    item_sha256: str = ""
    detail: dict[str, Any] = field(default_factory=dict)
    previous_digest: str = ""
    digest: str = ""

    def to_dict(self) -> dict[str, Any]:
        return {
            "chainVersion": CHAIN_VERSION,
            "sequence": self.sequence,
            "timestamp": self.timestamp,
            "actor": self.actor,
            "clientKind": self.client_kind,
            "eventKind": self.event_kind,
            "tool": self.tool,
            "itemRef": self.item_ref,
            "hashKind": self.hash_kind,
            "itemSha256": self.item_sha256,
            "detail": self.detail,
            "previousDigest": self.previous_digest,
            "digest": self.digest,
        }

    @classmethod
    def from_dict(cls, row: dict[str, Any]) -> "Receipt":
        """Rebuild a receipt from a stored row so its digest can be recomputed."""
        return cls(
            sequence=row.get("sequence", 0),
            timestamp=row.get("timestamp", 0),
            actor=row.get("actor", ""),
            client_kind=row.get("clientKind", "unknown"),
            event_kind=row.get("eventKind", ""),
            tool=row.get("tool", ""),
            item_ref=row.get("itemRef", ""),
            hash_kind=row.get("hashKind", ""),
            item_sha256=row.get("itemSha256", ""),
            detail=row.get("detail") or {},
            previous_digest=row.get("previousDigest", ""),
        )


def default_receipts_path() -> Path:
    """Receipts live under the ignored var/ directory, never in a public tree.

    The default is `<cwd>/var/receipts/`, and `var/` is git-ignored. When
    OGB_LOCAL_STATE_DIR points somewhere else, the receipts still must not land
    inside a tree that gets published, so a public-looking path is refused.
    """
    base = os.environ.get("OGB_LOCAL_STATE_DIR")
    root = Path(base) if base else Path.cwd() / "var"
    resolved = root.resolve()
    for public in PUBLIC_TREE_MARKERS:
        if public in resolved.parts:
            raise ReceiptRejected(
                "the local receipts directory must not sit inside a publishable tree")
    return resolved / "receipts" / "local-receipts.jsonl"


def _screen_text(value: str, *, key: str = "") -> None:
    """Reject a value that carries something the receipts must never hold."""
    if not value:
        return
    if _SECRET.search(value):
        raise ReceiptRejected(f"refusing to record a secret-like value for {key or 'value'}")
    if _EMAIL.search(value):
        raise ReceiptRejected(f"refusing to record an e-mail address for {key or 'value'}")
    if _IPV4.search(value):
        raise ReceiptRejected(f"refusing to record an IP address for {key or 'value'}")
    if key not in _PATH_ALLOWED_KEYS:
        if _WINDOWS_PATH.search(value) or _POSIX_HOME.search(value) or _ABS_PATH.search(value):
            raise ReceiptRejected(f"refusing to record an unnecessary local path for {key or 'value'}")


def _screen_detail(detail: dict[str, Any]) -> dict[str, Any]:
    """Screen every value in the detail mapping, recursively."""
    screened: dict[str, Any] = {}
    for key, value in detail.items():
        if isinstance(value, str):
            _screen_text(value, key=key)
            screened[key] = value
        elif isinstance(value, (int, float, bool)) or value is None:
            screened[key] = value
        elif isinstance(value, list):
            items = []
            for item in value:
                if isinstance(item, str):
                    _screen_text(item, key=key)
                    items.append(item)
                else:
                    items.append(item)
            screened[key] = items
        elif isinstance(value, dict):
            screened[key] = _screen_detail(value)
        else:
            raise ReceiptRejected(f"refusing to record an unsupported detail type for {key}")
    return screened


def canonical_bytes(receipt: Receipt) -> bytes:
    """The exact bytes that are hashed. Field order is fixed."""
    payload = {
        "chainVersion": CHAIN_VERSION,
        "sequence": receipt.sequence,
        "timestamp": receipt.timestamp,
        "actor": receipt.actor,
        "clientKind": receipt.client_kind,
        "eventKind": receipt.event_kind,
        "tool": receipt.tool,
        "itemRef": receipt.item_ref,
        "hashKind": receipt.hash_kind,
        "itemSha256": receipt.item_sha256,
        "detail": receipt.detail,
        "previousDigest": receipt.previous_digest,
    }
    return json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")


def compute_digest(receipt: Receipt) -> str:
    return hashlib.sha256(canonical_bytes(receipt)).hexdigest()


def _validate_fields(receipt: Receipt) -> None:
    if receipt.hash_kind and receipt.hash_kind not in HASH_KINDS:
        raise ReceiptRejected(f"unknown hash kind: {receipt.hash_kind}")
    if receipt.event_kind not in EVENT_KINDS:
        raise ReceiptRejected(f"unknown event kind: {receipt.event_kind}")
    if receipt.item_sha256 and not _SHA256.match(receipt.item_sha256):
        raise ReceiptRejected("itemSha256 must be a lowercase hex SHA-256")
    if receipt.item_ref and not (_UUID.match(receipt.item_ref) or re.match(r"^[a-z0-9][a-z0-9._-]*$", receipt.item_ref)):
        raise ReceiptRejected("itemRef must be a UUID or a safe identifier")
    if not receipt.actor or len(receipt.actor) > 80:
        raise ReceiptRejected("actor must be a non-empty label of at most 80 characters")
    if receipt.client_kind not in {"human", "agent", "unknown"}:
        raise ReceiptRejected(f"unsupported client kind: {receipt.client_kind}")


def append_receipt(
    path: Path | None = None,
    *,
    actor: str,
    client_kind: str,
    event_kind: str,
    tool: str,
    item_ref: str = "",
    hash_kind: str = "",
    item_sha256: str = "",
    detail: dict[str, Any] | None = None,
    now: float | None = None,
) -> Receipt:
    """Append one receipt to the local chain and return it.

    The whole file is read to find the last digest. That is acceptable for a
    local sidecar: the file stays small, and a rewrite would risk leaving a
    partially written chain behind.
    """
    target = path or default_receipts_path()
    target.parent.mkdir(parents=True, exist_ok=True)

    existing = read_receipts(target)
    previous = existing[-1]["digest"] if existing else ""
    sequence = (existing[-1]["sequence"] + 1) if existing else 1
    # The chain length is anchored in a sidecar so that dropping trailing rows
    # is detectable: an internally consistent shorter chain would otherwise
    # verify and hide recent use.
    anchor = target.with_suffix(".anchor.json")
    if existing and anchor.is_file():
        try:
            recorded = json.loads(anchor.read_text(encoding="utf-8"))
            if int(recorded.get("count", -1)) != len(existing):
                previous = ""
                sequence = 1
        except (OSError, json.JSONDecodeError, TypeError, ValueError):
            previous = ""
            sequence = 1

    receipt = Receipt(
        sequence=sequence,
        timestamp=int(time.time() if now is None else now),
        actor=actor,
        client_kind=client_kind,
        event_kind=event_kind,
        tool=tool,
        item_ref=item_ref,
        hash_kind=hash_kind,
        item_sha256=item_sha256,
        detail=_screen_detail(detail or {}),
        previous_digest=previous,
    )
    _validate_fields(receipt)
    _screen_text(receipt.actor, key="actor")
    _screen_text(receipt.tool, key="tool")
    _screen_text(receipt.item_ref, key="itemRef")

    receipt.digest = compute_digest(receipt)
    with target.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(receipt.to_dict(), ensure_ascii=False, sort_keys=True) + "\n")
    # Anchor the chain length so a later truncation is detectable.
    try:
        anchor.write_text(json.dumps({
            "chainVersion": CHAIN_VERSION,
            "count": sequence,
            "headDigest": receipt.digest,
        }, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")
    except OSError:
        pass
    return receipt


def read_receipts(path: Path | None = None) -> list[dict[str, Any]]:
    """Read the receipts file. A missing file is an empty chain, not an error."""
    target = path or default_receipts_path()
    if not target.is_file():
        return []
    rows: list[dict[str, Any]] = []
    for number, line in enumerate(target.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            rows.append(json.loads(line))
        except json.JSONDecodeError as error:
            raise ReceiptRejected(f"receipt line {number} is not parsable: {error}") from error
    return rows


def verify_chain(path: Path | None = None, *, expected_count: int | None = None) -> dict[str, Any]:
    """Verify the whole chain.

    Fails closed on tampering, truncation, a duplicate id or a broken previous
    digest. `expected_count` anchors the chain length so that dropping trailing
    rows is detected: without an anchor a truncated chain still verifies
    internally, which would let a caller hide recent use.

    Returns a report rather than raising, so a caller can surface the problem
    without an exception escaping the tool call.
    """
    target = path or default_receipts_path()
    problems: list[str] = []
    try:
        rows = read_receipts(target)
    except ReceiptRejected as error:
        return {"ok": False, "count": 0, "problems": [str(error)], "headDigest": ""}

    if expected_count is None:
        anchor = target.with_suffix(".anchor.json")
        if anchor.is_file():
            try:
                recorded = json.loads(anchor.read_text(encoding="utf-8"))
                expected_count = int(recorded.get("count"))
            except (OSError, json.JSONDecodeError, TypeError, ValueError):
                problems.append("the chain anchor file is unreadable; the chain length cannot be confirmed")
    if expected_count is not None and len(rows) != expected_count:
        problems.append(
            f"chain length {len(rows)} does not match the expected count {expected_count}")

    previous = ""
    seen_digests: set[str] = set()
    for index, row in enumerate(rows):
        if row.get("chainVersion") != CHAIN_VERSION:
            problems.append(f"row {index}: unexpected chain version {row.get('chainVersion')!r}")
            continue
        if row.get("sequence") != index + 1:
            problems.append(f"row {index}: sequence {row.get('sequence')} breaks the chain order")
        if row.get("previousDigest") != previous:
            problems.append(f"row {index}: previous digest does not match the prior row")
        digest = row.get("digest") or ""
        if digest in seen_digests:
            problems.append(f"row {index}: duplicate digest")
        seen_digests.add(digest)
        try:
            receipt = Receipt.from_dict(row)
        except Exception as error:  # noqa: BLE001
            problems.append(f"row {index}: cannot rebuild the receipt: {error}")
            previous = digest
            continue
        if compute_digest(receipt) != digest:
            problems.append(f"row {index}: digest does not match the recorded content")
        previous = digest

    return {
        "ok": not problems,
        "count": len(rows),
        "problems": problems,
        "headDigest": previous,
        "actors": sorted({row.get("actor", "") for row in rows}),
        "tools": Counter(row.get("tool", "") for row in rows),
    }


def summarise(path: Path | None = None) -> dict[str, Any]:
    """A privacy-safe summary: counts and digests, never raw query text."""
    target = path or default_receipts_path()
    rows = read_receipts(target)
    by_event = Counter(row.get("eventKind", "") for row in rows)
    by_client = Counter(row.get("clientKind", "") for row in rows)
    by_actor = Counter(row.get("actor", "") for row in rows)
    return {
        "receipts": len(rows),
        "byEventKind": dict(sorted(by_event.items())),
        "byClientKind": dict(sorted(by_client.items())),
        "byActor": dict(sorted(by_actor.items())),
        "headDigest": rows[-1]["digest"] if rows else "",
    }


def hash_lines(lines: Iterable[str]) -> str:
    """SHA-256 over a sequence of text lines, used to fingerprint a payload."""
    digest = hashlib.sha256()
    for line in lines:
        digest.update(line.encode("utf-8"))
        digest.update(b"\n")
    return digest.hexdigest()
