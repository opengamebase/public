"""§8.7 SKILL.md frontmatter 可选附加层与包目录契约（v6.14 · G-30）。

**标准库约束**：本模块只用 Python 标准库，**不得**引入 PyYAML。因此只解析受限子集：
单行标量、行内列表 `[a, b, c]`、`metadata` 下至多一层缩进的扁平映射。

出现即拒绝：锚点、别名、块标量（`|` / `>`）、嵌套映射、流式映射、标签。

**本模块不做的事**：
- 不替代 §8.1 的任何一节；无 frontmatter 的 SKILL.md 仍按 §8.1 校验；
- 不改变 `skill_md_validation` 语义；
- `description` 与 `## What` 的「不得矛盾」**不是机器可判定的**，本批未实现，留作残留；
"""
from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

ALLOWED_KEYS: frozenset[str] = frozenset(
    {"name", "description", "license", "compatibility", "metadata", "allowed-tools",
     "schema_version"})
REQUIRED_WHEN_PRESENT: frozenset[str] = frozenset({"name", "description"})
NAME_RE = re.compile(r"^[a-z0-9-]+$")
META_KEY_RE = re.compile(r"^[a-z0-9-]+$")
NAME_MAX = 64
DESCRIPTION_MAX = 1024
COMPATIBILITY_MAX = 500
ALLOWED_TOP_LEVEL_DIRS: frozenset[str] = frozenset({"references", "scripts", "assets"})
SKILL_MD_NAME = "SKILL.md"

# 这些工具一旦出现在 allowed-tools，就意味着声明了网络能力。
_NETWORK_TOOLS: frozenset[str] = frozenset(
    {"curl", "wget", "http", "https", "fetch", "requests", "urllib", "webfetch", "browser"})


@dataclass(frozen=True, slots=True)
class FrontmatterIssue:
    code: str
    message: str
    key: str | None = None


def _unquote(raw: str) -> str:
    v = raw.strip()
    if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
        return v[1:-1]
    return v


def _parse_value(key: str, raw: str) -> tuple[object, FrontmatterIssue | None]:
    v = raw.strip()
    if v.startswith("&") or v.startswith("*"):
        return None, FrontmatterIssue("FRONTMATTER_UNSUPPORTED",
                                     f"{key} 用了锚点或别名，受限子集不支持", key)
    if v in {"|", ">", "|-", ">-", "|+", ">+"}:
        return None, FrontmatterIssue("FRONTMATTER_UNSUPPORTED",
                                     f"{key} 用了块标量，受限子集不支持", key)
    if v.startswith("{"):
        return None, FrontmatterIssue("FRONTMATTER_UNSUPPORTED",
                                     f"{key} 用了流式映射，受限子集不支持", key)
    if v.startswith("!!"):
        return None, FrontmatterIssue("FRONTMATTER_UNSUPPORTED",
                                     f"{key} 用了标签，受限子集不支持", key)
    if v.startswith("["):
        if not v.endswith("]"):
            return None, FrontmatterIssue("FRONTMATTER_LIST_UNTERMINATED",
                                         f"{key} 的行内列表没有闭合", key)
        inner = v[1:-1].strip()
        items = [_unquote(p) for p in inner.split(",")] if inner else []
        return items, None
    return _unquote(v), None


def parse_frontmatter(md: str) -> tuple[dict[str, object] | None, list[FrontmatterIssue]]:
    """解析 SKILL.md 顶部的 frontmatter。

    返回 `(data, issues)`；**没有** frontmatter 时返回 `(None, [])`——这是可选层的关键：
    无 frontmatter 不产生任何 issue。
    """
    issues: list[FrontmatterIssue] = []
    lines = md.split("\n")
    if not lines or lines[0].strip() != "---":
        return None, issues
    end = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end = i
            break
    if end is None:
        issues.append(FrontmatterIssue("FRONTMATTER_UNTERMINATED",
                                       "frontmatter 以 --- 开头但没有闭合的 ---"))
        return None, issues

    data: dict[str, object] = {}
    current_meta: str | None = None
    for raw in lines[1:end]:
        if not raw.strip():
            continue
        if raw.lstrip().startswith("#"):
            continue  # 注释行不承载取值，跳过
        indented = raw[:1] in (" ", "\t")
        if indented:
            if current_meta != "metadata":
                issues.append(FrontmatterIssue(
                    "FRONTMATTER_NESTED",
                    f"只有 metadata 允许缩进子键，{raw.strip()!r} 出现在其他键下"))
                continue
            m = re.match(r"^\s+([A-Za-z0-9_-]+)\s*:\s*(.*)$", raw)
            if not m:
                issues.append(FrontmatterIssue("FRONTMATTER_LINE_INVALID",
                                               f"metadata 子行无法解析：{raw.strip()!r}", "metadata"))
                continue
            sub_key, sub_raw = m.group(1), m.group(2)
            if not META_KEY_RE.match(sub_key):
                issues.append(FrontmatterIssue("FRONTMATTER_META_KEY_INVALID",
                                               f"metadata 子键 {sub_key!r} 不合法", "metadata"))
                continue
            value, err = _parse_value(f"metadata.{sub_key}", sub_raw)
            if err:
                issues.append(err)
                continue
            meta_map = data.setdefault("metadata", {})
            if not isinstance(meta_map, dict):
                issues.append(FrontmatterIssue("FRONTMATTER_META_INVALID",
                                               "metadata 必须是扁平映射", "metadata"))
                continue
            if sub_key in meta_map:
                issues.append(FrontmatterIssue("FRONTMATTER_DUP_KEY",
                                               f"metadata 子键重复：{sub_key}", "metadata"))
            meta_map[sub_key] = value
            continue

        current_meta = None
        m = re.match(r"^([A-Za-z0-9_-]+)\s*:\s*(.*)$", raw)
        if not m:
            issues.append(FrontmatterIssue("FRONTMATTER_LINE_INVALID",
                                           f"无法解析的 frontmatter 行：{raw.strip()!r}"))
            continue
        key, val_raw = m.group(1), m.group(2)
        if key not in ALLOWED_KEYS:
            issues.append(FrontmatterIssue(
                "FRONTMATTER_KEY_UNKNOWN",
                f"frontmatter 只允许 {sorted(ALLOWED_KEYS)}，多余键即拒绝：{key}", key))
            continue
        if key in data:
            issues.append(FrontmatterIssue("FRONTMATTER_DUP_KEY", f"键重复：{key}", key))
            continue
        if key == "metadata":
            if val_raw.strip():
                issues.append(FrontmatterIssue(
                    "FRONTMATTER_META_INVALID",
                    "metadata 必须写成缩进子键的扁平映射，不能是行内标量", "metadata"))
                continue
            data["metadata"] = {}
            current_meta = "metadata"
            continue
        value, err = _parse_value(key, val_raw)
        if err:
            issues.append(err)
            continue
        data[key] = value
    return data, issues


def validate_frontmatter(
    data: dict[str, object],
    *,
    package_dir_name: str | None = None,
    sections: dict[str, str] | None = None,
) -> list[FrontmatterIssue]:
    """按 §8.7 校验取值与映射一致性。`sections` 传 §8.1 切段结果以做可判定的一致性检查。"""
    issues: list[FrontmatterIssue] = []
    sections = sections or {}
    for key in sorted(REQUIRED_WHEN_PRESENT):
        if key not in data:
            issues.append(FrontmatterIssue("FRONTMATTER_REQUIRED_MISSING",
                                           f"有 frontmatter 时 {key} 必填", key))

    name = data.get("name")
    if isinstance(name, str):
        if len(name) > NAME_MAX:
            issues.append(FrontmatterIssue("FRONTMATTER_NAME_TOO_LONG",
                                           f"name 超过 {NAME_MAX} 字符", "name"))
        elif not NAME_RE.match(name):
            issues.append(FrontmatterIssue("FRONTMATTER_NAME_INVALID",
                                           "name 只允许小写字母、数字与连字符", "name"))
        elif name.startswith("-") or name.endswith("-") or "--" in name:
            issues.append(FrontmatterIssue("FRONTMATTER_NAME_HYPHEN",
                                           "name 不得首尾连字符，也不得连续连字符", "name"))
        if package_dir_name is not None and name != package_dir_name:
            issues.append(FrontmatterIssue(
                "FRONTMATTER_NAME_DIR_MISMATCH",
                f"name {name!r} 必须等于包目录名 {package_dir_name!r}", "name"))

    desc = data.get("description")
    if isinstance(desc, str):
        if not desc.strip():
            issues.append(FrontmatterIssue("FRONTMATTER_DESC_EMPTY",
                                           "description 不得为空", "description"))
        if len(desc) > DESCRIPTION_MAX:
            issues.append(FrontmatterIssue("FRONTMATTER_DESC_TOO_LONG",
                                           f"description 超过 {DESCRIPTION_MAX} 字符", "description"))
        if "<" in desc or ">" in desc:
            issues.append(FrontmatterIssue("FRONTMATTER_DESC_FORBIDDEN_CHAR",
                                           "description 不得含 < 或 >", "description"))

    compat = data.get("compatibility")
    if compat is not None:
        if not isinstance(compat, str):
            issues.append(FrontmatterIssue("FRONTMATTER_COMPAT_TYPE",
                                           "compatibility 必须是字符串", "compatibility"))
        else:
            if len(compat) > COMPATIBILITY_MAX:
                issues.append(FrontmatterIssue("FRONTMATTER_COMPAT_TOO_LONG",
                                               f"compatibility 超过 {COMPATIBILITY_MAX} 字符",
                                               "compatibility"))
            engine_block = sections.get("Engine", "")
            if engine_block:
                md_engine = engine_block.splitlines()[0].strip().lower().split()[0]
                fm_engine = compat.strip().lower().split()[0] if compat.strip() else ""
                if md_engine and fm_engine and md_engine != fm_engine:
                    issues.append(FrontmatterIssue(
                        "FRONTMATTER_COMPAT_CONFLICT",
                        f"compatibility 引擎 {fm_engine!r} 与 ## Engine 的 {md_engine!r} 矛盾",
                        "compatibility"))

    tools = data.get("allowed-tools")
    if tools is not None:
        if not isinstance(tools, list):
            issues.append(FrontmatterIssue("FRONTMATTER_TOOLS_TYPE",
                                           "allowed-tools 必须是行内列表", "allowed-tools"))
        else:
            sec_block = sections.get("Security", "").lower()
            no_network = ("无网络" in sec_block or "no network" in sec_block
                          or "网络隔离" in sec_block or "禁用网络" in sec_block)
            if no_network:
                for t in tools:
                    if isinstance(t, str) and t.strip().lower() in _NETWORK_TOOLS:
                        issues.append(FrontmatterIssue(
                            "FRONTMATTER_TOOLS_WIDEN_SECURITY",
                            f"allowed-tools 声明了网络工具 {t!r}，但 ## Security 声明无网络",
                            "allowed-tools"))

    lic = data.get("license")
    if lic is not None and not isinstance(lic, str):
        issues.append(FrontmatterIssue("FRONTMATTER_LICENSE_TYPE",
                                       "license 必须是字符串", "license"))

    sv = data.get("schema_version")
    if sv is not None and not isinstance(sv, str):
        issues.append(FrontmatterIssue("FRONTMATTER_SCHEMA_VERSION_TYPE",
                                       "schema_version 必须是字符串", "schema_version"))

    meta_map = data.get("metadata")
    if meta_map is not None and not isinstance(meta_map, dict):
        issues.append(FrontmatterIssue("FRONTMATTER_META_INVALID",
                                       "metadata 必须是扁平映射", "metadata"))
    return issues


def validate_skill_package(
    root_dir: Path,
    *,
    index_slugs: set[str] | None = None,
) -> list[FrontmatterIssue]:
    """§8.7 包目录契约：只允许 SKILL.md 与 references/ scripts/ assets/，引用路径必须存在，
    不得有逃逸包根的符号链接、.git 或隐藏文件，目录索引与目录树必须一致。
    """
    issues: list[FrontmatterIssue] = []
    if not root_dir.is_dir():
        return [FrontmatterIssue("PACKAGE_NOT_DIR", f"包目录不存在：{root_dir}")]

    for entry in sorted(root_dir.iterdir()):
        if entry.name.startswith("."):
            issues.append(FrontmatterIssue("PACKAGE_HIDDEN_ENTRY",
                                           f"包内不得有隐藏文件或目录：{entry.name}"))
            continue
        if entry.name == ".git":
            issues.append(FrontmatterIssue("PACKAGE_GIT_DIR", "包内不得有 .git"))
            continue
        if entry.is_symlink():
            try:
                resolved = entry.resolve()
                resolved.relative_to(root_dir.resolve())
            except (ValueError, OSError):
                issues.append(FrontmatterIssue("PACKAGE_SYMLINK_ESCAPE",
                                               f"符号链接逃逸包根：{entry.name}"))
            continue
        if entry.is_dir():
            if entry.name not in ALLOWED_TOP_LEVEL_DIRS:
                issues.append(FrontmatterIssue(
                    "PACKAGE_DIR_NOT_ALLOWED",
                    f"包根目录只允许 references/ scripts/ assets/，发现 {entry.name}/"))
        elif entry.name != SKILL_MD_NAME:
            issues.append(FrontmatterIssue("PACKAGE_FILE_NOT_ALLOWED",
                                           f"包根目录只允许 SKILL.md，发现 {entry.name}"))

    skill_md = root_dir / SKILL_MD_NAME
    if not skill_md.is_file():
        issues.append(FrontmatterIssue("PACKAGE_SKILL_MD_MISSING", "包根目录缺少 SKILL.md"))
    else:
        text = skill_md.read_text(encoding="utf-8", errors="replace")
        for m in re.finditer(r"(references|scripts|assets)/[A-Za-z0-9._/\-]+", text):
            rel = m.group(0)
            if ".." in rel:
                issues.append(FrontmatterIssue("PACKAGE_REF_TRAVERSAL",
                                               f"引用路径含 ..：{rel}"))
                continue
            if not (root_dir / rel).exists():
                issues.append(FrontmatterIssue("PACKAGE_REF_MISSING",
                                               f"文档引用的路径不存在：{rel}"))

    if index_slugs is not None:
        if root_dir.name not in index_slugs:
            issues.append(FrontmatterIssue(
                "PACKAGE_INDEX_MISSING_ENTRY",
                f"目录树有 {root_dir.name} 但索引里没有"))
        for slug in sorted(index_slugs):
            if not (root_dir.parent / slug).is_dir():
                issues.append(FrontmatterIssue(
                    "PACKAGE_TREE_MISSING_ENTRY",
                    f"索引有 {slug} 但目录树里没有对应目录"))
    return issues
