"""Command-line entry point for offline ogb-archive v1 verification.

The command prints the verification report as JSON and exits 0 only when the
report is valid. It opens no network connection."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from .archive import verify_archive


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ogb-verify",
        description="Verify an ogb-archive v1 directory offline.",
    )
    parser.add_argument("archive", type=Path, help="path to the archive directory")
    parser.add_argument(
        "--public-key",
        type=Path,
        default=None,
        help="Ed25519 public key in PEM format",
    )
    parser.add_argument(
        "--allow-unsigned",
        action="store_true",
        help="accept an archive that carries no signature at all",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    report = verify_archive(
        args.archive,
        public_key=args.public_key,
        allow_unsigned=args.allow_unsigned,
    )
    print(json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True))
    return 0 if report["valid"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
