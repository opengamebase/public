# Ecosystem Taxonomy & Source Register

> **Status: non-normative reference. Not part of specification v6.2.**
>
> This document records an external contribution (GROK BOT, 2026-11-29, Asia/Shanghai)
> about which categories an open-game resource site should cover, and which upstream
> ecosystems each category can be checked against. It is **domain knowledge for humans
> and agents**, not a contract, not an admission policy, not catalogue data, and not a
> specification amendment. The single source of truth remains
> [`../OpenGameBase技术规格书_v6.45_公开版.md`](../OpenGameBase技术规格书_v6.45_公开版.md).
> Every proposed contract change is registered separately in
> [`SPEC_GAP_REGISTER.md`](SPEC_GAP_REGISTER.md) and must go through a public, dated,
> versioned specification revision before it affects validators or runtime code.
>
> The machine-readable counterpart is
> [`../machine/ecosystem-sources.json`](../machine/ecosystem-sources.json). Humans should
> read this page; agents should read the JSON and the
> [`../machine/contract-manifest.json`](../machine/contract-manifest.json).

---

## 0. Why this exists

The project is pre-alpha. There is **no hosted catalogue, no public API, no account system
and no MCP server**. Publishing a taxonomy now is therefore not a claim that the site
covers these categories. It is a description of the ecosystem the specification is written
against, so that:

1. authors invited during cold start can be mapped to a real upstream;
2. agents can discover what the project intends to catalogue without scraping HTML;
3. specification gaps are visible **before** they become silent contract drift;
4. reviewers can see which sources were *not* verified by us.

**Admission discipline (specification §11.1):** author-submitted only. No crawling, no
mirroring, no bulk import of a third party's catalogue. Every source below is an
invitation target, an outbound link, a licence-knowledge reference or a cold-start
comparison — **never** a crawl seed.

---

## 1. The four-layer model

Do not turn everything into a downloadable item. A resource site that makes every noun a
repository ends up with empty buckets and an unmaintainable review queue.

| Layer | Role | Stored as | Review weight |
|---|---|---|---|
| **L1 Onboardable categories** | The catalogue proper | First-class item types | Full submission + SPDX gate + provenance |
| **L2 Curated references** | Small, accurate, upstream-linked lists | Metadata + outbound link, no hosted binaries in v1 | Light curation; mandatory licence field |
| **L3 Facets** | How a user narrows any L1 item | Structured fields on the item, **not** separate repositories | Contract-level, not editorial |
| **L4 Off-site entry points** | Where to run, learn, meet, publish | Outbound links on items or a single navigation page | No catalogue data |

### L1 — the five categories that must be onboardable

| # | Category | v6.1 status | Note |
|---|---|---|---|
| 1 | Runnable games (complete / demo / mini) | Covered by `games`, `game_kind` | Needs the code / data / name split (§3) |
| 2 | Assets (2D, 3D, tiles, sprites, textures, audio, fonts, UI, shaders, VFX, animation) | Covered by `assets`, `asset_type` | **One library with type facets**, not ten silos. Audio and fonts must be independently filterable |
| 3 | Templates & starter projects | Half-covered by `game_kind=template` / `framework` | Display separately from playable games or they read as unfinished games |
| 4 | Engine add-ons, plugins & extensions | **Missing as a first-class type** | The clearest gap; the thing Godot / Bevy authors actually search for |
| 5 | Agent Skills & reusable workflows | Covered by `skills` + MCP | Keep first-class, but v1 should be few and independently verifiable |

### L2 — curated references (do not open free submission)

| # | Category | v6.1 status | Note |
|---|---|---|---|
| 6 | Engines, frameworks & runtimes | `engine_type` enum only | A short annotated list. Unity / Unreal / RPG Maker are **import targets or filters**, not open-source engines. Defold is source-available under a custom licence that restricts commercialising the engine itself and must be labelled |
| 7 | Production tools (Tiled, Blender, Krita, LibreSprite, …) | Not covered | A "recommended tools" page; make the "your map is not GPL because Tiled is GPL" point explicitly |
| 8 | Libraries & middleware (physics, networking, dialogue, saves) | Not covered | Can share the L1 add-on type with a `library` facet; do not bulk-import crates.io / npm without licence checks |

### L3 — facets, not catalogues

- **Licence, split four ways:** code licence / art & audio licence / font licence / whether data is free.
- **Content freedom:** `commercial | free | open | swappable` — borrowed from
  [osgameclones](https://github.com/opengaming/osgameclones/) `content` field.
- **Engine, platform** (Windows / Linux / macOS / Android / Web / WASM), **genre**,
  **maturity** (playable / in development / unmaintained), **maintenance activity**.
- **Name / mark risk:** a plain-language note, **not** a trademark catalogue.

A single `license_spdx` field would display "GPL engine + commercial original assets" as
one open-source game. That is the single most damaging modelling shortcut in this domain.

### L4 — off-site entry points

Distribution & running (Flathub, F-Droid, itch, Lutris), compliance knowledge (SPDX,
REUSE, ClearlyDefined, CC, OFL, FSF/OSI lists, OGA FAQ), official documentation,
communities, Game Jams and news indexes. **Links only; no mirroring, no impersonating an
official store.**

One-sentence outward description, deliberately modest:

> A catalogue of games, assets, add-ons and Skills whose source and licence can be
> checked; engines, tools, distribution and communities are entry points that help you
> find and use them.

---

## 2. Source register by category

The **complete, machine-readable** register — every URL, its tier, its caveat and its
relationship to OpenGameBase — is `machine/ecosystem-sources.json`. This section records
only the decision-relevant facts per category.

### 2.1 Runnable games

| Source | What it gives | Caveat that matters |
|---|---|---|
| [Open Source Games List](https://trilarion.github.io/opensourcegames/) | Technical directory; page states 1,708 games and 325 engines/tools | Maintainer says it may be outdated. Comparison only, not a licence authority |
| [Open Source Game Clones](https://osgameclones.com/) ([data](https://github.com/opengaming/osgameclones/)) | Remakes, clones, official source releases; YAML + PR | Its `content` field is the model for our data-freedom facet. Many "as-is" non-SPDX licences |
| [Libregamewiki](https://libregamewiki.org/List_of_games) ([policy](https://libregamewiki.org/Libregamewiki:Article_policy)) | Stricter free-software encyclopaedia: source **and** applicable media must be free | Tighter than "the source is on GitHub". Item count not verified by us |
| [itch.io Open Source tag](https://itch.io/games/newest/tag-open-source) | 3,229 results at review time | **Self-declared tag, not a licence audit.** Must never be treated as a verified directory |
| [bobeff/open-source-games](https://github.com/bobeff/open-source-games/), [awesome-open-source-games](https://github.com/michelpereira/awesome-open-source-games) | Genre-sorted source links | No uniform licence verification; links rot |
| [Open Source Games Index](https://foss-gameindex.github.io/opensourcegameindex/) | Multiplayer / LAN-playable metadata | Narrow scope; maintenance must be re-checked per item |

### 2.2 Engines, frameworks & runtimes

Core upstream: [Godot](https://godotengine.org/), [Bevy](https://bevy.org/),
[Fyrox](https://fyrox.rs/), [raylib](https://www.raylib.com/),
[MonoGame](https://monogame.net/), [libGDX](https://libgdx.com/),
[Stride](https://www.stride3d.net/), [Armory 3D](https://armory3d.org/),
[Phaser](https://github.com/phaserjs/phaser), [LÖVE](https://love2d.org/),
[GDevelop](https://github.com/4ian/GDevelop), [pygame](https://github.com/pygame/pygame),
[PixiJS](https://pixijs.com/), [three.js](https://threejs.org/),
[Defold](https://defold.com/license/).

- **Enum gaps:** Fyrox, raylib, MonoGame, libGDX, Stride and Armory 3D are absent from the
  v6.1 `engine_type` enum. Bevy is in the enum but appendix K has no import preset.
- **Defold** is derived from Apache 2.0 but restricts commercialising the engine/editor
  itself. Label "source-available / custom licence"; never write "open-source engine"
  without that note.
- **GDevelop** core is MIT, but the name, logo and hosted service are separate matters.
- **Unity / Unreal / RPG Maker** appear in the enum as import targets or filters only.
- Access notes from the contributor: `phaser.io`, `blender.org` and
  `opensource.org/licenses` returned 403 and `pygame.org` 502 in that environment;
  repository/documentation entries were used instead. We have not re-tested these.

### 2.3 Engine add-ons, plugins & extensions

| Source | Caveat |
|---|---|
| [Godot Asset Store](https://store.godotengine.org/) ([announcement, 2026-05-22](https://godotengine.org/article/introducing-the-godot-asset-store/)) | New official store, shipping fully in Godot 4.7; roadmap includes future buying/selling and donations. Not every item is open. Complement it; do not become a second store |
| [Godot Asset Library](https://godotengine.org/asset-library/asset) | Deprecated, becoming read-only; indexes rather than hosts binaries. §29 should stop treating it as the primary engine entry |
| [Bevy Assets](https://bevy.org/assets/) | Community PR directory; licence lives in each repository |
| [Defold Asset Portal](https://defold.com/assets/) | Commercial terms and licence are author-declared; check each item |

**Recommendation to the specification (not yet applied):** a first-class `addon` item type
(or fourth `item_type` value), bound to `engine` and an SPDX identifier, metadata and
provenance only, linking out to the official stores.

### 2.4 Assets, audio, fonts, UI, VFX

| Source | Caveat |
|---|---|
| [OpenGameArt](https://opengameart.org/) ([FAQ](https://opengameart.org/content/faq)) | Best licence faceting (CC0, CC-BY/CC-BY-SA 3.0 & 4.0, OGA-BY, GPL 2/3), but **item-level licence ≠ file-level licence** is a known, documented trap (§29.4.1). Much of the back catalogue is 3.0 |
| [Kenney](https://kenney.nl/assets) ([support](https://kenney.nl/support)) | Consistent CC0 starter packs; still read the per-pack licence file |
| [Poly Haven](https://polyhaven.com/license) | CC0 HDRI / PBR / 3D models; site copy, logo and example renders are **outside** CC0 |
| [Freesound](https://freesound.org/help/faq/) | Options include CC0, CC-BY 4.0 **and CC-BY-NC 4.0**; much is NC. Never bulk-admit. Default filters must be able to exclude NC |
| [SIL OFL](https://openfontlicense.org/), [Font Library](https://fontlibrary.org/en/search), [Google Fonts](https://fonts.google.com/) | Google Fonts is mostly OFL but also Apache 2.0 — check per family. "Freeware" on Font Library is not a free licence |
| [Game-icons.net](https://game-icons.net/about.html) | CC BY **3.0** with required attribution. A 4.0-only whitelist would systematically reject a high-quality source |

**Consequence:** the whitelist must decide on CC-BY-3.0, CC-BY-SA-3.0, OGA-BY-4.0 and
`only` / `or-later` GPL variants *before* category design, or the gate rejects real
sources. Shaders should be reviewed under a **code** licence, not a CC asset licence.

### 2.5 Templates & starter projects

[Godot demo projects](https://github.com/godotengine/godot-demo-projects) (quality
baseline, no "official certification" wrapper — §21.7 forbids that phrasing),
[Bevy examples](https://bevy.org/examples/) (feature demos, not game templates),
[Kenney starter kits](https://kenney.nl/assets). Browse separately from playable games.

### 2.6 Production tools

[Tiled](https://www.mapeditor.org/) (GPL-2.0-or-later editor; **your maps keep your own
licence**), [LDtk](https://ldtk.io/), [Blender manual](https://docs.blender.org/manual/en/latest/),
[Krita](https://krita.org/), [Inkscape](https://inkscape.org/), [GIMP](https://www.gimp.org/),
[LibreSprite](https://libresprite.github.io/) (GPL-2.0 fork, not the current Aseprite),
[Pixelorama](https://pixelorama.org/), [Audacity](https://www.audacityteam.org/),
[LMMS](https://lmms.io/), [Ardour](https://ardour.org/). v1: a curated outbound page.

### 2.7 Libraries & middleware

[Box2D](https://box2d.org/), [Rapier](https://rapier.rs/),
[Jolt Physics](https://jrouwe.nl/jolt/), [Godot Jolt](https://github.com/godot-jolt/godot-jolt)
— the last one demonstrates that a library and an add-on are often two faces of the
same thing. Do not batch-import package registries without licence verification.

### 2.8 Agent Skills

[Official MCP Registry](https://registry.modelcontextprotocol.io/)
([about](https://modelcontextprotocol.io/registry/about)) is an **MCP server metadata
registry**, not a game-Skill catalogue, and performs no SPDX or sandbox re-run checks.
There is currently no audited game-Skill store; that absence is exactly why this category
is differentiated — and why v1 should ship only a few Skills with test commands and
offline verification. Do not scrape the registry to fill a directory.

### 2.9 Licence & compliance knowledge

[SPDX](https://spdx.org/licenses/), [REUSE](https://reuse.software/spec/),
[ClearlyDefined](https://clearlydefined.io/about), [Creative Commons](https://creativecommons.org/licenses/),
[Choose a License](https://choosealicense.com/), [FSF list](https://www.gnu.org/licenses/license-list.html),
[OSI list](https://opensource.org/licenses), [OGA FAQ](https://opengameart.org/content/faq),
[SIL OFL](https://openfontlicense.org/). Build a **queryable capability with a
disclaimer**, not another licence-list site. Every automated result must say it is not
legal advice (§16.4).

### 2.10 Distribution, learning, community & Jams

[Flathub Games](https://flathub.org/apps/category/game) (being listed is **not** proof of
open source), [F-Droid](https://f-droid.org/categories/action-game/) (the single Games
category was split in 2026; old paths 404), [itch.io](https://itch.io/),
[Lutris](https://lutris.net/) (a runner/installer, not a directory),
[Heroic](https://heroicgameslauncher.com/) (mostly proprietary storefront games).

Learning: [Godot docs](https://docs.godotengine.org/en/stable/),
[Bevy Learn](https://bevy.org/learn/). v1 links only; no self-hosted tutorial library.

Community / events: [LibreGaming](https://libregaming.org/),
[FreeGameDev](https://freegamedev.net/), [Godot forum](https://forum.godotengine.org/),
[r/opensourcegames](https://www.reddit.com/r/opensourcegames/),
[r/godot](https://www.reddit.com/r/godot/),
[Godot Wild Jam](https://godotwildjam.com/) ([#100](https://itch.io/jam/godot-wild-jam-100)),
[Ludum Dare](https://ldjam.com/), [js13kGames](https://js13kgames.com/),
[Game Off 2026](https://itch.io/jam/game-off-2026),
[GamingOnLinux](https://www.gamingonlinux.com/) (covers proprietary games too).

---

## 3. Code / media / font / data / name — mandatory facets

Borrow `content: commercial | free | open | swappable` from osgameclones, and the
stricter "media must also be free" stance from Libregamewiki, and **let the user filter**;
do not silently pick one worldview. Every L1 item should answer, in plain language:

- May it be used in a commercial game?
- Is attribution required, and in what form?
- Can the art/audio follow the code's licence?
- Is original proprietary data still required to run it?
- Might the name be someone else's mark?

No separate trademark database. This is a facet on the item.

---

## 4. What we deliberately do not build

- A trademark catalogue
- A commercial-asset comparison or storefront
- A whole-site mirror of a third-party collection (§29.5)
- Treating Lutris / Heroic as content libraries
- Bulk-importing the itch "Open Source" tag
- Auto-admitting Freesound or any NC-heavy source

---

## 5. Gaps this exposes in v6.1

Registered item-by-item, with priority and required checks, in
[`SPEC_GAP_REGISTER.md`](SPEC_GAP_REGISTER.md). Summary: add-ons lack a first-class
type; engines have an enum but no curation notes and several real engines are missing;
tools and middleware have no place; code/media/font/data are not split; distribution
destinations are not structured fields; §29 comparison set is out of date; the licence
whitelist is inconsistent with 3.0 / `only` / `or-later` / `OGA-BY` reality.

**None of these are applied by this document.** Changing the specification requires a
public, dated, versioned erratum plus validator and regression-test updates.

---

## 6. Provenance & verification limits

- Source: an external contribution (GROK BOT), delivered as `CATEGORY-SOURCES.md` on
  2026-11-29 (Asia/Shanghai). The contributor states most URLs were fetched successfully
  and marks the failures reproduced above.
- **OpenGameBase has not independently re-fetched every URL.** Counts such as OSGL
  1,708 / 325, itch 3,229 and the Godot Asset Store roadmap are the *sources' own*
  statements, not our audit results. The Godot Asset Store announcement date and the
  Jam #100 window were independently checked in the previous review batch
  ([`EXTERNAL_REVIEW_2026-11-29.md`](EXTERNAL_REVIEW_2026-11-29.md)).
- Links may rot. `machine/ecosystem-sources.json` carries a `verifiedOn` field set to the
  contributor's date and a `verifiedBy` field set to `external-contributor`, so no one
  mistakes it for a project-run audit.
- Re-review cadence: before the first real catalogue batch (30–100 verified items), then
  quarterly. Outbound links are advisory and carry no warranty.

---

## 7. 中文摘要

本文是**非规范性参考**，不是规格书修订、不是收录数据、也不代表站点已经覆盖这些类目。
当前项目仍是 Pre-alpha：没有线上目录、公开 API、账号系统或 MCP 服务。

核心建议是把资源站分成四层：**必须上架的五个主类目**（可运行游戏、素材、模板与起始
项目、引擎插件/扩展、Agent Skill）、**三个策展型参考类目**（引擎与框架、制作工具、
库与中间件）、**筛选维度**（许可证必须拆成代码 / 美术音频 / 字体 / 数据是否自由，
并说明名称是否可能是他人商标）、以及**站外入口**（分发、合规知识、文档、社区、Jam）。
只留一个 `license_spdx` 会把「代码开源、资源并不自由」误显示成一条开源游戏。

所有生态源都用于**邀请作者、做外链、补许可证知识、冷启动对照**，遵守规格 §11.1
「作者投稿、不爬取、不镜像」。完整可机读清单在 `machine/ecosystem-sources.json`。
GROK 指出的规格书缺口已逐条登记在 `SPEC_GAP_REGISTER.md`，**本文不静默修改规格书
正文**；任何合同变更必须走公开、带日期、升版本的正式勘误，并同步校验器与回归测试。

外部来源的数字（OSGL 1,708 / 325、itch 3,229 等）是对方页面的自述，不是本项目的
审计结果；部分官网在贡献方环境返回 403/502，已改用仓库或文档入口并在文中注明。
