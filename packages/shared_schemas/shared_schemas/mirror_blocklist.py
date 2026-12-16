# -*- coding: utf-8 -*-
"""§11.1 mirror blocklist 的加载器、匹配器与导出器（单一实现）。

规格把权威名单放在 docs/mirror-blocklist.md，因此本模块解析该 Markdown，而不是引入
第二份事实源，并导出 machine/mirror-blocklist.json 给无法解析 Markdown 的消费方。
只用标准库。

所有失败模式都是失败关闭：文件缺失、围栏缺失、域名格式错误、重复条目或版本缺失
一律抛 BlocklistError，而不是返回空列表——空列表会静默放行一切。

本模块住在 packages/shared_schemas，使 scripts/ 与 apps/api 共用同一份匹配器；
scripts/mirror_blocklist.py 只是反向 import 的薄壳，不复制任何逻辑。
"""
from __future__ import annotations

import json
import re
from pathlib import Path
from urllib.parse import urlparse

FENCE_RE = re.compile(r"```domains[ \t]*\r?\n(.*?)```", re.DOTALL)
META_RE = re.compile(r"```yaml[ \t]*\r?\n(.*?)```", re.DOTALL)
VERSION_RE = re.compile(r"^version:\s*(\d+)\s*$", re.MULTILINE)
UPDATED_RE = re.compile(r"^updated:\s*(\d{4}-\d{2}-\d{2})\s*$", re.MULTILINE)
HOST_RE = re.compile(
    r"^(?=.{1,253}$)(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,63}$"
)

__all__ = [
    "BLOCKLIST", "EXPORT", "FENCE_RE", "HOST_RE", "META_RE", "UPDATED_RE",
    "VERSION_RE", "BlocklistError", "blocked", "export_bytes", "load",
    "load_domains", "repo_root", "source_site",
]


class BlocklistError(RuntimeError):
    """The blocklist file is missing, malformed or cannot be located."""


def repo_root() -> Path:
    """向上找到含 docs/mirror-blocklist.md 的仓库根；找不到即失败关闭。"""
    here = Path(__file__).resolve()
    for parent in here.parents:
        if (parent / "docs" / "mirror-blocklist.md").is_file():
            return parent
    raise BlocklistError(f"cannot locate docs/mirror-blocklist.md from {here}")


def _paths() -> tuple[Path, Path]:
    root = repo_root()
    return root / "docs" / "mirror-blocklist.md", root / "machine" / "mirror-blocklist.json"


# 模块级常量供 scripts 与测试直接引用。定位失败时给一个必然不存在的哨兵路径：
# BLOCKLIST.is_file() 为假、load() 抛 BlocklistError，保持失败关闭而不是放行。
try:
    BLOCKLIST, EXPORT = _paths()
except BlocklistError:  # pragma: no cover - 仅在脱离仓库布局时触发
    _MISSING = Path(__file__).resolve().parent / "__mirror_blocklist_not_found__.md"
    BLOCKLIST = EXPORT = _MISSING


def load(path: Path = BLOCKLIST) -> dict:
    """Return the parsed blocklist, or raise BlocklistError."""
    if not path.is_file():
        raise BlocklistError(f"missing blocklist: {path}")
    text = path.read_text(encoding="utf-8")

    meta = META_RE.search(text)
    if meta is None:
        raise BlocklistError(f"no yaml metadata fence in {path}")
    version_match = VERSION_RE.search(meta.group(1))
    if version_match is None:
        raise BlocklistError(f"no integer version in {path}")
    version = int(version_match.group(1))
    if version < 1:
        raise BlocklistError(f"version must be positive, got {version}")
    updated_match = UPDATED_RE.search(meta.group(1))
    if updated_match is None:
        raise BlocklistError(f"no ISO date in updated field of {path}")

    match = FENCE_RE.search(text)
    if match is None:
        raise BlocklistError(f"no domains fence in {path}")
    domains: list[str] = []
    for raw in match.group(1).splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if not HOST_RE.match(line):
            raise BlocklistError(f"invalid domain entry: {line!r}")
        domains.append(line)
    if len(set(domains)) != len(domains):
        raise BlocklistError("duplicate domain entries")
    return {
        "version": version,
        "updated": updated_match.group(1),
        "domains": domains,
    }


def load_domains(path: Path = BLOCKLIST) -> list[str]:
    return load(path)["domains"]


def export_bytes(path: Path = BLOCKLIST) -> bytes:
    """Render the machine-readable export for the current Markdown."""
    data = load(path)
    payload = {
        "format": "opengamebase.mirror-blocklist.v1",
        "source": "docs/mirror-blocklist.md",
        "version": data["version"],
        "updated": data["updated"],
        "domains": data["domains"],
        "note": "Generated from docs/mirror-blocklist.md. Do not edit by hand.",
    }
    return (json.dumps(payload, ensure_ascii=False, indent=2) + "\n").encode("utf-8")


def source_site(url: str) -> str:
    host = (urlparse(url).hostname or "").lower()
    return host[4:] if host.startswith("www.") else host


def blocked(url: str, domains: list[str] | None = None) -> str | None:
    """Return the blocking domain for url, or None when it is allowed."""
    if domains is None:
        domains = load_domains()
    if not domains:
        return None
    host = source_site(url)
    for domain in domains:
        if host == domain or host.endswith("." + domain):
            return domain
    return None