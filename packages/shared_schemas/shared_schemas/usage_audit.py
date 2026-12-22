"""Local-only, append-only actor/action/resource-hash audit events.

The chain detects edits to this ledger; it is not strong authentication, a
signature, authorisation, or evidence about private clones and offline copies.
Only non-sensitive operational metadata is accepted. The ledger and its lock
live outside the public site, by default under the ignored ``var/`` tree.
"""
from __future__ import annotations

import contextlib
import datetime as dt
import hashlib
import json
import os
import re
import tempfile
import time
import uuid
from pathlib import Path
from typing import Any, BinaryIO, Iterable, Iterator

FORMAT = "ogb-local-usage-audit-v1"
DASHBOARD_FORMAT = "ogb-local-usage-audit-dashboard-v1"
ZERO_SHA256 = "0" * 64
ROOT = Path(__file__).resolve().parents[3]
DEFAULT_LEDGER = ROOT / "var" / "usage-audit" / "events.jsonl"
DEFAULT_DASHBOARD = ROOT / "internal" / "web" / "assets" / "usage-audit.json"
MAX_EVENT_BYTES = 64 * 1024
MAX_LEDGER_BYTES = 128 * 1024 * 1024
# Windows refuses a handle while another writer holds the lock byte. The
# acquisition is retried a bounded number of times and then fails closed.
LOCK_ATTEMPTS = 60
LOCK_RETRY_SECONDS = 0.05
HASH_KINDS = frozenset({
    "metadata_record_sha256",
    "content_sha256",
    "skill_md_sha256",
    "archive_manifest_sha256",
    "license_text_sha256",
})
ACTOR_TYPES = frozenset({"unknown", "human", "agent", "service"})
DETAIL_KEYS = frozenset({
    "result_count", "status", "valid", "executed", "exit_code", "verification",
    "page", "per_page", "trust", "file_count",
})
SENSITIVE_KEYS = frozenset({
    "q", "query", "search", "token", "secret", "password", "authorization",
    "email", "ip", "ip_address", "path", "directory", "private_key", "api_key",
    "cookie", "session", "upstream_url", "source_url",
})
SAFE_ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_.:/-]{0,255}$")
ACTOR_ID = re.compile(r"^[a-z0-9][a-z0-9._:-]{0,127}$")
CLIENT_ID = re.compile(r"^[a-z0-9][a-z0-9._-]{0,63}$")
ACTION_ID = re.compile(r"^[a-z][a-z0-9_]*(?:\.[a-z][a-z0-9_]*)+$")
HEX_32 = re.compile(r"^[0-9a-f]{32}$")
SHA256 = re.compile(r"^[0-9a-f]{64}$")
EMAIL = re.compile(r"(?i)\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b")
IPV4 = re.compile(r"(?<![0-9.])(?:[0-9]{1,3}\.){3}[0-9]{1,3}(?![0-9.])")
SECRET = re.compile(r"(?i)(?:bearer\s+[a-z0-9._-]+|ghp_[a-z0-9]+|github_pat_[a-z0-9_]+|sk-[a-z0-9]{12,})")


class UsageAuditError(ValueError):
    """The audit event or existing chain is invalid; fail closed."""


def canonical_bytes(value: Any) -> bytes:
    try:
        text = json.dumps(
            value, ensure_ascii=False, sort_keys=True, separators=(",", ":"),
            allow_nan=False,
        )
    except (TypeError, ValueError) as exc:
        raise UsageAuditError("audit values must be finite JSON values") from exc
    return text.encode("utf-8")


def sha256_bytes(payload: bytes) -> str:
    return hashlib.sha256(payload).hexdigest()


def metadata_record_sha256(item: dict[str, Any]) -> str:
    """Digest a catalog record, explicitly not its binary content."""
    if not isinstance(item, dict):
        raise UsageAuditError("a metadata record must be an object")
    return sha256_bytes(canonical_bytes(item))


def ledger_path(path: str | os.PathLike[str] | None = None) -> Path:
    selected = path or os.environ.get("OGB_USAGE_AUDIT_PATH") or DEFAULT_LEDGER
    return Path(selected).expanduser().resolve()


def dashboard_path(path: str | os.PathLike[str] | None = None) -> Path:
    selected = path or os.environ.get("OGB_USAGE_AUDIT_DASHBOARD") or DEFAULT_DASHBOARD
    return Path(selected).expanduser().resolve()


def _reject_sensitive(value: Any, *, key: str = "") -> None:
    if key.casefold() in SENSITIVE_KEYS:
        raise UsageAuditError(f"sensitive audit field refused: {key}")
    if isinstance(value, dict):
        for child_key, child in value.items():
            if not isinstance(child_key, str):
                raise UsageAuditError("audit object keys must be strings")
            _reject_sensitive(child, key=child_key)
    elif isinstance(value, (list, tuple)):
        for child in value:
            _reject_sensitive(child)
    elif isinstance(value, str):
        if EMAIL.search(value) or IPV4.search(value) or SECRET.search(value):
            raise UsageAuditError("email, IP address or credential material refused")


def _text(value: Any, field: str, pattern: re.Pattern[str]) -> str:
    if not isinstance(value, str) or not pattern.fullmatch(value):
        raise UsageAuditError(f"invalid {field}")
    _reject_sensitive(value)
    return value


def _time_value(value: Any) -> dt.datetime:
    if not isinstance(value, str) or len(value) > 40:
        raise UsageAuditError("invalid occurred_at")
    try:
        parsed = dt.datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError as exc:
        raise UsageAuditError("invalid occurred_at") from exc
    if parsed.tzinfo is None or parsed.utcoffset() is None:
        raise UsageAuditError("occurred_at must include a timezone")
    return parsed


def _timestamp(value: Any) -> str:
    _time_value(value)
    return value


def _now() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="milliseconds").replace("+00:00", "Z")


def _actor(actor: dict[str, str] | None = None) -> dict[str, str]:
    selected = actor or {}
    return {
        "id": _text(
            selected.get("id") or os.environ.get("OGB_ACTOR_ID") or "local:anonymous",
            "actor.id", ACTOR_ID,
        ),
        "type": _text(
            selected.get("type") or os.environ.get("OGB_ACTOR_TYPE") or "unknown",
            "actor.type", re.compile(r"^(?:unknown|human|agent|service)$"),
        ),
    }


def _details(details: dict[str, Any] | None) -> dict[str, Any]:
    if details is None:
        return {}
    if not isinstance(details, dict) or not set(details) <= DETAIL_KEYS:
        raise UsageAuditError("audit details contain an unsupported field")
    _reject_sensitive(details)
    for key, value in details.items():
        if isinstance(value, str) and (len(value) > 80 or not re.fullmatch(r"[a-z0-9_.:-]+", value)):
            raise UsageAuditError(f"invalid detail string: {key}")
        if not isinstance(value, (str, int, bool, type(None))) or isinstance(value, float):
            raise UsageAuditError(f"invalid detail value: {key}")
    return dict(details)


def _subject(
    *, item_id: str, item_type: str, sha256: str, hash_kind: str,
    item_name: str | None = None,
) -> dict[str, str]:
    subject = {
        "item_id": _text(item_id, "subject.item_id", SAFE_ID),
        "item_type": _text(item_type, "subject.item_type", SAFE_ID),
        "sha256": _text(sha256, "subject.sha256", SHA256),
        "hash_kind": _text(hash_kind, "subject.hash_kind", re.compile(r"^[a-z0-9_]+$")),
    }
    if hash_kind not in HASH_KINDS:
        raise UsageAuditError("unsupported resource hash kind")
    if item_name is not None:
        if not isinstance(item_name, str) or not 0 < len(item_name) <= 160 or any(ord(c) < 32 for c in item_name):
            raise UsageAuditError("invalid subject.item_name")
        _reject_sensitive(item_name)
        subject["item_name"] = item_name
    return subject


def make_event(
    *, action: str, item_id: str, item_type: str, sha256: str, hash_kind: str,
    item_name: str | None = None, client: str | None = None,
    actor: dict[str, str] | None = None, details: dict[str, Any] | None = None,
    trace_id: str | None = None, event_id: str | None = None,
    occurred_at: str | None = None,
) -> dict[str, Any]:
    """Build an unsigned event; previous/current hashes are assigned on append."""
    event = {
        "format": FORMAT,
        "event_id": _text(event_id or uuid.uuid4().hex, "event_id", HEX_32),
        "occurred_at": _timestamp(occurred_at or _now()),
        "actor": _actor(actor),
        "client": _text(client or "ogb-local", "client", CLIENT_ID),
        "action": _text(action, "action", ACTION_ID),
        "subject": _subject(
            item_id=item_id, item_type=item_type, sha256=sha256,
            hash_kind=hash_kind, item_name=item_name,
        ),
        "trace_id": _text(trace_id or uuid.uuid4().hex, "trace_id", HEX_32),
        "details": _details(details),
        "previous_event_sha256": ZERO_SHA256,
    }
    event["event_sha256"] = event_digest(event)
    if len(canonical_bytes(event)) > MAX_EVENT_BYTES:
        raise UsageAuditError("audit event exceeds 64 KiB")
    return event


def event_digest(event: dict[str, Any]) -> str:
    payload = {key: value for key, value in event.items() if key != "event_sha256"}
    return sha256_bytes(canonical_bytes(payload))


def _validate_event(event: Any, expected_previous: str) -> None:
    if not isinstance(event, dict):
        raise UsageAuditError("every ledger line must contain an object")
    required = {
        "format", "event_id", "occurred_at", "actor", "client", "action",
        "subject", "trace_id", "details", "previous_event_sha256", "event_sha256",
    }
    if set(event) != required or event.get("format") != FORMAT:
        raise UsageAuditError("audit event shape or format drifted")
    _text(event["event_id"], "event_id", HEX_32)
    _timestamp(event["occurred_at"])
    if not isinstance(event["actor"], dict) or set(event["actor"]) != {"id", "type"}:
        raise UsageAuditError("invalid actor")
    _actor(event["actor"])
    _text(event["client"], "client", CLIENT_ID)
    _text(event["action"], "action", ACTION_ID)
    if not isinstance(event["subject"], dict):
        raise UsageAuditError("invalid subject")
    subject = event["subject"]
    if set(subject) - {"item_id", "item_type", "item_name", "sha256", "hash_kind"}:
        raise UsageAuditError("invalid subject fields")
    if not {"item_id", "item_type", "sha256", "hash_kind"} <= set(subject):
        raise UsageAuditError("incomplete subject")
    _subject(
        item_id=subject["item_id"], item_type=subject["item_type"],
        sha256=subject["sha256"], hash_kind=subject["hash_kind"],
        item_name=subject.get("item_name"),
    )
    _text(event["trace_id"], "trace_id", HEX_32)
    _details(event["details"])
    if event["previous_event_sha256"] != expected_previous:
        raise UsageAuditError("previous event hash does not match the chain")
    _text(event["previous_event_sha256"], "previous_event_sha256", SHA256)
    _text(event["event_sha256"], "event_sha256", SHA256)
    if event_digest(event) != event["event_sha256"]:
        raise UsageAuditError("event hash does not match its contents")
    if len(canonical_bytes(event)) > MAX_EVENT_BYTES:
        raise UsageAuditError("audit event exceeds 64 KiB")


def _read_verified(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    if not path.is_file() or path.stat().st_size > MAX_LEDGER_BYTES:
        raise UsageAuditError("audit ledger is missing, not a file, or too large")
    payload = path.read_bytes()
    if payload and not payload.endswith(b"\n"):
        raise UsageAuditError("audit ledger ends with a truncated event")
    events: list[dict[str, Any]] = []
    identifiers: set[str] = set()
    previous = ZERO_SHA256
    try:
        text = payload.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise UsageAuditError("audit ledger is not UTF-8") from exc
    for line in text.splitlines():
        if not line.strip():
            raise UsageAuditError("blank audit ledger lines are not allowed")
        try:
            event = json.loads(line)
        except json.JSONDecodeError as exc:
            raise UsageAuditError("audit ledger contains invalid JSON") from exc
        _validate_event(event, previous)
        if event["event_id"] in identifiers:
            raise UsageAuditError("duplicate audit event id")
        identifiers.add(event["event_id"])
        events.append(event)
        previous = event["event_sha256"]
    return events


def _acquire(lock_path: Path) -> BinaryIO:
    """Open and lock the lock file, retrying a bounded number of times.

    Windows refuses a handle while another writer holds the lock byte, which
    surfaced as a PermissionError inside a concurrent-append test. The retry is
    bounded and then fails closed with the last error, so a real permission
    problem is still reported rather than hidden.
    """
    last: OSError | None = None
    for _attempt in range(LOCK_ATTEMPTS):
        handle: BinaryIO | None = None
        try:
            handle = lock_path.open("a+b")
            handle.seek(0, os.SEEK_END)
            if handle.tell() == 0:
                handle.write(b"\0")
                handle.flush()
            handle.seek(0)
            if os.name == "nt":
                import msvcrt
                msvcrt.locking(handle.fileno(), msvcrt.LK_LOCK, 1)
            else:
                import fcntl
                fcntl.flock(handle.fileno(), fcntl.LOCK_EX)
            return handle
        except PermissionError as exc:
            last = exc
            if handle is not None:
                handle.close()
            time.sleep(LOCK_RETRY_SECONDS)
    raise last if last is not None else OSError("could not acquire the audit lock")


@contextlib.contextmanager
def _locked(path: Path) -> Iterator[None]:
    """Serialize writers on Windows and POSIX without third-party packages."""
    path.parent.mkdir(parents=True, exist_ok=True)
    handle = _acquire(path.with_name(path.name + ".lock"))
    try:
        yield
    finally:
        try:
            handle.seek(0)
            if os.name == "nt":
                import msvcrt
                msvcrt.locking(handle.fileno(), msvcrt.LK_UNLCK, 1)
            else:
                import fcntl
                fcntl.flock(handle.fileno(), fcntl.LOCK_UN)
        finally:
            handle.close()


def append_events(
    events: Iterable[dict[str, Any]], *, path: str | os.PathLike[str] | None = None,
) -> list[dict[str, Any]]:
    """Verify the complete old chain, then append one batch under a file lock."""
    selected = ledger_path(path)
    pending = list(events)
    if not pending:
        # A zero-result search writes no event, but must not hide a corrupted
        # ledger behind a successful response. Verify under the same writer
        # lock so a concurrent append cannot be mistaken for truncation.
        with _locked(selected):
            _read_verified(selected)
        return []
    with _locked(selected):
        existing = _read_verified(selected)
        previous = existing[-1]["event_sha256"] if existing else ZERO_SHA256
        identifiers = {event["event_id"] for event in existing}
        lines: list[bytes] = []
        written: list[dict[str, Any]] = []
        for source in pending:
            event = dict(source)
            event["previous_event_sha256"] = previous
            event["event_sha256"] = event_digest(event)
            _validate_event(event, previous)
            if event["event_id"] in identifiers:
                raise UsageAuditError("duplicate audit event id")
            line = canonical_bytes(event)
            if len(line) > MAX_EVENT_BYTES:
                raise UsageAuditError("audit event exceeds 64 KiB")
            identifiers.add(event["event_id"])
            previous = event["event_sha256"]
            lines.append(line + b"\n")
            written.append(event)
        new_bytes = sum(map(len, lines))
        old_size = selected.stat().st_size if selected.exists() else 0
        if old_size + new_bytes > MAX_LEDGER_BYTES:
            raise UsageAuditError("audit ledger exceeds 128 MiB")
        with selected.open("ab") as handle:
            handle.writelines(lines)
            handle.flush()
            os.fsync(handle.fileno())
        return written


def record_event(event: dict[str, Any], *, path: str | os.PathLike[str] | None = None) -> dict[str, Any]:
    return append_events([event], path=path)[0]


def record_usage(
    *, action: str, item_id: str, item_type: str, sha256: str, hash_kind: str,
    item_name: str | None = None, client: str | None = None,
    actor: dict[str, str] | None = None, details: dict[str, Any] | None = None,
    trace_id: str | None = None, path: str | os.PathLike[str] | None = None,
) -> dict[str, Any]:
    event = make_event(
        action=action, item_id=item_id, item_type=item_type, sha256=sha256,
        hash_kind=hash_kind, item_name=item_name, client=client, actor=actor,
        details=details, trace_id=trace_id,
    )
    return record_event(event, path=path)


def read_events(*, path: str | os.PathLike[str] | None = None) -> list[dict[str, Any]]:
    return _read_verified(ledger_path(path))


def verify_ledger(*, path: str | os.PathLike[str] | None = None) -> dict[str, Any]:
    selected = ledger_path(path)
    try:
        events = _read_verified(selected)
    except (OSError, UsageAuditError) as exc:
        return {
            "format": FORMAT, "valid": False, "eventCount": 0,
            "headSha256": None, "error": str(exc),
        }
    return {
        "format": FORMAT, "valid": True, "eventCount": len(events),
        "headSha256": events[-1]["event_sha256"] if events else ZERO_SHA256,
        "error": None,
    }


def query_events(
    *, actor: str = "", action: str = "", item: str = "", sha256: str = "",
    since: str = "", until: str = "", limit: int = 100,
    path: str | os.PathLike[str] | None = None,
) -> list[dict[str, Any]]:
    if not isinstance(limit, int) or isinstance(limit, bool) or not 1 <= limit <= 5000:
        raise UsageAuditError("limit must be between 1 and 5000")
    start = _time_value(since) if since else None
    end = _time_value(until) if until else None
    if start and end and start > end:
        raise UsageAuditError("since must not be later than until")
    events = _read_verified(ledger_path(path))
    selected = [
        event for event in events
        if (not actor or event["actor"]["id"] == actor)
        and (not action or event["action"] == action)
        and (not item or event["subject"]["item_id"] == item)
        and (not sha256 or event["subject"]["sha256"] == sha256.lower())
        and (not start or _time_value(event["occurred_at"]) >= start)
        and (not end or _time_value(event["occurred_at"]) <= end)
    ]
    return selected[-limit:]


def dashboard_snapshot(
    *, path: str | os.PathLike[str] | None = None, event_limit: int = 1000,
) -> dict[str, Any]:
    if not isinstance(event_limit, int) or isinstance(event_limit, bool) or not 1 <= event_limit <= 5000:
        raise UsageAuditError("event_limit must be between 1 and 5000")
    events = _read_verified(ledger_path(path))
    recent = events[-event_limit:]
    actors = sorted({event["actor"]["id"] for event in events})
    items = sorted({(event["subject"]["item_type"], event["subject"]["item_id"]) for event in events})
    actions: dict[str, int] = {}
    clients: dict[str, int] = {}
    for event in events:
        actions[event["action"]] = actions.get(event["action"], 0) + 1
        clients[event["client"]] = clients.get(event["client"], 0) + 1
    return {
        "format": DASHBOARD_FORMAT,
        "generatedAt": _now(),
        "scope": {
            "localEventsOnly": True,
            "privateClonesObservable": False,
            "offlineCopiesObservable": False,
            "strongAuthentication": False,
            "publicCatalogTotal": 0,
        },
        "chain": {
            "valid": True,
            "eventCount": len(events),
            "headSha256": events[-1]["event_sha256"] if events else ZERO_SHA256,
        },
        "counts": {
            "actors": len(actors), "items": len(items),
            "actions": len(actions), "clients": len(clients),
        },
        "facets": {"actions": actions, "clients": clients},
        "events": list(reversed(recent)),
    }


def render_dashboard(
    *, path: str | os.PathLike[str] | None = None,
    output: str | os.PathLike[str] | None = None, event_limit: int = 1000,
) -> dict[str, Any]:
    snapshot = dashboard_snapshot(path=path, event_limit=event_limit)
    target = dashboard_path(output)
    target.parent.mkdir(parents=True, exist_ok=True)
    payload = canonical_bytes(snapshot) + b"\n"
    with tempfile.NamedTemporaryFile(dir=target.parent, prefix=target.name + ".", delete=False) as handle:
        temporary = Path(handle.name)
        handle.write(payload)
        handle.flush()
        os.fsync(handle.fileno())
    os.replace(temporary, target)
    return snapshot
