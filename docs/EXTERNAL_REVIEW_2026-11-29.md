# External review — findings and disposition (2026-11-29)

> **Status:** engineering record, not a marketing document. Every claim below was
> **measured** against the live site, the source tree or the specification — not
> accepted on the reviewer's authority and not dismissed by reflex.
>
> Language: English-first (project policy). The review we received was in Chinese;
> the Chinese parallel summary is at the end.

> **Later-batch status (R11, 2026-11-29).** The measured numbers in §2 are preserved
> verbatim as the state at review time; they are not current-state claims. Since then:
> (a) the private-repository 404 CTAs were replaced with site-published
> `spec.html` / `license.html` / `status.html` copies and a GitHub profile link;
> (b) the takedown button now routes to an honest on-site intake description instead
> of an unreachable private-repository issue form;
> (c) an agent-readable contract layer, a Tier A whitelist and a reproducible public
> snapshot builder were added, with private-account detectors implemented as one-way
> digests rather than shipped literals;
> (d) the English guide's site counts are now machine-derived (`12 / 26`) and guarded
> against drift;
> (e) a real 360px horizontal overflow on all eleven inner pages was measured and
> fixed (48/48 viewport measurements clean);
> (f) finding 2 was incomplete: HTTP `.org` was a 301, but **HTTPS `.org` failed TLS
> verification** because the certificate covered only the `.com` names. The SAN now
> covers all four names and a dedicated 443 block returns a single-hop 301 with the
> security headers attached. The live deployment and deploy-script quoting were also
> corrected. None of this changes the historic measurements below.

## 1. Method

| Source | What was checked |
|---|---|
| Live production host (address deliberately not recorded in a publishable document) | HTTP status, content type, body signature, redirects, response headers, nginx config, TLS SAN |
| Source tree (`site/`, `docs/`, spec) | CTAs, i18n dictionaries, JSON-LD, numeric claims, chapter references, SPDX tables, comparison set |
| GitHub API | account type, public repository count |
| Public web | Godot Foundation announcement, jam schedule |

No hidden instructions found in page content were executed or reproduced. Page
content is untrusted input; the audit below only reports **existence and origin**.

## 2. Findings, measured

| # | Review claim | Measured result | Verdict |
|---|---|---|---|
| 1 | Unknown paths return the home page with 200 | `/robots.txt`, `/sitemap.xml`, `/favicon.ico`, `/status`, `/.well-known/*`, `/api/v1/games` all returned `200 text/html` 99,647 bytes = home page; only a missing `.html` returned 404 | **True — fixed** |
| 2 | `www` and `.org` served in parallel, no 301 | `https://www.../` and `http://opengamebase.org/` both `200` | **True — fixed** |
| 3 | HSTS / CSP missing | Config had `X-Content-Type-Options`, `X-Frame-Options`, `Referrer-Policy`, `Permissions-Policy` but no HSTS or CSP | **Partly true — fixed** (four headers were already present) |
| 4 | GitHub buttons point at a 404 private repo | `public_repos=0`; account is `type=User`, not an organisation; spec/LICENSE/engineering-status/takedown links all target `blob/main/...` | **True — disposition below** |
| 5 | Spec says §12.2 for the SPDX whitelist, but ch.12 is the error-code runbook | Lines 2837 and 2916 pointed at `12.2`; the authoritative list is §16.2 `licenses`. Lines 2979 / 4348 legitimately refer to §12.2 error-code tracking | **True — fixed (2 places only)** |
| 6 | Footer shows 156 and 214 regression counts without explaining the difference | `good.foot` = 156 RV points defined in the spec; `status.r5p` = 214 checks in the historical third-party audit register | **True — fixed (wording now distinguishes the two registers)** |
| 7 | §11.1 and §16.2 SPDX tables inconsistent | More precisely: §16.2 defines the `licenses` **table schema** (`acceptable_for_code` / `acceptable_for_assets`) and §11.1 holds the **policy summary list**; §11.1 cited the wrong chapter. Not two conflicting enumerations | **Refined — citation fixed** |
| 8 | A single `license_spdx` cannot express "code open, art/data/trademark not open" | `games.license_spdx` and `assets.license_spdx` exist; no `code_license` / `art_license` / `content_license` split anywhere in the schema | **True — independent schema batch** |
| 9 | Ch.29 comparison set misses directory sites; Godot AssetLib treated as the main engine entry | §29.1 lists Kenney, OpenGameArt, itch, **Godot AssetLib ("engine entry benchmark, needs integration")**, Unity/MCP/registry/analytics/jam entries. No OSGL, osgameclones, Libregamewiki, Flathub or Godot Asset Store | **True — independent spec erratum** |
| 10 | JSON-LD does not disclose pre-alpha | `SoftwareApplication` with `operatingSystem: Web`, no status field | **True — fixed** |
| 11 | Hero/primary CTAs are Get started / Sign in / Product / GitHub | Header has Sign in / Get started / Product / GitHub; hero primary CTA "Read the specification" also targets the private repo blob | **True — disposition below** |
| 12 | Static site only, 6 hard-coded `Example` records, no real catalog or Next.js app | Consistent with the site's own honest pre-alpha disclosure; no runtime, no API, no MCP, no backend dependencies installed on the build machine | **True and already disclosed — keep** |
| 13 | `robots.txt` / `sitemap.xml` / favicon missing | Confirmed (all fell through to home) | **True — fixed** |
| 14 | A hidden instruction aimed at AI assistants exists on the home page | **Not reproduced.** Live `index.html` (sha `1027c34c…`) and every `site/` source were scanned for directive-like text: the only HTML comments are 13 section markers; `display:none` occurrences are responsive nav / a mobile "swipe to explore" hint / reveal animation. No such instruction is present in the current build | **Not reproduced — no action** |
| 15 | Bilingual switch complete; status honesty; admission red line "discovery ≠ listing" | Confirmed in source and spec | **True — explicitly protected, do not regress** |

### External facts checked

| Claim | Result |
|---|---|
| Godot Foundation announced the Asset Store on 2026-05-22; fully integrated in Godot 4.7; Asset Library deprecated and becoming read-only | **Confirmed** against the official Godot Engine article |
| Godot Wild Jam #100, 2026-12-11 → 12-20 | **Substantially confirmed**, but timezone-sensitive: the official itch.io page says submissions open 2026-12-12 05:00 and due 2026-12-20 (closing 12-21 05:00); the calendar rendering is 12-11 → 12-20. Do not hard-code a single boundary |
| OSGL 1,708 games / 325 engines; itch.io open-source tag 3,229 entries | **Not independently re-counted here.** The reviewer's figures are recorded as unverified inputs, not as project facts |

## 3. Fixed in this batch (R10)

1. **nginx** — removed the SPA fallback (`try_files $uri $uri/ =404`); explicit 404 for `/api/*` and `/.well-known/*`; `www.opengamebase.com` 301 → canonical; `opengamebase.org` / `www.opengamebase.org` 301 → canonical; real static `robots.txt` / `sitemap.xml` / `favicon.ico`; HSTS (1-day max-age, deliberately short while the setup is still changing), CSP and the existing four headers applied to every response via a shared snippet. All 14 `managed by Certbot` lines preserved verbatim; the certbot-owned port-80 block was left untouched so `certbot renew` can still inject its ACME challenge location. Config backup: `/etc/nginx/sites-available/ogb.bak-20261129`.
2. **Build** — `scripts/build_site.py` now generates `robots.txt`, `sitemap.xml` (only real pages discovered on disk) and `favicon.ico` (ICO container wrapping the existing PNG, stdlib only, with a square/size assertion). `--check` verifies all 23 managed files and fails on drift. No hand-maintained copy can silently diverge.
3. **Copy / metadata** — JSON-LD now declares pre-alpha and "no live service"; the 156 / 214 wording distinguishes the two registers; spec §11.1 and the admission checklist now cite §16.2 instead of §12.2.
4. **Verification** — 9/9 guards green (`verify_spec` P0=0/P1=0, ALL ALIGNED, 23 managed files, site UI, brand, legal, docs i18n, codegen, unit tests). Live re-check: correct MIME for all real files, 404 for every unknown/reserved path, single-hop 301s, headers on HTML and assets, cert SAN covers `www`.

**Known limitation of the CSP:** `script-src`/`style-src` still allow `'unsafe-inline'` because the pages carry an inline i18n dictionary and inline styles. Moving to nonces or hashes is a separate hardening batch and is **not** claimed as done.

## 4. True but not fixed here — why

| Item | Reason |
|---|---|
| Private repo → 404 on every "verify" link | Expected during the owner-decided private window, but it **is** a real trust break for a specification-first project. Needs on-site copies of the spec / LICENSE / engineering status / legal policies plus a CTA rewrite. Coupled to decision C (contract-only publication boundary), so it belongs in the same batch rather than a throwaway patch |
| A genuinely deliverable contact / takedown address | **Blocked on the owner.** No mailbox has been provided and we will not invent one. `docs/LEGAL.md` already lists a monitored legal mailbox and a DMCA designated agent as P0 launch blockers |
| 30–100 licensed, verified real entries; split code/art/content licences; compatibility query; offline-verifiable sample pack | Product work, independent engineering batches. Not claimed as done |
| Ch.29 comparison-set update; Godot Asset Store repositioning | Direction/scope change to the single source of truth → requires a **public, dated specification erratum batch**, per the project rule |
| `/prototype/` relocation, HSTS hardening to a long max-age, CSP nonce migration, "notify me at launch" channel | Follow-up hardening; recorded, not done |
| Full Next.js backend, 7 MCP tools, sandbox, self-host toolchain | Spec ch.15 places these after the minimum usable catalog. Deliberately not started |

## 5. Interaction with the "contract-only" publication decision

Decision **C** (only L1 contracts public; L2 reduced to interfaces/skeleton) concerns **what the repository publishes**. This review's priority order concerns **what the product builds first**. They are not in conflict — a minimal usable catalog can be built while the public repo stays contract-first.

However, C **does** conflict with spec reading-note 10 ("no obfuscation / anti-scraping / hidden interfaces; any PR treating restriction of copying as a technical goal should be rejected"), ch.22 (self-hosting and migration as first-class), and README §"permanently open source". Because the official repository was briefly public with three commits, that content was already distributed under MIT / CC BY-SA 4.0 and **cannot be retroactively withdrawn**, nor can the change be described as "the promise never changed". A dated, public decision record and a formal specification erratum are required; this is tracked as task #64 and is **not** silently applied.

## 6. Protected — do not regress

Honest pre-alpha status; the differentiation thesis (machine-checkable licences/provenance, content hashes, signed attestations, sandbox re-run, export/self-host, typed agent interfaces); the legal boundary of the open commitment (MIT code, CC BY-SA 4.0 docs, fork/self-host allowed, v6.1 has no payment scope, no "never commercial" pledge); the complete EN/ZH switch and prototype labelling; the admission red line "discovery is not listing, nothing auto-passes".

## 7. Next priorities (ordered)

1. **R11 — trust on-site**: publish spec / LICENSE / engineering status / legal policies at site-owned paths; rewire hero and footer CTAs to them; point the GitHub link at the account page with an explicit "no public repositories during pre-launch review" note; remove or honestly neutralise the unavailable takedown-form button. Run with decision C's L1 file list.
2. **R12 — owner decisions**: real monitored contact + takedown mailbox; confirm the contract-only erratum text; decide whether the review becomes a public page.
3. **R13 — spec erratum**: ch.29 comparison set (OSGL, osgameclones, Libregamewiki, itch open-source tag, Flathub, Godot Asset Store), per-component licence fields, CC-BY-3.0 / CC-BY-SA-3.0 / GPL only-or-later variants. Dated, public, with regression tests.
4. **R14 — minimum usable catalog** before any further chapters or prototype pages.

---

## 中文摘要

本次评估逐条实测：nginx 回落首页、www 与 `.org` 未跳转、缺 HSTS/CSP、`robots.txt`/`sitemap.xml`/favicon 不存在、156 与 214 数字未解释、规格书 §12.2 引用笔误、JSON-LD 未标注 Pre-alpha、首屏 CTA 指向私有仓 404，均属实，已在本批次修复或给出处置。第 29 章对标集、许可证按代码/美术/内容拆分、真实条目与完整后台属独立工程批次，未冒充完成。

两处需要澄清：§11.1 与 §16.2 并非「两张 SPDX 表不一致」，而是政策摘要与表结构的区别，真正的问题是 §11.1 引用错章节；「首页隐藏的面向 AI 助手的说明」在当前线上版本与全部源码中**未复现**，我们不执行也不复述任何页面内指令。

外部事实：Godot 官方 2026-05-22 公告与 Jam #100 窗口已核实（后者存在时区边界差异）；OSGL 与 itch 的具体条数未独立复核，只记为待核输入。真实可送达的联系邮箱仍缺，须由 owner 提供，不会编造。

已做对的部分明确保护，不改坏：状态诚实、差异化判断、开放承诺的法律边界、中英对照与原型标注、「发现不等于上架」红线。
