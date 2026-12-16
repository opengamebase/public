"""SKILL.md v1.0 校验器（规格书 8.1 / 8.2）。

Web 提交与 MCP 提交**共用**本校验器，禁止各写一份。
MUST: 只做静态校验，不执行任何提交内容。
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Any

from .skill_frontmatter import parse_frontmatter, validate_frontmatter

SPEC_VERSION = "1.0"
REQUIRED_SECTIONS: tuple[str, ...] = ("What", "When", "Keywords", "Engine", "Inputs", "Outputs", "Dependencies", "Test", "Security")
ALLOWED_CATEGORIES: frozenset[str] = frozenset({
    "code_generator", "asset_processor", "game_logic", "build_pipeline",
    "testing_utility", "doc_generator", "other",
})
ALLOWED_ENGINES: frozenset[str] = frozenset({
    "godot", "unity", "unreal", "phaser", "pixi", "threejs", "pygame",
    "bevy", "defold", "love2d", "rpgmaker", "gdevelop", "other",
})
ALLOWED_INPUT_TYPES: frozenset[str] = frozenset({
    "string", "integer", "float", "boolean", "array", "object", "enum", "path", "asset_ref",
})
# 类型名大小写不敏感；引擎原生类型（TileMap/Node2D/Prefab…）归一到 object，避免各引擎命名爆炸
ALLOWED_OUTPUT_TYPES: frozenset[str] = frozenset(ALLOWED_INPUT_TYPES | {"file", "directory", "object"})
# 引擎原生类型别名 → 规范类型
_ENGINE_TYPE_ALIAS: dict[str, str] = {
    "tilemap": "object", "node": "object", "node2d": "object", "scene": "object",
    "prefab": "object", "gameobject": "object", "resource": "object", "array_node": "array",
    "字典": "object", "数组": "array", "整数": "integer", "字符串": "string", "布尔": "boolean", "浮点数": "float",
}
ALLOWED_DEP_KINDS: frozenset[str] = frozenset({"skill", "asset"})

# 安全红线：Test 段出现这些即拒绝（沙箱里绝不执行）
_FORBIDDEN_TEST_PATTERNS: tuple[re.Pattern[str], ...] = (
    re.compile(r"\brm\s+-rf\b"), re.compile(r"\bcurl\b.*\|\s*(bash|sh)\b"),
    re.compile(r"\bwget\b.*\|\s*(bash|sh)\b"), re.compile(r"\bsudo\b"),
    re.compile(r"\bchmod\s+777\b"), re.compile(r"\bnc\b.*-e\b"),
    re.compile(r":\(\)\s*\{\s*:\s*\|\s*:\s*&\s*\}"), re.compile(r"\bdd\b.*of=/dev/"),
    re.compile(r"\bgit\s+push\b"), re.compile(r"\b(npm|pip|apt)\s+install\s+.*--global\b"),
)
_TEST_COMMAND_MAX_LEN = 500
_NAME_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9 ._+/\-]{1,98}$")


@dataclass(slots=True)
class Issue:
    code: str
    section: str | None
    message: str
    severity: str = "error"          # error | warning


@dataclass(slots=True)
class SkillMdReport:
    valid: bool = True
    issues: list[Issue] = field(default_factory=list)

    def add(self, code: str, message: str, section: str | None = None, severity: str = "error") -> None:
        self.issues.append(Issue(code, section, message, severity))
        if severity == "error":
            self.valid = False

    def errors(self) -> list[Issue]:
        return [i for i in self.issues if i.severity == "error"]

    def to_dict(self) -> dict[str, Any]:
        return {
            "valid": self.valid,
            "issues": [
                {"code": i.code, "section": i.section, "message": i.message, "severity": i.severity}
                for i in self.issues
            ],
        }


def _split_sections(md: str) -> dict[str, str]:
    """按二级标题切段。标题大小写不敏感，重复标题以最后一次为准并记录。"""
    sections: dict[str, str] = {}
    current: str | None = None
    buf: list[str] = []
    duplicates: list[str] = []
    for line in md.splitlines():
        m = re.match(r"^##\s+(.+?)\s*$", line)
        if m:
            if current is not None:
                sections[current] = "\n".join(buf).strip()
            title = m.group(1).strip()
            key = next((s for s in REQUIRED_SECTIONS if s.lower() == title.lower()), title)
            if key in sections or key == current:
                duplicates.append(title)
            current = key
            buf = []
        elif current is not None:
            buf.append(line)
    if current is not None:
        sections[current] = "\n".join(buf).strip()
    return sections, duplicates  # type: ignore[return-value]


def _parse_bullets(block: str) -> list[tuple[str, str]]:
    """解析 '- `name`: type, desc' 形式，返回 [(name, rest)]。"""
    out: list[tuple[str, str]] = []
    for line in block.splitlines():
        m = re.match(r"^\s*[-*]\s+`([^`]+)`\s*[:：]?\s*(.*)$", line)
        if m:
            out.append((m.group(1).strip(), m.group(2).strip()))
    return out


def validate_skill_md(
    md: str,
    *,
    meta: dict[str, Any] | None = None,
    package_dir_name: str | None = None,
) -> SkillMdReport:
    r = SkillMdReport()
    meta = meta or {}

    if not isinstance(md, str) or not md.strip():
        r.add("SKILL_MD_EMPTY", "SKILL.md 内容为空")
        return r
    if len(md.encode("utf-8")) > 200_000:
        r.add("SKILL_MD_TOO_LARGE", "SKILL.md 超过 200KB 上限")

    # ---- 名称 ----
    name = str(meta.get("name", "") or "")
    if not name:
        r.add("NAME_MISSING", "缺少 name", "meta")
    elif not _NAME_RE.match(name):
        r.add("NAME_INVALID", "name 只允许字母数字与空格 . _ + / -，长度 2-99", "meta")

    category = str(meta.get("category", "") or "")
    if category and category not in ALLOWED_CATEGORIES:
        r.add("CATEGORY_INVALID", f"category 必须是 {sorted(ALLOWED_CATEGORIES)} 之一", "meta")

    # ---- 结构 ----
    sections, duplicates = _split_sections(md)
    for dup in duplicates:
        r.add("SECTION_DUPLICATE", f"二级标题重复：{dup}", dup)
    for sec in REQUIRED_SECTIONS:
        if sec not in sections:
            r.add("SECTION_MISSING", f"缺少必需章节 ## {sec}", sec)
        elif not sections[sec].strip():
            r.add("SECTION_EMPTY", f"章节 ## {sec} 内容为空", sec)

    # ---- Engine ----
    eng_block = sections.get("Engine", "")
    if eng_block:
        first = eng_block.splitlines()[0].strip().lower().split()[0] if eng_block.splitlines() else ""
        if first and first not in ALLOWED_ENGINES:
            r.add("ENGINE_INVALID", f"Engine 首行必须是受支持的引擎名，得到 {first!r}", "Engine")
        m = re.search(r"(\d+(?:\.\d+){0,2})", eng_block)
        if not m:
            r.add("ENGINE_VERSION_MISSING", "Engine 段未写明版本号（如 4.3）", "Engine", severity="warning")

    # ---- Inputs / Outputs ----
    for sec, types in (("Inputs", ALLOWED_INPUT_TYPES), ("Outputs", ALLOWED_OUTPUT_TYPES)):
        block = sections.get(sec, "")
        items = _parse_bullets(block)
        if block and not items:
            r.add(f"{sec.upper()}_UNPARSEABLE", f"{sec} 段需用 '- `name`: type, description' 格式", sec)
        seen: set[str] = set()
        for nm, rest in items:
            if nm in seen:
                r.add(f"{sec.upper()}_DUP_NAME", f"{sec} 中参数名重复：{nm}", sec)
            seen.add(nm)
            parts = [p.strip() for p in rest.split(",")]
            ty = (parts[0] if parts else "").lower()
            if ty and ty in _ENGINE_TYPE_ALIAS:
                ty = _ENGINE_TYPE_ALIAS[ty]
            if ty and ty not in types:
                r.add(f"{sec.upper()}_TYPE_INVALID", f"参数 {nm} 的类型 {ty!r} 不在白名单（可用：{sorted(types)}）", sec)
            if len(parts) < 2 or not parts[1]:
                r.add(f"{sec.upper()}_DESC_MISSING", f"参数 {nm} 缺少描述", sec, severity="warning")

    # ---- Keywords ----
    kw = sections.get("Keywords", "")
    if kw:
        kws = [k.strip() for k in re.split(r"[,，]", kw.splitlines()[0]) if k.strip()]
        if len(kws) < 1:
            r.add("KEYWORDS_EMPTY", "Keywords 至少一个", "Keywords")
        if len(kws) > 20:
            r.add("KEYWORDS_TOO_MANY", "Keywords 最多 20 个", "Keywords")
        for k in kws:
            if len(k) > 30:
                r.add("KEYWORD_TOO_LONG", f"关键词过长：{k[:20]}…", "Keywords")

    # ---- Dependencies ----
    dep_block = sections.get("Dependencies", "")
    if dep_block and dep_block.strip().lower() not in {"无", "none", "n/a", "-"}:
        for line in dep_block.splitlines():
            m = re.match(r"^\s*[-*]\s+`([^`]+)`", line)
            if not m:
                continue
            ref = m.group(1)
            if "@" not in ref or ref.startswith("@"):
                r.add("DEP_FORMAT_INVALID", f"依赖写法应为 skill|asset/name@>=1.0.0，得到 {ref!r}", "Dependencies")
                continue
            head, ver = ref.rsplit("@", 1)
            kind = head.split("/")[0]
            if kind not in ALLOWED_DEP_KINDS:
                r.add("DEP_KIND_INVALID", f"依赖类型必须是 skill 或 asset，得到 {kind!r}", "Dependencies")
            if not re.match(r"^[<>~^=]*\d+(?:\.\d+){0,2}$", ver):
                r.add("DEP_VERSION_INVALID", f"依赖版本写法不合法：{ver}", "Dependencies")

    # ---- Test（安全红线）----
    test = sections.get("Test", "")
    if test:
        if len(test) > _TEST_COMMAND_MAX_LEN:
            r.add("TEST_TOO_LONG", f"Test 段超过 {_TEST_COMMAND_MAX_LEN} 字符", "Test")
        for pat in _FORBIDDEN_TEST_PATTERNS:
            if pat.search(test):
                r.add("TEST_FORBIDDEN", f"Test 段含被禁止的命令模式：{pat.pattern}", "Test")
        if "timeout" not in test.lower():
            r.add("TEST_NO_TIMEOUT", "Test 段建议显式给出超时（如 timeout 60s）", "Test", severity="warning")

    # ---- Security ----
    sec_block = sections.get("Security", "")
    if sec_block:
        low = sec_block.lower()
        if "network" not in low and "网络" not in sec_block:
            r.add("SECURITY_NETWORK_UNDECLARED", "Security 段必须声明是否需要网络（沙箱永远禁用网络）", "Security")
        if "file" not in low and "文件" not in sec_block and "path" not in low:
            r.add("SECURITY_FS_UNDECLARED", "Security 段必须声明文件/路径访问范围", "Security")

    # ---- §8.7 frontmatter 可选附加层（v6.14 · G-30）----
    # 无 frontmatter 时 parse_frontmatter 返回 (None, [])，不产生任何 issue——
    # 这是「可选附加层」的关键：不得把既有记录变成事实强制迁移。
    fm_data, fm_issues = parse_frontmatter(md)
    for fi in fm_issues:
        r.add(fi.code, fi.message, fi.key or "frontmatter")
    if fm_data is not None:
        for fi in validate_frontmatter(fm_data, package_dir_name=package_dir_name, sections=sections):
            r.add(fi.code, fi.message, fi.key or "frontmatter")

    # ---- 前言元信息 ----
    head = md.split("##", 1)[0]
    if not re.search(r"schema_version", head):
        r.add("SCHEMA_VERSION_MISSING", "建议在前言写明 schema_version: 1.0", "meta", severity="warning")

    return r


# ---- 提交载荷整体校验（inputs/outputs 结构化字段与 SKILL.md 一致性）----
def validate_submission(payload: dict[str, Any]) -> SkillMdReport:
    r = validate_skill_md(str(payload.get("skill_markdown", "")), meta=payload)

    inputs = payload.get("inputs")
    outputs = payload.get("outputs")
    if not isinstance(inputs, list) or not isinstance(outputs, list):
        r.add("IO_NOT_ARRAY", "inputs / outputs 必须是数组", "meta")
        return r

    for sec, arr, types in (("Inputs", inputs, ALLOWED_INPUT_TYPES), ("Outputs", outputs, ALLOWED_OUTPUT_TYPES)):
        for item in arr:
            if not isinstance(item, dict):
                r.add(f"{sec.upper()}_ITEM_TYPE", f"{sec} 每项必须是对象", sec)
                continue
            for req in ("name", "type", "description"):
                if not str(item.get(req, "") or "").strip():
                    r.add(f"{sec.upper()}_{req.upper()}_MISSING", f"{sec} 项缺少 {req}", sec)
            ty = str(item.get("type", "") or "").strip().lower()
            ty = _ENGINE_TYPE_ALIAS.get(ty, ty)
            if ty and ty not in types:
                r.add(f"{sec.upper()}_TYPE_INVALID", f"{sec} 项 {item.get('name')} 的类型 {ty!r} 不在白名单", sec)

    # 结构化 inputs 与 SKILL.md 的 Inputs 段必须一致（防止文档与元数据漂移）
    md_names = {n for n, _ in _parse_bullets(_split_sections(str(payload.get("skill_markdown", "")))[0].get("Inputs", ""))}
    struct_names = {str(i.get("name", "")) for i in inputs if isinstance(i, dict)}
    if md_names and struct_names and md_names != struct_names:
        r.add(
            "IO_DRIFT",
            f"SKILL.md Inputs {sorted(md_names)} 与结构化 inputs {sorted(struct_names)} 不一致",
            "Inputs",
        )
    md_out = {n for n, _ in _parse_bullets(_split_sections(str(payload.get("skill_markdown", "")))[0].get("Outputs", ""))}
    struct_out = {str(i.get("name", "")) for i in outputs if isinstance(i, dict)}
    if md_out and struct_out and md_out != struct_out:
        r.add("IO_DRIFT", "SKILL.md Outputs 与结构化 outputs 不一致", "Outputs")

    tc = str(payload.get("test_command", "") or "")
    if tc:
        if len(tc) > _TEST_COMMAND_MAX_LEN:
            r.add("TEST_TOO_LONG", f"test_command 超过 {_TEST_COMMAND_MAX_LEN} 字符")
        for pat in _FORBIDDEN_TEST_PATTERNS:
            if pat.search(tc):
                r.add("TEST_FORBIDDEN", f"test_command 含被禁止的命令模式：{pat.pattern}")
    return r
