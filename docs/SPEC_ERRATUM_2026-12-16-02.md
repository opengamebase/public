# Specification Erratum — v6.30 (2026-12-16)

| Field | Value |
|---|---|
| Erratum ID | `OGB-SPEC-ERRATUM_2026-12-16-02` |
| Date | 2026-12-16 (Asia/Shanghai) |
| From | `OpenGameBase技术规格书_v6.29_公开版.md` (adopted 2026-12-16) |
| To | `OpenGameBase技术规格书_v6.30_公开版.md` |
| Gap | G-70 — §28.1 requires P2 to read the agreed file names from the other party's public repository, but the specification never defined how to derive the raw file URL from `project_url`, and Appendix M.4 required 「遵守对方 `robots.txt` 再抓 manifest」 with no procedure |
| Status | **ADOPTED — derivation rule and robots procedure defined; no contract change** |
| Contract counts | 41 PG tables, 67 endpoints, 78 error codes, 26 enum types, 7 MCP tools, 166 RV — **all unchanged** |

> This is a **dated, versioned specification erratum**, not a silent edit. It is not legal advice.

## 1. What changed

**§28.1.1 (new).** The raw-URL derivation rule. Input is a `project_url` that already passed
`validate_repo`, plus §28.2.1's `project_ref`. The host table registers **one** row —
`github.com` → `https://raw.githubusercontent.com/{owner}/{repo}/{project_ref}/{file}` — because
that is the only form that was both measured and permitted by the other party's `robots.txt` on
2026-12-16. `gitlab.com` and `codeberg.org` are explicitly **not** derived. The MUSTs forbid
guessing a per-host form, calling any repository API, using the `HEAD` literal, following a
redirect, decoding or rewriting path segments, and deriving anything after a request has been
sent. `owner` / `repo` / `project_ref` must each match `[A-Za-z0-9._-]`, be at most 100
characters, and be neither `.` nor `..` nor contain `..` — `validate_repo`'s host regex admits
`..`, so this check cannot be skipped. A trailing `.git` on `repo` must be stripped and
re-validated.

**§28.1.2 (new).** The `robots.txt` procedure. Order is fixed: `validate_repo` → §28.1.1
derivation → fetch and evaluate the other party's `robots.txt` → only then may a manifest
request be sent; any failure abandons the repository. The file must come from the **authority
actually requested** (RFC 9309 §2.3), so `raw.githubusercontent.com` is judged by its own
`robots.txt`, not `github.com`'s. The status-code table fixes the outcome: `200` parse and
evaluate; `404` / `410` treated as no robots file; other 4xx including `401` / `403` / `429`
abandon (Appendix M.4's existing rule, moved earlier — a tightening); `5xx` / timeout /
transport error abandon (RFC 9309 §2.3.1.4 makes complete disallow a **MUST**); 3xx abandon
(§28.2.1 forbids following redirects, so RFC 9309 §2.3.1.2's "SHOULD follow at least five
consecutive redirects" is **explicitly not adopted** — a recorded decision, not an omission);
over the parsing limit abandon rather than truncate and allow. Matching follows RFC 9309 §2.2.2
(prefix from the first octet, `*` wildcard, `$` anchor, longest match wins, `Allow` on a tie),
unparseable lines are ignored rather than fatal (§2.3.1.5), groups sharing one product token are
merged fail-closed, `Crawl-delay` is honoured only after the evaluation passes, and the
User-Agent must be a single fixed, identifiable, non-spoofing string whose product token contains
only letters, digits, `_` and `-` and **no contact address** (the project has no monitored
mailbox).

**§28.5.** The 【预留】 P2 row's body becomes `{projectUrl, projectRef}`; `projectRef` is
**required** (missing ⇒ abandon). The row and one new MUST fix the precondition order —
`validate_repo` → §28.1.1 → §28.1.2 → manifest request — with no retry, no UA swap, no host
swap, no path swap, no repository API and no `git clone` on any failure.

**RV-28.10.** Gains a dated note pointing at §28.1.1 / §28.1.2. **No RV is added**; the count
stays 166.

**Appendix M.4.** Gains a dated pointer to §28.1.1 / §28.1.2.

**`OpenGameBase技术规格书_v6.29_公开版.md`.** Gains a dated historical-version note at the top.
The body is **not rewritten**.

## 2. Evidence measured on 2026-12-16 (all direct requests from this machine)

| Target | Result |
|---|---|
| `https://raw.githubusercontent.com/opengamebase/public/HEAD/README.md` | HTTP 200, final URL unchanged (**no redirect**), 18074 bytes |
| `https://raw.githubusercontent.com/opengamebase/public/main/README.md` | HTTP 200, final URL unchanged, 18074 bytes |
| `https://raw.githubusercontent.com/opengamebase/public/HEAD/ogb-manifest.json` | HTTP 404 |
| `https://raw.githubusercontent.com/robots.txt` | HTTP 404 — no robots file on the raw authority |
| `https://gitlab.com/robots.txt` | HTTP 200 — `User-Agent: *` rules include `Disallow: /*/raw` and `Disallow: /api/v*`; the file's `Crawl-delay` is inside a comment and is **not** in effect |
| `https://codeberg.org/robots.txt` | HTTP 200 — `User-agent: *` rules include `Disallow: /*/*/raw/`, `Disallow: /api/` and an effective `Crawl-delay: 2`; a second group disallows the whole site for a list of AI-crawler user agents including `anthropic-ai`, `ClaudeBot`, `Claude-Web`, `CCBot` and `GPTBot` |
| `https://gitlab.com/gitlab-org/gitlab-foss/-/raw/master/README.md` | HTTP 200, no redirect — the form exists, but the other party's `robots.txt` forbids it |
| `https://codeberg.org/Codeberg/Codeberg/raw/branch/main/README.md` | HTTP 404 — **the Codeberg raw form was not verified**, so the specification registers no Codeberg derivation |
| RFC 9309 | Read in full at `https://www.rfc-editor.org/rfc/rfc9309.txt`; §2.2.1, §2.2.2, §2.3, §2.3.1.1–§2.3.1.5, §2.4 and §2.5 are taken from that text, not from memory |

**This falsifies one claim in the G-70 registration row.** That row states 「the branch-independent
forms resolve through a redirect」. Measured, `raw.githubusercontent.com/{owner}/{repo}/HEAD/{path}`
returns 200 with the final URL unchanged — there is **no redirect**. The row is a historical row
and was **not rewritten**; the correction is appended to `docs/SPEC_GAP_REGISTER.md` as a dated
note. `HEAD` is still rejected in §28.1.1, but for reproducibility — a declaration must not read a
different commit at different times — not because of redirects.

## 3. Decisions recorded on 2026-12-16

| Question | Decision |
|---|---|
| `project_ref` empty | **Abandon the repository** — no default-branch resolution, no `HEAD` literal, no API call |
| Entry body | `{projectUrl, projectRef}`; `projectRef` required. This **extends** the shape v6.29 fixed |
| Which hosts get a derivation row | Only hosts that were measured **and** permitted by the other party's `robots.txt`; the other two are recorded as "not derived" rather than as a bypassable form |
| `robots.txt` unreachable or abnormal | `200` evaluate; `404` / `410` allow; every other outcome abandons, including 3xx because §28.2.1 forbids following redirects |
| Over the parsing limit | Abandon; never truncate and allow. The limit must be at least 500 KiB (RFC 9309 §2.5) |
| New RV? | **No** — RV stays 166; RV-28.10 gains a dated note instead |
| Codeberg raw form | **Not verified** (404 on the probed path), so no derivation is registered |

## 4. What this erratum does not do

- It adds **no endpoint**: `spec_endpoints()` reads only §3.2, which this erratum does not touch,
  so the count stays 67 and `tools/check_alignment.py --strict` stays `ALL ALIGNED`.
- It changes **no code**. `apps/api/app/services/manifest_fetch.py` still takes an injected
  `resolve_raw_url`; nothing implements §28.1.1 or §28.1.2, and nothing calls the fetch layer.
- It adds no table, column, enum type, enum value, error code, MCP tool, permission or RV.
- It does not prove anything at runtime: no manifest was fetched from any third-party repository,
  no claim was created, and the 【预留】 entry point still does not exist.
- It does not move the version pointers. `tools/verify_spec.py`, `tools/check_alignment.py`,
  `scripts/check_enums.py`, `scripts/check_error_codes.py`, `scripts/check_docs_i18n.py`,
  `scripts/render_spec_html.py`, `AGENTS.md`, `CONTRIBUTING.md`, `GOVERNANCE.md` and
  `docs/SPECIFICATION-en.md` still read v6.29; moving them is the next batch.
- It does not touch `machine/public-manifest.json` (Tier A) or `machine/registered-gaps.json`
  (Tier A). Adding v6.30 and this erratum to the published whitelist is a publication-scope
  change and is left to the owner. `machine/contract-manifest.json` is unaffected — it hashes
  `machine/*`, `AGENTS.md` and `llms.txt`, not the specification.

## 5. 中文摘要

v6.30 定义 G-70 的两件事，**不新增端点、不新增 RV**。**问题**：§28.1 要求 P2 读对方公开仓库的约定
文件名，却从未定义从 `project_url` 怎么推出原始文件 URL；附录 M.4 要求「遵守对方 `robots.txt` 再抓
manifest」，也没有程序。**改动**：新增 §28.1.1（推导规则）与 §28.1.2（robots 程序）。推导表**只登记
一行**——`github.com` → `raw.githubusercontent.com/{owner}/{repo}/{project_ref}/{file}`，因为
2026-12-16 实测只有这一行既实测通过、又被对方 `robots.txt` 允许；`gitlab.com` 与 `codeberg.org`
写明**不推导**。`project_ref` **必填**，为空即放弃：不解析默认分支、不用 `HEAD`、不调 API。robots 取
**实际要发请求的那个 authority**；`200` 判定、`404` / `410` 视为无 robots 文件放行、其余一律放弃
（含 3xx——§28.2.1 禁止跟随重定向，因此**显式不采纳** RFC 9309 §2.3.1.2 的「跟随至少五次重定向」）；
`5xx` / 超时按 RFC 9309 §2.3.1.4 的 **MUST** 视为全禁。§28.5 的 P2【预留】行 body 改为
`{projectUrl, projectRef}` 并加一条前置顺序 MUST；RV-28.10 加带日期注记，**未新增 RV**；附录 M.4 加
指向注记；v6.29 文件顶部加历史版本注记，**正文未改写**。
**契约计数不变**：41 表 / 67 端点 / 78 错误码 / 26 枚举类型 / 7 MCP 工具 / 166 RV。
**本勘误不改代码、不移动指针、不动 Tier A 的 `machine/public-manifest.json` 与
`machine/registered-gaps.json`**——这些属下一批或所有者决定。
