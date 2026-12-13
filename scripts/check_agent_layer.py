# -*- coding: utf-8 -*-
"""Agent-readable contract layer guard (standard library, no network, no writes).

Two modes:

  * default (mother copy) -- verifies every machine resource, its sha256, its
    declared record counts against the authoritative reports, llms.txt link targets,
    the public manifest's include patterns, and that the generator is in sync.
  * ``--snapshot`` (trimmed public repository) -- additionally asserts that no
    excluded file is present, that the contract-layer CI workflow exists, and that
    no host / key / private-account literal leaked into the published tree.

Any empty parse, missing file, zero-match pattern or count mismatch is an explicit
failure. Nothing is silently skipped to make the run look green.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import posixpath
import re
import subprocess
import sys
import urllib.parse
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "machine" / "contract-manifest.json"
PUBLIC_MANIFEST = ROOT / "machine" / "public-manifest.json"
ECOSYSTEM = ROOT / "machine" / "ecosystem-sources.json"
GENERATOR = ROOT / "scripts" / "build_agent_layer.py"
RAW_PREFIX = "https://raw." + "githubusercontent.com/" + "opengamebase/public/main/"

# Constructed at runtime so this file never contains a complete sensitive literal.
FRAGMENTS = (
    ("66.85.", "92.72"), ("2602:", "f38e"), ("d4", "networks"),
    ("BEGIN ", "OPENSSH PRIVATE KEY"),
    (".workbuddy/", "vps"), ("id_", "ed25519"),
)
SECRETS = tuple(a + b for a, b in FRAGMENTS)

errors: list[str] = []
count = 0


def check(ok: bool, label: str, detail: str = "") -> None:
    global count
    count += 1
    print(("PASS  " if ok else "FAIL  ") + label + (f"  :: {detail}" if detail else ""))
    if not ok:
        errors.append(label)


def jload(rel: str) -> dict | list | None:
    p = ROOT / rel
    if not p.is_file():
        return None
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except (ValueError, OSError):
        return None


def read(rel: str) -> str:
    p = ROOT / rel
    return p.read_text(encoding="utf-8", errors="ignore") if p.is_file() else ""


def sha256(rel: str) -> str:
    return hashlib.sha256((ROOT / rel).read_bytes()).hexdigest()


SKIP_PARTS = {".git", ".shots", ".venv", "node_modules", "__pycache__", ".ppt-work", ".workbuddy"}


def manifest_scan_prefixes(patterns: list[str]) -> tuple[str, ...] | None:
    """Return the only top-level trees that can affect manifest include/exclude sets.

    ``None`` means a top-level wildcard requires a full scan. This is required
    even for ``*.md`` because fnmatch's star also matches path separators.
    Concrete root files are included as one-file prefixes. This avoids walking
    millions of unrelated evidence files while preserving every possible overlap.
    """
    prefixes: set[str] = set()
    for pattern in patterns:
        first = pattern.split("/", 1)[0]
        if any(mark in first for mark in "*?["):
            return None
        prefixes.add(first)
    return tuple(sorted(prefixes))


@lru_cache(maxsize=8)
def relative_file_index(base: Path, prefixes: tuple[str, ...] | None = None) -> tuple[str, ...]:
    """Index each relevant tree once; never rescan unrelated evidence clones."""
    if prefixes is None:
        candidates = [base]
    else:
        candidates = [base / prefix for prefix in prefixes]
    out: set[str] = set()
    for candidate in candidates:
        paths = [candidate] if candidate.is_file() else candidate.rglob("*") if candidate.is_dir() else []
        for path in paths:
            if not path.is_file() or SKIP_PARTS.intersection(path.parts):
                continue
            out.add(path.relative_to(base).as_posix())
    return tuple(sorted(out))


def match_files(pattern: str, *, root: Path | None = None, prefixes: tuple[str, ...] | None = None) -> set[str]:
    """Match public-manifest patterns against real files.

    Uses fnmatch with the same recursive ``/**`` semantics as
    ``build_public_snapshot.py`` so behaviour is identical on Windows and POSIX.
    ``Path.glob('dir/**')`` is not reliable across platforms: it can match only
    directories instead of recursing into files.
    """
    from fnmatch import fnmatch

    base = root if root is not None else ROOT
    out: set[str] = set()
    for rel in relative_file_index(base, prefixes):
        if fnmatch(rel, pattern):
            out.add(rel)
        elif pattern.endswith("/**") and rel.startswith(pattern[:-2]):
            out.add(rel)
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--snapshot", action="store_true",
                    help="strict mode for the trimmed public repository")
    args = ap.parse_args()
    snapshot = args.snapshot

    # 1. Human/agent entry points are real, not stubs.
    agents, llms = read("AGENTS.md"), read("llms.txt")
    check(len(agents) > 3000 and len(llms) > 1200,
          "AGENTS.md and llms.txt are substantive",
          f"agents={len(agents)} llms={len(llms)} chars")
    redlines = ("No hosted service exists", "Never fabricate", "Single source of truth",
                "Static alignment is not runtime readiness")
    check(all(x in agents for x in redlines),
          "AGENTS.md states status, authority, no-fabrication and static-alignment red lines")
    check("PRIVATE" in llms and "non-normative" in llms.lower(),
          "llms.txt discloses private-repo status and companion status")

    # 2. Manifest integrity: every listed resource exists with the declared digest.
    man = jload("machine/contract-manifest.json")
    check(isinstance(man, dict) and man.get("resourceCount", 0) >= 9,
          "contract manifest parses with a real resource set",
          f"resources={(man or {}).get('resourceCount')}")
    if not isinstance(man, dict):
        print(f"\n{count} checks | {len(errors)} failure(s)")
        return 1
    resources = man.get("resources", [])
    check(len(resources) == man.get("resourceCount"),
          "manifest resourceCount matches its list", f"{len(resources)} listed")
    bad_digest, bad_size, missing = [], [], []
    for r in resources:
        rel = r.get("path", "")
        p = ROOT / rel
        if not p.is_file():
            missing.append(rel)
            continue
        if sha256(rel) != r.get("sha256"):
            bad_digest.append(rel)
        if p.stat().st_size != r.get("bytes"):
            bad_size.append(rel)
    check(not missing, "every manifest resource exists", f"missing={missing}")
    check(not bad_digest, "every manifest sha256 matches the file", f"stale={bad_digest}")
    check(not bad_size, "every manifest byte count matches", f"stale={bad_size}")
    check(all(r.get("rawUrl", "").startswith(RAW_PREFIX) for r in resources),
          "every resource has a stable raw URL from the declared template")
    check(man.get("canonicalSource") == "these files, not rendered HTML",
          "manifest declares contract files as canonical, not HTML")

    # 3. llms.txt must not point at files that do not exist.
    linked = set(re.findall(re.escape(RAW_PREFIX) + r"([^)\s]+)", llms))
    broken_links = sorted(p for p in linked if not (ROOT / p).is_file())
    check(len(linked) >= 10 and not broken_links,
          "llms.txt links resolve to real repository files",
          f"links={len(linked)} broken={broken_links[:5]}")

    # 3b. Snapshot mode: no published Markdown file may carry a dangling
    # relative link, and the generated document index must still name every
    # document the snapshot actually carries.
    if snapshot:
        dead_all = []
        for md in sorted(ROOT.rglob("*.md")):
            relp = md.relative_to(ROOT).as_posix()
            body = md.read_text(encoding="utf-8")
            for t in re.findall(r"\]\(([^)\s]+)\)", body):
                if t.startswith(("http://", "https://", "#", "mailto:")):
                    continue
                p = posixpath.normpath(
                    posixpath.join(posixpath.dirname(relp),
                                   urllib.parse.unquote(t.split("#")[0].split("?")[0])))
                if not (ROOT / p).exists():
                    dead_all.append(f"{relp}: {t}")
        check(not dead_all, "no published Markdown file carries a dangling link",
              f"dead={dead_all[:5]}")
        idx = ROOT / "docs" / "README.md"
        check(idx.is_file(), "snapshot carries the document index")
        if idx.is_file():
            idx_text = idx.read_text(encoding="utf-8")
            missing_docs = sorted(p.name for p in (ROOT / "docs").glob("*.md")
                                  if p.name not in idx_text)
            check(not missing_docs,
                  "snapshot document index covers every snapshot document",
                  f"missing={missing_docs[:5]}")

    # 4. Every export parses and its record count equals the real list length.
    codes = jload("machine/contracts/error-codes.json")
    enums = jload("machine/contracts/enums.json")
    tools = jload("machine/contracts/mcp-tools.json")
    summary = jload("machine/contracts/contract-summary.json")
    caps = jload("machine/contracts/capabilities.json")
    check(all(isinstance(x, dict) for x in (codes, enums, tools, summary, caps)),
          "all five contract exports parse as JSON objects")

    ok_codes = (isinstance(codes, dict) and codes.get("recordCount") == 78
                and len(codes.get("records", [])) == 78
                and all(x.get("symbol") for x in codes.get("records", [])))
    check(ok_codes, "error-codes export is a complete real 78-record list",
          f"count={(codes or {}).get('recordCount')}")

    # v6.2：23 + addon_kind(G-01) + data_freedom_type(G-02) = 25。
    ok_enums = (isinstance(enums, dict) and enums.get("recordCount") == 25
                and len(enums.get("enums", {})) == 25
                and all(v for v in enums.get("enums", {}).values()))
    check(ok_enums, "enum export is a complete real 25-enum map",
          f"count={(enums or {}).get('recordCount')}")

    ok_tools = (isinstance(tools, dict) and tools.get("recordCount") == 7
                and len(tools.get("tools", [])) == 7
                and all(t.startswith("ogb_") for t in tools.get("tools", [])))
    check(ok_tools, "MCP tool export is a complete real 7-tool list",
          f"count={(tools or {}).get('recordCount')}")

    # 5. Counts-only summary must agree with the authoritative reports, and must
    #    never be mistaken for a full endpoint/table export.
    al = jload("tools/alignment_report.json") or {}
    vr = jload("tools/verify_report.json") or {}
    expected = {
        "errorCodes": al.get("errors", {}).get("spec_count"),
        "enums": (enums or {}).get("recordCount"),
        "endpoints": al.get("endpoints", {}).get("spec_count"),
        "pgTables": al.get("schema", {}).get("spec_pg_count"),
        "mcpTools": len(al.get("mcp", {}).get("spec", [])),
        "protocolChecks": len(al.get("protocol", {}).get("checks", {})),
        "boundaryChecks": len(al.get("boundary", {}).get("checks", {})),
        "ormEnumChecks": len(al.get("orm_enum", {}).get("checks", {})),
        "rvUnique": vr.get("meta", {}).get("rv_unique"),
        "regressionChecks": al.get("regression", {}).get("total"),
        "alignmentSections": len([k for k, v in al.items() if isinstance(v, dict)]),
    }
    got = (summary or {}).get("counts", {})
    mismatched = {k: (v, got.get(k)) for k, v in expected.items() if v != got.get(k)}
    check(isinstance(summary, dict) and not mismatched and expected.get("rvUnique") == 158,
          "contract-summary counts match the authoritative reports",
          f"mismatched={mismatched}")
    check(isinstance(summary, dict) and summary.get("completeness") == "counts-only"
          and "limitation" in summary,
          "summary declares counts-only completeness and its limitation")
    check(isinstance(caps, dict) and caps.get("liveService") is False
          and len(caps.get("notAvailable", [])) >= 8
          and "public API" in caps.get("notAvailable", []),
          "capability declaration states no live service and lists what is missing")

    # 6. Ecosystem register: real structured data, not a placeholder.
    eco = jload("machine/ecosystem-sources.json")
    srcs = (eco or {}).get("sources", []) if isinstance(eco, dict) else []
    cat_codes = {c.get("code") for c in (eco or {}).get("categories", [])}
    tiers = set((eco or {}).get("tiers", {}))
    bad_src = [s.get("id") for s in srcs
               if not s.get("url") or s.get("category") not in cat_codes
               or s.get("tier") not in tiers]
    dup_urls = len(srcs) - len({s.get("url") for s in srcs})
    check(len(srcs) >= 80 and not bad_src and dup_urls == 0,
          "ecosystem register is a real structured source set",
          f"sources={len(srcs)} categories={len(cat_codes)} invalid={bad_src[:4]} dup_urls={dup_urls}")
    check(isinstance(eco, dict) and eco.get("provenance", {}).get("projectReverified") is False,
          "ecosystem register honestly states it was not independently re-verified")

    # 7. Public manifest: whitelist patterns must match real files (no zero-match green).
    pm = jload("machine/public-manifest.json")
    inc = (pm or {}).get("include", [])
    exc = (pm or {}).get("exclude", [])
    scan_prefixes = manifest_scan_prefixes([*inc, *exc])
    inc_files: set[str] = set()
    zero = []
    for pattern in inc:
        hits = match_files(pattern, prefixes=scan_prefixes)
        if not hits:
            zero.append(pattern)
        inc_files |= hits
    check(isinstance(pm, dict) and len(inc) >= 15 and len(exc) >= 15 and not zero,
          "every public include pattern matches real files",
          f"include={len(inc)} exclude={len(exc)} files={len(inc_files)} zero={zero}")
    exc_files: set[str] = set()
    for pattern in exc:
        exc_files |= match_files(pattern, prefixes=scan_prefixes)
    # A file the snapshot builder writes itself is not an excluded-file leak.
    exc_files -= set((pm or {}).get("generatedInSnapshot", []))
    check(not (inc_files & exc_files),
          "public include and exclude sets do not overlap",
          f"overlap={sorted(inc_files & exc_files)[:5]}")
    check(isinstance(pm, dict) and pm.get("effectiveWhen", "").startswith("when the repository owner"),
          "public manifest states its effective condition")
    td = (pm or {}).get("sensitiveScan", {}).get("tokenDigests", [])
    check(len(td) >= 2 and all(re.fullmatch(r"[0-9a-f]{64}", d) for d in td),
          "private-account detectors are one-way digests, not shipped literals",
          f"digests={len(td)}")

    # 8. Generator sync (mother copy only: the generator is not shipped in a snapshot).
    if not snapshot:
        proc = subprocess.run([sys.executable, str(GENERATOR), "--check"],
                              cwd=str(ROOT), capture_output=True, text=True)
        check(proc.returncode == 0, "generator --check passes (exports in sync)",
              (proc.stdout + proc.stderr).strip().splitlines()[-1][:120]
              if (proc.stdout + proc.stderr).strip() else "no output")
    else:
        check(not (ROOT / "scripts" / "build_agent_layer.py").is_file(),
              "snapshot excludes the mother-copy generator (verified against reports instead)")

    # 9. Snapshot-only strict assertions.
    if snapshot:
        present = {p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*")
                   if p.is_file() and ".git" not in p.parts}
        leaked_files = sorted(present & exc_files)
        check(not leaked_files, "snapshot contains no excluded file",
              f"leaked={leaked_files[:6]}")
        missing_inc = sorted(f for f in inc_files if f not in present)
        check(not missing_inc, "snapshot contains every included file",
              f"missing={missing_inc[:6]}")
        ci = read(".github/workflows/contract-ci.yml")
        check("contract-layer CI only" in ci and "check_agent_layer.py --snapshot" in ci,
              "snapshot ships an honest contract-layer CI workflow")
        leaks = []
        token_digests = set((pm or {}).get("sensitiveScan", {}).get("tokenDigests", []))
        if len(token_digests) < 2:
            leaks.append("machine/public-manifest.json:tokenDigests missing")
        for rel in sorted(present):
            if rel.endswith((".png", ".ico", ".jpg", ".woff", ".woff2")):
                continue
            try:
                data = (ROOT / rel).read_bytes()
            except OSError:
                continue
            for bad in SECRETS:
                if bad.encode() in data:
                    leaks.append(f"{rel}:{bad}")
            for tok in re.findall(rb"[a-z0-9_]{3,}", data.lower()):
                if hashlib.sha256(tok).hexdigest() in token_digests:
                    leaks.append(f"{rel}:private-account-token")
                    break
        check(not leaks,
              "no host / key literal and no private-account token in the snapshot",
              f"hits={leaks[:5]}")

    print(f"\n{count} checks | {len(errors)} failure(s)" + (" [SNAPSHOT MODE]" if snapshot else ""))
    if errors:
        print("FAIL: " + "; ".join(errors))
        return 1
    print("ALL AGENT LAYER CHECKS PASSED" + (" (SNAPSHOT)" if snapshot else ""))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
