"""Conformance vectors for ogb-archive v1 verification.

These vectors pin the observable verdicts of verify_archive against the shipped
synthetic fixtures. A separate implementation can run the same suite against its
own verifier: the assertions are about behaviour, not about code structure.

Every case is fail-closed. No case is skipped.
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

from shared_schemas.archive import create_archive, verify_archive
from shared_schemas.verify_cli import main

FIXTURES = Path(__file__).resolve().parent.parent / "shared_schemas" / "fixtures"
PUBLIC_KEY = FIXTURES / "keys" / "public.pem"

REPORT_KEYS = {"valid", "issues", "signature", "itemCount", "fileCount", "bytes"}


def codes(report: dict) -> set[str]:
    return {issue["code"] for issue in report["issues"]}


def _write_keypair(tmp_path: Path) -> tuple[Path, Path]:
    key = Ed25519PrivateKey.generate()
    private_path = tmp_path / "private.pem"
    public_path = tmp_path / "public.pem"
    private_path.write_bytes(key.private_bytes(
        serialization.Encoding.PEM,
        serialization.PrivateFormat.PKCS8,
        serialization.NoEncryption(),
    ))
    public_path.write_bytes(key.public_key().public_bytes(
        serialization.Encoding.PEM,
        serialization.PublicFormat.SubjectPublicKeyInfo,
    ))
    return private_path, public_path


def _empty_signed_archive(tmp_path: Path) -> tuple[Path, Path]:
    private_path, public_path = _write_keypair(tmp_path)
    catalog = tmp_path / "catalog.json"
    catalog.write_text(
        json.dumps({"format": "ogb-public-catalog-v1", "items": []}),
        encoding="utf-8",
    )
    archive = tmp_path / "empty-archive"
    create_archive(
        catalog,
        archive,
        source_site="http://127.0.0.1:8000",
        source_site_id="00000000-0000-0000-0000-0000000000f2",
        instance_key_id="conformance-empty",
        private_key=private_path,
    )
    return archive, public_path


def test_report_shape_is_stable() -> None:
    report = verify_archive(FIXTURES / "signed-one-item", public_key=PUBLIC_KEY)
    assert set(report) == REPORT_KEYS


def test_shipped_signed_archive_verifies() -> None:
    report = verify_archive(FIXTURES / "signed-one-item", public_key=PUBLIC_KEY)
    assert report["valid"] is True
    assert report["signature"] == "valid"
    assert report["issues"] == []
    assert report["itemCount"] == 1
    assert report["fileCount"] == 1
    assert report["bytes"] == 26


def test_zero_item_archive_verifies(tmp_path: Path) -> None:
    archive, public_key = _empty_signed_archive(tmp_path)
    report = verify_archive(archive, public_key=public_key)
    assert report["valid"] is True
    assert report["signature"] == "valid"
    assert report["itemCount"] == 0
    assert report["fileCount"] == 0
    assert report["bytes"] == 0


def test_missing_public_key_is_its_own_cause() -> None:
    report = verify_archive(FIXTURES / "signed-one-item")
    assert report["valid"] is False
    assert report["signature"] == "unchecked"
    assert "SIGNATURE_KEY_REQUIRED" in codes(report)
    assert "SIGNATURE_INVALID" not in codes(report)


def test_unreadable_public_key_is_not_a_signature_mismatch(tmp_path: Path) -> None:
    report = verify_archive(
        FIXTURES / "signed-one-item", public_key=tmp_path / "absent.pem"
    )
    assert report["valid"] is False
    assert report["signature"] == "key-unreadable"
    assert "SIGNATURE_KEY_UNREADABLE" in codes(report)
    assert "SIGNATURE_INVALID" not in codes(report)


def test_wrong_public_key_is_a_signature_mismatch(tmp_path: Path) -> None:
    _private_path, other_public = _write_keypair(tmp_path)
    report = verify_archive(FIXTURES / "signed-one-item", public_key=other_public)
    assert report["valid"] is False
    assert report["signature"] == "invalid"
    assert "SIGNATURE_INVALID" in codes(report)


def test_tampered_manifest_is_a_signature_mismatch(tmp_path: Path) -> None:
    target = tmp_path / "tampered"
    shutil.copytree(FIXTURES / "signed-one-item", target)
    manifest_path = target / "manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest["counts"]["assets"] = 2
    manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
    report = verify_archive(target, public_key=PUBLIC_KEY)
    assert report["valid"] is False
    assert report["signature"] == "invalid"
    assert "SIGNATURE_INVALID" in codes(report)


def test_unsigned_archive_fails_closed_by_default() -> None:
    report = verify_archive(FIXTURES / "unsigned-one-item")
    assert report["valid"] is False
    assert report["signature"] == "absent"
    assert "SIGNATURE_MISSING" in codes(report)


def test_unsigned_archive_can_be_accepted_explicitly() -> None:
    report = verify_archive(FIXTURES / "unsigned-one-item", allow_unsigned=True)
    assert report["valid"] is True
    assert report["signature"] == "allowed-unsigned"


def test_cli_exit_zero_only_when_valid(capsys) -> None:
    assert main([str(FIXTURES / "signed-one-item"), "--public-key", str(PUBLIC_KEY)]) == 0
    assert json.loads(capsys.readouterr().out)["valid"] is True
    assert main([str(FIXTURES / "unsigned-one-item")]) == 1
    assert json.loads(capsys.readouterr().out)["valid"] is False
