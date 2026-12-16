#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""OpenGameBase 规格书结构化校验器。

用法:
    python tools/verify_spec.py [文档路径] [--json tools/verify_report.json]

只做机器可判定的检查，输出问题清单供人工复核；不修改被检文档。
检查项: 围栏配平 / Python·JSON 语法 / 章节与附录编号 / RV 编号 /
        错误码撞号 / 交叉引用 / 环境变量 / 端点 /
        §28.0 展示授权列与 §28.2.1 DDL 一致性（G-46） / 元信息。
"""
from __future__ import annotations

import ast
import json
import os
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_DOC = ROOT / "OpenGameBase技术规格书_v6.45_公开版.md"
CN = dict(zip("零一二三四五六七八九", range(10)))


def cn2int(s: str) -> int:
    if s.isdigit():
        return int(s)
    if s == "十":
        return 10
    if s.startswith("十"):
        return 10 + CN.get(s[1:], 0)
    if "十" in s:
        a, b = s.split("十", 1)
        return CN.get(a, 0) * 10 + (CN.get(b, 0) if b else 0)
    return CN.get(s, -1)


def parse(path: Path):
    lines = path.read_text(encoding="utf-8").splitlines()
    blocks, code_lines = [], set()
    start, lang = 0, ""
    in_fence = False
    for i, line in enumerate(lines, 1):
        m = re.match(r"^```([^\s`]*)\s*$", line)
        if m and not in_fence:
            in_fence, start, lang = True, i, m.group(1) or "(none)"
            code_lines.add(i)
        elif m and in_fence and not m.group(1):
            blocks.append(dict(lang=lang, start=start, end=i,
                               text="\n".join(lines[start:i - 1])))
            in_fence = False
            code_lines.add(i)
        elif in_fence:
            code_lines.add(i)
    if in_fence:
        blocks.append(dict(lang=lang, start=start, end=len(lines),
                           text="\n".join(lines[start:]), unclosed=True))
    plain = [(i, l) for i, l in enumerate(lines, 1) if i not in code_lines]
    return lines, plain, blocks


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    path = Path(args[0]) if args else DEFAULT_DOC
    out = next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--json=")), None)
    lines, plain, blocks = parse(path)
    findings = []

    def add(cat, sev, line, msg):
        findings.append(dict(cat=cat, sev=sev, line=line, msg=msg))

    # 1. 代码块
    for b in blocks:
        if b.get("unclosed"):
            add("FENCE", "P0", b["start"], "代码块围栏未闭合")
        if b["lang"] == "(none)":
            add("FENCE", "P2", b["start"], "代码块未标注语言")
        if b["lang"] in ("python", "py"):
            src = b["text"]
            try:
                ast.parse(src)
            except SyntaxError:
                cleaned = re.sub(r"^\s*(\.\.\.|#.*省略.*)\s*$", "pass", src, flags=re.M)
                try:
                    ast.parse(cleaned)
                except SyntaxError as e:
                    add("PY_SYNTAX", "P1", b["start"] + (e.lineno or 1) - 1,
                        f"Python 片段不可解析: {e.msg}")
        if b["lang"] == "json":
            try:
                json.loads(b["text"])
            except Exception as e:
                add("JSON_SYNTAX", "P1", b["start"], f"JSON 不可解析: {str(e)[:80]}")

    # 2. 标题与编号
    heads = []
    for i, l in plain:
        m = re.match(r"^(#{2,4})\s+(.+)$", l)
        if not m:
            continue
        level, text = len(m.group(1)), m.group(2).strip()
        kind = num = None
        if (m1 := re.match(r"^第([零一二三四五六七八九十\d]+)章[：:]", text)):
            kind, num = "chapter", cn2int(m1.group(1))
        elif (m2 := re.match(r"^附录\s*([A-Za-z](?:-v\d+)?)[：:]", text)):
            kind, num = "appendix", m2.group(1)
        elif re.match(r"^RV[（(]", text):
            kind = "rvhead"
        elif (m3 := re.match(r"^(\d+)\.(\d+)(?:\.(\d+))?\s", text)):
            kind, num = "section", f"{m3.group(1)}.{m3.group(2)}"
        heads.append(dict(line=i, level=level, text=text, kind=kind, num=num))
    chapters = [h for h in heads if h["kind"] == "chapter"]
    cnums = [h["num"] for h in chapters]
    dupc = [n for n, c in Counter(cnums).items() if c > 1]
    if dupc:
        add("CHAPTER", "P0", 0, f"章号重复: {dupc}")
    missc = sorted(set(range(1, max(cnums or [0]) + 1)) - set(cnums))
    if missc:
        add("CHAPTER", "P0", 0, f"章号缺号: {missc}")
    badorder = [(a, b) for a, b in zip(cnums, cnums[1:]) if b != a + 1]
    if badorder:
        add("CHAPTER", "P1", 0, f"章号顺序异常: {badorder[:8]}")
    apps = [h for h in heads if h["kind"] == "appendix"]
    ac = Counter(h["num"] for h in apps)  # E-v3 是独立附录，不与 E 合并
    adup = {k: v for k, v in ac.items() if v > 1}
    if adup:
        add("APPENDIX", "P1", 0, f"附录标识重复: {adup}; 明细="
            + str([(h["line"], h["text"][:40]) for h in apps
                   if h["num"].split("-")[0] in adup]))
    cur = None
    for h in heads:
        if h["kind"] == "chapter":
            cur = h["num"]
        if h["kind"] == "rvhead" and cur and (m := re.search(r"第([零一二三四五六七八九十\d]+)章", h["text"])):
            if cn2int(m.group(1)) != cur:
                add("RV_HEAD", "P1", h["line"],
                    f"RV 小节写「第{m.group(1)}章」，实际位于第 {cur} 章")

    # 3. RV
    rv_def, rv_ref = [], []
    for i, l in enumerate(lines, 1):
        for m in re.finditer(r"RV-(\d+\.\d+)", l):
            rv_ref.append(("RV-" + m.group(1), i))
        m = re.match(r"^\s*(?:[-*]\s*\[[ xX]\]\s*)?\*{0,2}(RV-\d+\.\d+)\*{0,2}\b", l)
        if m:
            rv_def.append((m.group(1), i))
    dcnt = Counter(d for d, _ in rv_def)
    ddup = {d: c for d, c in dcnt.items() if c > 1}
    if ddup:
        add("RV_DUP", "P1", 0, f"RV 定义重复: {ddup}")
    bych = defaultdict(set)
    for d, _ in rv_def:
        ch, n = d[3:].split(".")
        bych[int(ch)].add(int(n))
    gaps = {str(ch): sorted(set(range(1, max(ns) + 1)) - ns) for ch, ns in bych.items()
            if set(range(1, max(ns) + 1)) - ns}
    if gaps:
        add("RV_GAP", "P2", 0, f"章内 RV 编号跳号: {gaps}")
    undef = sorted(set(d for d, _ in rv_ref) - set(dcnt))
    if undef:
        add("RV_UNDEF", "P2", 0, f"被引用但无定义行: {len(undef)} 个, 例 {undef[:25]}")

    # 4. 错误码（表格行 + 行内 `NNNN SYMBOL`）
    codes = defaultdict(lambda: defaultdict(list))
    syms = defaultdict(list)
    for i, l in enumerate(lines, 1):
        for m in re.finditer(r"(?<!\d)(\d{4})\s+`?([A-Z][A-Z0-9_]{3,})`?", l):
            codes[m.group(1)][m.group(2)].append(i)
            syms[m.group(2)].append((m.group(1), i))
        for m in re.finditer(r"\|\s*`?(\d{4})`?\s*\|\s*`?([A-Z][A-Z0-9_]{3,})`?\s*\|", l):
            codes[m.group(1)][m.group(2)].append(i)
            syms[m.group(2)].append((m.group(1), i))
    for code, names in codes.items():
        if len(names) > 1:
            add("CODE_CONFLICT", "P0", min(min(v) for v in names.values()),
                f"错误码 {code} 对应多个符号: "
                + str({k: v[:4] for k, v in names.items()}))
    for sym, occ in syms.items():
        nums = set(n for n, _ in occ)
        if len(nums) > 1:
            add("CODE_CONFLICT", "P0", occ[0][1],
                f"符号 {sym} 对应多个码: {sorted(nums)}")

    # 5. 交叉引用（X.Y 形式的节引用）
    section_ids = set(h["num"] for h in heads if h["kind"] == "section")
    dead = Counter()
    for i, l in plain:
        for m in re.finditer(r"(?<!\d)(\d{1,2}\.\d{1,2})(?!\.\d|\d)", l):
            sid = m.group(1)
            if sid not in section_ids:
                dead[(sid, i)] += 1
    dead_ids = sorted(set(s for s, _ in dead), key=lambda x: (int(x.split(".")[0]), int(x.split(".")[1])))
    if dead_ids:
        add("XREF", "P2", 0, f"引用了不存在的小节号（需人工判读，含版本号/比例误报）: {dead_ids[:60]}")

    # 6. 环境变量 vs config.py
    env_keys, cfg_keys = set(), set()
    for i, l in enumerate(lines, 1):
        if 3946 <= i <= 4035 and (m := re.match(r"^([A-Z][A-Z0-9_]{2,})=", l)):
            env_keys.add(m.group(1))
        if (m := re.match(r"^\s{4}([a-z][a-z0-9_]{2,}):\s", l)) and 110 <= i <= 145:
            cfg_keys.add(m.group(1))
    cfg_upper = set(k.upper() for k in cfg_keys)
    add("ENV", "INFO", 0, f"附录A {len(env_keys)} 项 / 1.4 config 字段 {len(cfg_keys)} 项; "
        f"config 中未在附录A出现的: {sorted(cfg_upper - env_keys)}")

    # 7. 端点
    eps = Counter()
    for i, l in enumerate(lines, 1):
        for m in re.finditer(r"/api/v1/[A-Za-z0-9_\-/{}.]+", l):
            eps[m.group(0).rstrip(".,;:）)`")] += 1
    add("ENDPOINT", "INFO", 0, f"出现 {len(eps)} 个不同 /api/v1 路径, 共 {sum(eps.values())} 次")

    # 8. G-46：§28.0 红线表点名的展示授权列必须真实存在于 §28.2.1 DDL（2026-12-15 锁定）
    def _span(prefix: str, level: int):
        """标题区间 [start, end)（1-based 行号，含标题行）；找不到返回 None。"""
        idx = next((i for i, h in enumerate(heads)
                    if h["level"] == level and h["text"].startswith(prefix)), None)
        if idx is None:
            return None
        start = heads[idx]["line"]
        end = len(lines) + 1
        for h in heads[idx + 1:]:
            if h["level"] <= level:
                end = h["line"]
                break
        return start, end

    s280, s2821 = _span("28.0 ", 3), _span("28.2.1 ", 4)
    g46_ok = False
    if s280 is None or s2821 is None:
        add("SHOWCASE_OPT_IN", "P1", 0,
            "未找到 §28.0 或 §28.2.1 标题，G-46 锁定无法解析（解析为空即失败）")
    else:
        body280 = "\n".join(lines[s280[0] - 1:s280[1] - 1])
        body2821 = "\n".join(lines[s2821[0] - 1:s2821[1] - 1])
        ddl = re.search(r"CREATE TABLE usage_claims \((.*?)\n\);", body2821, re.S)
        ddl_cols: set[str] = set()
        if ddl:
            for ln in ddl.group(1).splitlines():
                s = ln.strip()
                if not s or s.startswith("--") or s.startswith("{"):
                    continue
                mm = re.match(r"^([a-z_][a-z0-9_]*)\s", s)
                if mm:
                    ddl_cols.add(mm.group(1))
        # §28.0 里所有反引号限定的 table.column 引用：红线表只讲 usage_claims，
        # 任何列名都必须真的存在于 §28.2.1 DDL（不限 showcase_opt_in 后缀）。
        refs = re.findall(r"`([a-z_][a-z0-9_]*)\.([a-z_][a-z0-9_]*)`", body280)
        named = set(re.findall(r"(?<![\w.])([a-z_][a-z0-9_]*showcase_opt_in)\b", body280))
        named |= {c for _, c in refs if c.endswith("showcase_opt_in")}
        if not ddl_cols:
            add("SHOWCASE_OPT_IN", "P1", s2821[0],
                "§28.2.1 usage_claims DDL 解析为空，G-46 锁定无法判定")
        if not refs and not named:
            add("SHOWCASE_OPT_IN", "P1", s280[0],
                "§28.0 未点名任何 table.column 或 showcase_opt_in 列，G-46 锁定无法判定")
        for table, col in refs:
            if table != "usage_claims":
                add("SHOWCASE_OPT_IN", "P0", s280[0],
                    f"§28.0 引用了非 usage_claims 的列 {table}.{col}"
                    "（G-46：作者同意按声明逐条记录，不是条目级授权）")
            elif ddl_cols and col not in ddl_cols:
                add("SHOWCASE_OPT_IN", "P0", s280[0],
                    f"§28.0 引用的 {table}.{col} 不在 §28.2.1 DDL 列集合中")
        for col in sorted(named):
            if ddl_cols and col not in ddl_cols:
                add("SHOWCASE_OPT_IN", "P0", s280[0],
                    f"§28.0 点名的 {col} 不在 §28.2.1 DDL 列集合中")
        want = {"downstream_showcase_opt_in", "author_showcase_opt_in"}
        if named and named != want:
            add("SHOWCASE_OPT_IN", "P0", s280[0],
                f"§28.0 点名的展示授权列集合为 {sorted(named)}，应为两个声明级开关 {sorted(want)}")
        g46_ok = bool(ddl_cols) and bool(refs or named)
    # 全文（含代码块与表格）：不得出现未限定为 downstream_ / author_ 的裸 showcase_opt_in；
    # 这同时锁住 items.showcase_opt_in 这类条目级引用。
    for i, l in enumerate(lines, 1):
        for _ in re.finditer(r"(?<!downstream_)(?<!author_)\bshowcase_opt_in\b", l):
            add("SHOWCASE_OPT_IN", "P0", i,
                f"出现未限定为 downstream_/author_ 的 showcase_opt_in: {l.strip()[:120]}")
    if g46_ok and not any(f["cat"] == "SHOWCASE_OPT_IN" for f in findings):
        add("SHOWCASE_OPT_IN", "INFO", s280[0],
            "G-46 锁定通过: §28.0 点名 " + ", ".join(f"{t}.{c}" for t, c in refs)
            + f"; §28.2.1 DDL 解析出 {len(ddl_cols)} 列; 全文无裸 showcase_opt_in")

    # 9. 元信息
    meta = dict(title=lines[0], first_version=re.findall(r"v\d+\.\d+", " ".join(lines[:10])),
                last_line=lines[-1], chapters=len(chapters), max_chapter=max(cnums or [0]),
                appendices=[h["num"] for h in apps],
                rv_defs=len(rv_def), rv_unique=len(dcnt), rv_by_chapter={str(k): len(v) for k, v in sorted(bych.items())},
                rv_total_claimed=re.findall(r"回归验证项\s*\*\*(\d+)\s*条", " ".join(lines[-40:])),
                blocks=len(blocks), block_langs=dict(Counter(b["lang"] for b in blocks)))

    try:
        doc_path = str(path.resolve().relative_to(ROOT))
    except ValueError:
        doc_path = path.name
    report = dict(doc=doc_path.replace("\\", "/"), lines=len(lines), meta=meta,
                  counts={s: sum(1 for f in findings if f["sev"] == s)
                          for s in ("P0", "P1", "P2", "INFO")},
                  findings=findings)
    dest = Path(out) if out else ROOT / "tools" / "verify_report.json"
    dest.parent.mkdir(parents=True, exist_ok=True)
    # 原子写：先写临时文件再 os.replace。write_bytes 固定 LF（Windows 下 write_text 会按
    # os.linesep 写 CRLF，与 .gitattributes 冲突）。
    # 2026-12-07 实测：Windows 上若目标文件被编辑器/文件监视器以拒绝截断的共享模式持有，
    # pathlib 的 write_bytes（mode='wb'）抛 OSError errno=22（ERROR_INVALID_PARAMETER），
    # 而 open('r+b') 与 os.replace 均正常。os.replace 走 MoveFileEx，且能避免写到一半的残缺报告。
    payload = (json.dumps(report, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    tmp = dest.with_name(dest.name + ".tmp")
    tmp.write_bytes(payload)
    os.replace(tmp, dest)

    print(f"文档: {path.name}  {len(lines)} 行 / {len(blocks)} 代码块")
    print(f"元信息: {json.dumps(meta, ensure_ascii=False)[:900]}")
    print(f"发现: {report['counts']}")
    for f in findings:
        if f["sev"] in ("P0", "P1"):
            print(f"  [{f['sev']}] L{f['line']:<5} {f['cat']:<14} {f['msg'][:300]}")
    print(f"完整报告: {dest}")
    p0 = report["counts"]["P0"]
    p1 = report["counts"]["P1"]
    if p0 or p1:
        print(f"FAIL: 规格书完整性要求 P0=0 且 P1=0，实际 P0={p0} P1={p1}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
