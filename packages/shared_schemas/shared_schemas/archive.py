"""Shared ogb-archive v1 creation, verification and local migration logic."""
from __future__ import annotations

import base64
import copy
import hashlib
import json
import re
import shutil
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ARCHIVE_FORMAT = "ogb-archive"
ARCHIVE_VERSION = 1
MANIFEST_NAME = "manifest.json"
SIGNATURE_NAME = "manifest.json.sig"
REQUIRED_MANIFEST_FIELDS = {
    "format", "version", "exportedAt", "sourceSite", "sourceSiteId",
    "instanceKeyId", "counts", "bytes", "filters", "chunks", "licenseNotice",
}
REQUIRED_FILE_FIELDS = {"sha256", "ownerType", "ownerId", "originalName", "contentType", "sizeBytes"}
FORBIDDEN_KEYS = {
    "email", "access_token_cipher", "key_hash", "secret_cipher",
    "webhook_secret", "signature", "authorization_ref",
}
EMAIL_RE = re.compile(r"(?<![\w.+-])[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}(?![\w.-])", re.I)


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _json_bytes(value: Any) -> bytes:
    return (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode("utf-8")


def _json_line(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n"


def _safe_join(root: Path, relative: str) -> Path:
    if not relative or Path(relative).is_absolute() or ".." in Path(relative).parts:
        raise ValueError(f"Unsafe archive path: {relative!r}")
    candidate = (root / relative).resolve()
    if root.resolve() not in candidate.parents:
        raise ValueError(f"Archive path escapes root: {relative!r}")
    return candidate


def _scan_forbidden(value: Any, trail: str = "") -> list[str]:
    found: list[str] = []
    if isinstance(value, dict):
        for key, child in value.items():
            location = f"{trail}.{key}" if trail else str(key)
            if str(key).lower() in FORBIDDEN_KEYS:
                found.append(location)
            found.extend(_scan_forbidden(child, location))
    elif isinstance(value, list):
        for index, child in enumerate(value):
            found.extend(_scan_forbidden(child, f"{trail}[{index}]"))
    return found


def _issue(issues: list[dict[str, str]], code: str, message: str, path: str = "") -> None:
    issues.append({"code": code, "message": message, "path": path})


def verify_archive(directory: Path, *, public_key: Path | None = None, allow_unsigned: bool = False) -> dict[str, Any]:
    root = directory.expanduser().resolve()
    issues: list[dict[str, str]] = []
    signature_status = "absent"
    if not root.is_dir():
        return {"valid": False, "issues": [{"code": "ARCHIVE_NOT_FOUND", "message": str(root), "path": ""}]}
    manifest_path = root / MANIFEST_NAME
    if not manifest_path.is_file():
        return {"valid": False, "issues": [{"code": "MANIFEST_MISSING", "message": MANIFEST_NAME, "path": MANIFEST_NAME}]}
    try:
        manifest_bytes = manifest_path.read_bytes()
        manifest = json.loads(manifest_bytes)
    except (OSError, json.JSONDecodeError) as exc:
        return {"valid": False, "issues": [{"code": "MANIFEST_INVALID", "message": str(exc), "path": MANIFEST_NAME}]}
    if not isinstance(manifest, dict):
        return {"valid": False, "issues": [{"code": "MANIFEST_INVALID", "message": "manifest must be an object", "path": MANIFEST_NAME}]}
    missing = sorted(REQUIRED_MANIFEST_FIELDS - set(manifest))
    for field in missing:
        _issue(issues, "MANIFEST_FIELD_MISSING", field, MANIFEST_NAME)
    if manifest.get("format") != ARCHIVE_FORMAT or manifest.get("version") != ARCHIVE_VERSION:
        _issue(issues, "ARCHIVE_VERSION_UNSUPPORTED", "Expected ogb-archive version 1", MANIFEST_NAME)
    for required in ("files.index.jsonl", "attestations.jsonl", "README.txt"):
        if not (root / required).is_file():
            _issue(issues, "ARCHIVE_PART_MISSING", required, required)
    for forbidden in _scan_forbidden(manifest):
        _issue(issues, "FORBIDDEN_FIELD", forbidden, MANIFEST_NAME)

    chunks = manifest.get("chunks")
    if not isinstance(chunks, list):
        _issue(issues, "CHUNKS_INVALID", "chunks must be an array", MANIFEST_NAME)
        chunks = []
    item_count = 0
    seen_item_ids: set[str] = set()
    for chunk in chunks:
        if not isinstance(chunk, dict) or not {"name", "sha256", "bytes"} <= set(chunk):
            _issue(issues, "CHUNK_INVALID", "name, sha256 and bytes are required")
            continue
        try:
            path = _safe_join(root, str(chunk["name"]))
            if not path.is_file():
                _issue(issues, "CHUNK_MISSING", str(chunk["name"]), str(chunk["name"]))
                continue
            if sha256_file(path) != chunk["sha256"] or path.stat().st_size != chunk["bytes"]:
                _issue(issues, "CHUNK_HASH_MISMATCH", str(chunk["name"]), str(chunk["name"]))
            for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
                if not line.strip():
                    continue
                location = f"{chunk['name']}:{line_number}"
                try:
                    item = json.loads(line)
                except json.JSONDecodeError as exc:
                    _issue(issues, "CHUNK_ITEM_INVALID", str(exc), location)
                    continue
                item_id = item.get("id") if isinstance(item, dict) else None
                if (not isinstance(item_id, str) or not item_id.strip()
                        or _type(item) not in {"game", "asset", "skill", "addon"}):
                    _issue(issues, "CHUNK_ITEM_INVALID", "Each item requires a string id and valid itemType", location)
                    continue
                if item_id in seen_item_ids:
                    _issue(issues, "CHUNK_ITEM_INVALID", f"Duplicate item id: {item_id}", location)
                    continue
                seen_item_ids.add(item_id)
                item_count += 1
                for forbidden in _scan_forbidden(item):
                    _issue(issues, "FORBIDDEN_FIELD", forbidden, location)
        except (OSError, ValueError, json.JSONDecodeError) as exc:
            _issue(issues, "CHUNK_READ_ERROR", str(exc), str(chunk.get("name")))

    attestation_path = root / "attestations.jsonl"
    seen_attestation_owners: set[str] = set()
    if attestation_path.is_file():
        try:
            for line_number, line in enumerate(attestation_path.read_text(encoding="utf-8").splitlines(), 1):
                if not line.strip():
                    continue
                location = f"attestations.jsonl:{line_number}"
                try:
                    row = json.loads(line)
                except json.JSONDecodeError as exc:
                    _issue(issues, "ATTESTATION_INVALID", str(exc), location)
                    continue
                owner_id = row.get("ownerId") if isinstance(row, dict) else None
                if not isinstance(owner_id, str) or not owner_id.strip():
                    _issue(issues, "ATTESTATION_INVALID", "Each attestation requires a string ownerId", location)
                    continue
                if owner_id in seen_attestation_owners:
                    _issue(issues, "ATTESTATION_INVALID", f"Duplicate ownerId: {owner_id}", location)
                    continue
                seen_attestation_owners.add(owner_id)
                for forbidden in _scan_forbidden(row):
                    _issue(issues, "FORBIDDEN_FIELD", forbidden, location)
        except (OSError, ValueError) as exc:
            _issue(issues, "ATTESTATION_INVALID", str(exc), "attestations.jsonl")

    file_count = 0
    total_bytes = 0
    seen_hashes: set[str] = set()
    index_path = root / "files.index.jsonl"
    if index_path.is_file():
        try:
            lines = index_path.read_text(encoding="utf-8").splitlines()
        except (OSError, ValueError) as exc:
            _issue(issues, "FILE_INDEX_INVALID", str(exc), "files.index.jsonl")
            lines = []
        for line_number, line in enumerate(lines, 1):
            if not line.strip():
                continue
            location = f"files.index.jsonl:{line_number}"
            try:
                entry = json.loads(line)
                if not isinstance(entry, dict) or REQUIRED_FILE_FIELDS - set(entry):
                    _issue(issues, "FILE_INDEX_FIELDS_MISSING", location, location)
                    continue
                for forbidden in _scan_forbidden(entry):
                    _issue(issues, "FORBIDDEN_FIELD", forbidden, location)
                digest = str(entry["sha256"])
                if not re.fullmatch(r"[0-9a-f]{64}", digest) or digest in seen_hashes:
                    _issue(issues, "FILE_HASH_INVALID", digest, location)
                    continue
                seen_hashes.add(digest)
                payload = _safe_join(root, f"files/{digest}.bin")
                if not payload.is_file():
                    _issue(issues, "FILE_MISSING", digest, location)
                    continue
                actual_size = payload.stat().st_size
                if sha256_file(payload) != digest or actual_size != entry["sizeBytes"]:
                    _issue(issues, "FILE_HASH_MISMATCH", digest, location)
                file_count += 1
                total_bytes += actual_size
            except (OSError, ValueError, json.JSONDecodeError) as exc:
                _issue(issues, "FILE_INDEX_INVALID", str(exc), location)

    for field, filename in (("filesIndexSha256", "files.index.jsonl"), ("attestationsSha256", "attestations.jsonl")):
        expected = manifest.get(field)
        auxiliary = root / filename
        if expected and auxiliary.is_file() and sha256_file(auxiliary) != expected:
            _issue(issues, "AUXILIARY_HASH_MISMATCH", field, filename)
        elif (root / SIGNATURE_NAME).is_file() and not expected:
            _issue(issues, "AUXILIARY_HASH_MISSING", field, MANIFEST_NAME)

    for text_path in root.rglob("*"): 
        if text_path.is_file() and text_path.suffix in {".json", ".jsonl", ".txt"}:
            text = text_path.read_text(encoding="utf-8", errors="replace")
            if EMAIL_RE.search(text) or "PRIVATE KEY-----" in text:
                _issue(issues, "SENSITIVE_CONTENT", text_path.relative_to(root).as_posix())

    signature_path = root / SIGNATURE_NAME
    if signature_path.is_file():
        signature_status = "unchecked"
        if public_key is None:
            _issue(issues, "SIGNATURE_KEY_REQUIRED", "An Ed25519 public key is required", SIGNATURE_NAME)
        else:
            try:
                from cryptography.hazmat.primitives.serialization import load_pem_public_key
            except Exception as exc:
                signature_status = "verifier-unavailable"
                _issue(issues, "SIGNATURE_VERIFIER_UNAVAILABLE", type(exc).__name__, SIGNATURE_NAME)
            else:
                try:
                    key = load_pem_public_key(public_key.read_bytes())
                except Exception as exc:
                    signature_status = "key-unreadable"
                    _issue(issues, "SIGNATURE_KEY_UNREADABLE", type(exc).__name__, SIGNATURE_NAME)
                else:
                    try:
                        encoded = signature_path.read_text(encoding="ascii").strip()
                        signature = base64.urlsafe_b64decode(encoded + "=" * (-len(encoded) % 4))
                    except Exception as exc:
                        signature_status = "signature-unreadable"
                        _issue(issues, "SIGNATURE_UNREADABLE", type(exc).__name__, SIGNATURE_NAME)
                    else:
                        try:
                            key.verify(signature, manifest_bytes)  # type: ignore[attr-defined]
                            signature_status = "valid"
                        except Exception as exc:
                            signature_status = "invalid"
                            _issue(issues, "SIGNATURE_INVALID", type(exc).__name__, SIGNATURE_NAME)
    elif not allow_unsigned:
        _issue(issues, "SIGNATURE_MISSING", "Unsigned archive requires explicit allow_unsigned", SIGNATURE_NAME)
    else:
        signature_status = "allowed-unsigned"

    counts = manifest.get("counts") if isinstance(manifest.get("counts"), dict) else {}
    if counts.get("files") != file_count:
        _issue(issues, "FILE_COUNT_MISMATCH", f"manifest={counts.get('files')} actual={file_count}", MANIFEST_NAME)
    if manifest.get("bytes") != total_bytes:
        _issue(issues, "BYTE_COUNT_MISMATCH", f"manifest={manifest.get('bytes')} actual={total_bytes}", MANIFEST_NAME)
    try:
        declared_items = sum(int(counts.get(kind, 0)) for kind in ("games", "assets", "skills", "addons"))
    except (TypeError, ValueError) as exc:
        declared_items = -1
        _issue(issues, "ITEM_COUNT_INVALID", str(exc), MANIFEST_NAME)
    if declared_items != item_count:
        _issue(issues, "ITEM_COUNT_MISMATCH", f"manifest={declared_items} actual={item_count}", MANIFEST_NAME)
    return {
        "valid": not issues, "issues": issues, "signature": signature_status,
        "itemCount": item_count, "fileCount": file_count, "bytes": total_bytes,
    }


def create_archive(
    catalog_path: Path,
    output_dir: Path,
    *,
    source_site: str,
    source_site_id: str,
    instance_key_id: str,
    private_key: Path | None = None,
) -> dict[str, Any]:
    catalog_path = catalog_path.expanduser().resolve()
    output_dir = output_dir.expanduser().resolve()
    catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
    if catalog.get("format") != "ogb-public-catalog-v1" or not isinstance(catalog.get("items"), list):
        raise ValueError("Catalog must use ogb-public-catalog-v1 with an items array")
    source_site_id = str(uuid.UUID(source_site_id))
    if not source_site.startswith(("http://", "https://")) or "ogb.example" in source_site:
        raise ValueError("source_site must be a real configured HTTP(S) URL")
    if output_dir.exists() and any(output_dir.iterdir()):
        raise FileExistsError(f"Refusing to export into a non-empty directory: {output_dir}")
    (output_dir / "items").mkdir(parents=True, exist_ok=True)
    (output_dir / "files").mkdir(exist_ok=True)

    approved: list[dict[str, Any]] = []
    for raw in catalog["items"]:
        if not isinstance(raw, dict):
            raise ValueError("Every catalog item must be an object")
        if raw.get("status", "approved") != "approved" or raw.get("deletedAt") or raw.get("deleted_at"):
            continue
        if not raw.get("id") or _type(raw) not in {"game", "asset", "skill", "addon"}:
            raise ValueError("Approved items require id and itemType game/asset/skill/addon")
        approved.append(copy.deepcopy(raw))

    exported_at = datetime.now(timezone.utc).isoformat()
    counts = {"games": 0, "assets": 0, "skills": 0, "addons": 0, "files": 0}
    chunks: list[dict[str, Any]] = []
    file_index: list[dict[str, Any]] = []
    attestations: list[dict[str, Any]] = []
    exported_hashes: set[str] = set()
    payload_hash_cache: dict[tuple[Path, str, int, int, int], str] = {}
    total_bytes = 0
    for kind in ("game", "asset", "skill", "addon"):
        rows = [item for item in approved if _type(item) == kind]
        counts[kind + "s"] = len(rows)
        if not rows:
            continue
        chunk_name = f"items/{kind}.part-001.jsonl"
        chunk_path = output_dir / chunk_name
        with chunk_path.open("w", encoding="utf-8", newline="\n") as handle:
            for item in rows:
                attestation = item.pop("attestation", None)
                if isinstance(attestation, dict):
                    public_attestation = {k: v for k, v in attestation.items() if k not in {"signature", "authorization_ref"}}
                    public_attestation.setdefault("ownerId", item["id"])
                    attestations.append(public_attestation)
                descriptors = item.get("files") or []
                for descriptor in descriptors:
                    digest = str(descriptor.get("sha256") or "")
                    source = _safe_join(catalog_path.parent, str(descriptor.get("path") or ""))
                    if not re.fullmatch(r"[0-9a-f]{64}", digest) or not source.is_file():
                        raise ValueError(f"Payload hash mismatch for item {item['id']}")
                    stat = source.stat()
                    state = (stat.st_mtime_ns, stat.st_ctime_ns, stat.st_size)
                    cache_key = (source, digest, *state)
                    actual_hash = payload_hash_cache.get(cache_key)
                    if actual_hash is None:
                        actual_hash = sha256_file(source)
                        current = source.stat()
                        if (current.st_mtime_ns, current.st_ctime_ns, current.st_size) != state:
                            raise ValueError(f"Payload changed while hashing item {item['id']}")
                        payload_hash_cache[cache_key] = actual_hash
                    if actual_hash != digest:
                        raise ValueError(f"Payload hash mismatch for item {item['id']}")
                    descriptor.pop("path", None)
                    if digest in exported_hashes:
                        continue
                    exported_hashes.add(digest)
                    target = output_dir / "files" / f"{digest}.bin"
                    shutil.copyfile(source, target)
                    size = target.stat().st_size
                    file_index.append({
                        "sha256": digest, "ownerType": kind, "ownerId": item["id"],
                        "originalName": descriptor.get("originalName") or source.name,
                        "contentType": descriptor.get("contentType") or "application/octet-stream",
                        "sizeBytes": size,
                    })
                    total_bytes += size
                handle.write(_json_line(item))
        chunks.append({"name": chunk_name, "sha256": sha256_file(chunk_path), "bytes": chunk_path.stat().st_size})

    counts["files"] = len(file_index)
    files_index_bytes = "".join(_json_line(row) for row in file_index).encode("utf-8")
    attestations_bytes = "".join(_json_line(row) for row in attestations).encode("utf-8")
    (output_dir / "files.index.jsonl").write_bytes(files_index_bytes)
    (output_dir / "attestations.jsonl").write_bytes(attestations_bytes)
    (output_dir / "README.txt").write_text(
        f"ogb-archive v1\nExported: {exported_at}\n"
        "This archive transfers no rights. Reuse remains subject to each item's LICENSE and attribution.\n",
        encoding="utf-8",
    )
    manifest = {
        "format": ARCHIVE_FORMAT, "version": ARCHIVE_VERSION, "exportedAt": exported_at,
        "sourceSite": source_site, "sourceSiteId": source_site_id, "instanceKeyId": instance_key_id,
        "counts": counts, "bytes": total_bytes,
        "filters": {"status": ["approved"], "since": None, "until": exported_at},
        "chunks": chunks,
        "filesIndexSha256": hashlib.sha256(files_index_bytes).hexdigest(),
        "attestationsSha256": hashlib.sha256(attestations_bytes).hexdigest(),
        "licenseNotice": "This archive transfers no rights; each item retains its own license and attribution obligations.",
    }
    forbidden = _scan_forbidden({"manifest": manifest, "chunks": approved, "files": file_index, "attestations": attestations})
    if forbidden:
        raise ValueError(f"Forbidden export fields: {forbidden}")
    manifest_bytes = _json_bytes(manifest)
    (output_dir / MANIFEST_NAME).write_bytes(manifest_bytes)
    signed = False
    if private_key is not None:
        from cryptography.hazmat.primitives.serialization import load_pem_private_key
        key = load_pem_private_key(private_key.expanduser().read_bytes(), password=None)
        signature = key.sign(manifest_bytes)  # type: ignore[attr-defined]
        encoded = base64.urlsafe_b64encode(signature).decode("ascii").rstrip("=")
        (output_dir / SIGNATURE_NAME).write_text(encoded + "\n", encoding="ascii")
        signed = True
    else:
        (output_dir / MANIFEST_NAME).write_bytes(_json_bytes({**manifest, "unsigned": True}))
    return {
        "output": str(output_dir), "itemCount": len(approved), "fileCount": len(file_index),
        "bytes": total_bytes, "signed": signed, "uploaded": False,
    }


def _type(item: dict[str, Any]) -> str:
    return str(item.get("itemType") or item.get("type") or "").lower().rstrip("s")


def import_archive(
    directory: Path,
    output_path: Path,
    *,
    public_key: Path | None = None,
    allow_unsigned: bool = False,
) -> dict[str, Any]:
    root = directory.expanduser().resolve()
    report = verify_archive(root, public_key=public_key, allow_unsigned=allow_unsigned)
    if not report["valid"]:
        return {"imported": 0, "verification": report}
    manifest = json.loads((root / MANIFEST_NAME).read_text(encoding="utf-8"))
    attestations: dict[str, dict[str, Any]] = {}
    for line in (root / "attestations.jsonl").read_text(encoding="utf-8").splitlines():
        if line.strip():
            row = json.loads(line)
            if row.get("ownerId"):
                attestations[str(row["ownerId"])] = row
    incoming: list[dict[str, Any]] = []
    pending = 0
    for chunk in manifest["chunks"]:
        for line in _safe_join(root, chunk["name"]).read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            item = json.loads(line)
            trusted = report["signature"] == "valid" and str(item["id"]) in attestations
            if not trusted:
                pending += 1
                continue
            item["archiveSourceSiteId"] = manifest["sourceSiteId"]
            item["provenance"] = "signed-migration"
            incoming.append(item)
    output_path = output_path.expanduser().resolve()
    existing: list[dict[str, Any]] = []
    if output_path.exists():
        current = json.loads(output_path.read_text(encoding="utf-8"))
        if current.get("format") != "ogb-public-catalog-v1":
            raise ValueError("Output catalog has an incompatible format")
        existing = current.get("items") or []
    seen = {(str(item.get("archiveSourceSiteId") or manifest["sourceSiteId"]), str(item.get("id"))) for item in existing}
    merged = list(existing)
    imported = 0
    skipped = 0
    for item in incoming:
        key = (manifest["sourceSiteId"], str(item["id"]))
        if key in seen:
            skipped += 1
            continue
        seen.add(key)
        merged.append(item)
        imported += 1
    counts = {kind: sum(1 for item in merged if _type(item) == kind) for kind in ("game", "asset", "skill", "addon")}
    catalog = {
        "format": "ogb-public-catalog-v1", "example": False, "public": False,
        "note": "Local migration catalog. Pending or unsigned-trust entries are excluded; nothing was uploaded.",
        "counts": {**counts, "total": len(merged)}, "items": merged,
    }
    output_path.parent.mkdir(parents=True, exist_ok=True)
    temporary = output_path.with_name(output_path.name + ".tmp")
    temporary.write_bytes(_json_bytes(catalog))
    temporary.replace(output_path)
    return {
        "imported": imported, "skipped": skipped, "pendingExcluded": pending,
        "output": str(output_path), "verification": report, "uploaded": False,
    }
