# Notices

The skills in `library/` are copied unchanged from the projects below (apart from the `name:` line, which matches each folder name, and descriptions trimmed to the 1,024-character limit where noted). Each project's licence is in `licenses/`.

| Source | Licence | Skills |
|---|---|---|
| [AgriciDaniel/claude-ads](https://github.com/AgriciDaniel/claude-ads) | MIT | 34 |
| [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) | MIT | 33 |
| [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify) | Apache-2.0 | 1 |
| [Jakeschincariol/closer-skill](https://github.com/Jakeschincariol/closer-skill) | MIT | 11 |
| [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) | Apache-2.0 | 22 |
| [LinklyAI/best-skills](https://github.com/LinklyAI/best-skills) | CC-BY-4.0 | 1 |
| [Nutlope/hallmark](https://github.com/Nutlope/hallmark) | MIT | 1 |
| [OthmanAdi/planning-with-files](https://github.com/OthmanAdi/planning-with-files) | MIT | 1 |
| [Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach) | MIT | 1 |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | MIT | 25 |
| [affaan-m/ecc](https://github.com/affaan-m/ecc) | MIT | 71 |
| [anthropics/skills](https://github.com/anthropics/skills) | Apache-2.0 | 14 |
| [blader/humanizer](https://github.com/blader/humanizer) | MIT | 1 |
| [browser-use/browser-use](https://github.com/browser-use/browser-use) | MIT | 2 |
| [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design) | MIT | 1 |
| [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | MIT | 1 |
| [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | MIT | 52 |
| [czlonkowski/n8n-skills](https://github.com/czlonkowski/n8n-skills) | MIT | 15 |
| [designed-by-ai/skills](https://github.com/designed-by-ai/skills) | MIT | 1 |
| [dietrichgebert/ponytail](https://github.com/dietrichgebert/ponytail) | MIT | 6 |
| [emilkowalski/skills](https://github.com/emilkowalski/skills) | MIT | 15 |
| [flowkit-labs/skills](https://github.com/flowkit-labs/skills) | MIT | 1 |
| [google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills) | Apache-2.0 | 16 |
| [greensock/gsap-skills](https://github.com/greensock/gsap-skills) | MIT | 8 |
| [iannuttall/seo](https://github.com/iannuttall/seo) | Apache-2.0 | 1 |
| [leonxlnx/taste-skill](https://github.com/leonxlnx/taste-skill) | MIT | 1 |
| [mattpocock/skills](https://github.com/mattpocock/skills) | MIT | 38 |
| [miqdadbadjuber/anti-slop](https://github.com/miqdadbadjuber/anti-slop) | MIT | 6 |
| [morluto/rea](https://github.com/morluto/rea) | MIT | 1 |
| [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) | MIT | 1 |
| [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | MIT | 7 |
| [nexu-io/html-anything](https://github.com/nexu-io/html-anything) | Apache-2.0 | 35 |
| [obra/superpowers](https://github.com/obra/superpowers) | MIT | 15 |
| [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | Apache-2.0 | 1 |
| [prisma/skills](https://github.com/prisma/skills) | MIT | 10 |
| [supabase/agent-skills](https://github.com/supabase/agent-skills) | MIT | 2 |
| [trailofbits/skills](https://github.com/trailofbits/skills) | CC-BY-SA-4.0 | 35 |
| [uizze/uizze](https://github.com/uizze/uizze) | MIT | 5 |
| [vercel-labs/agent-browser](https://github.com/vercel-labs/agent-browser) | Apache-2.0 | 2 |
| [vercel-labs/agent-desktop](https://github.com/vercel-labs/agent-desktop) | Apache-2.0 | 4 |
| [vercel-labs/skills](https://github.com/vercel-labs/skills) | MIT | 1 |
| [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy) | MIT | 1 |
| [wonderwhy-er/DesktopCommanderMCP](https://github.com/wonderwhy-er/DesktopCommanderMCP) | MIT | 6 |
| [zarazhangrui/frontend-slides](https://github.com/zarazhangrui/frontend-slides) | MIT | 1 |
| [zubair-trabzada/ai-ads-claude](https://github.com/zubair-trabzada/ai-ads-claude) | MIT | 1 (15 sub-skills bundled) |

Added by hand from files the repo owner supplied, also unchanged: `learn` (Anthropic, Apache-2.0; licence in `library/learn/LICENSE.txt`), `study-guide-builder` and `false-flag-humanizer` (supplied by the owner, no licence file).

Skills listed as "installed from source" in the catalog have no licence that allows copying them here, so the installer downloads them from their own repository, pinned to the commit that was reviewed.

`ai-ads-strategist` bundles all of [zubair-trabzada/ai-ads-claude](https://github.com/zubair-trabzada/ai-ads-claude) (MIT, commit `d1df3f544249191cbc600c8301e2b9d5ddd121c8`) as one skill: its orchestrator `ads/SKILL.md` became `SKILL.md` (with frontmatter and a short note on the layout added, since upstream has none), and its 15 sub-skills, 5 agent briefs and PDF script sit unchanged in `skills/`, `agents/` and `scripts/`, apart from the PDF script's path (`~/.claude/skills/ads/` → `~/.claude/skills/ai-ads-strategist/`). Licence in `licenses/zubair-trabzada__ai-ads-claude.txt`.

`agent-system-blueprints` was written for this library. Its `references/` summarise, in our own words, the 11 public blueprint pages of ReStructure AI Europe (re-structure.ai/eu/en/newsletter, read on Nov 10, 2026); no text or images were copied, and their figures are marked as their claims.

`reverse-engineer-anything` is copied unchanged from the published npm package `rea-agents` 6.8.0 (the release `--setup-rea` installs), from [morluto/rea](https://github.com/morluto/rea), MIT; licence in `licenses/morluto__rea.txt`.

## Agents

`agents/claude/` holds the 283 agents of [msitarzewski/agency-agents](https://github.com/msitarzewski/agency-agents) (The Agency, MIT, copyright AgentLand Contributors), copied unchanged from commit `b859c515d813efcfc4755d3471dd9e7686c7706d`. `agents/codex/` holds the same agents converted to Codex's custom-agent TOML format by `maintenance/build_agents.py` (name, description and the agent's instructions, nothing else changed). Licence in `licenses/msitarzewski__agency-agents.txt`.

`agents/claude/ads/` holds the 23 worker agents of [AgriciDaniel/claude-ads](https://github.com/AgriciDaniel/claude-ads) (MIT), from commit `fc3908e786c318776df89a3a098333da377364be`, the same commit as its skills. They are copied unchanged except that references to the skill's own folder (`ads/SKILL.md`, `ads/references/`) now point to its folder name in this library (`claude-ads-ads/...`). Its two maintainer-only agents (`release-verifier`, `skill-reviewer`) are left out. Licence in `licenses/AgriciDaniel__claude-ads.txt`.

`agent-reach` comes from [Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach) at commit `8d9ecc1f5521fe7d223cde782aaa4005695e2671` (MIT; copyright Agent Eyes). Upstream `agent_reach/skill/SKILL_en.md` becomes `SKILL.md`, with version 1.6.1 filled in, the generated channel table replaced by a pointer to `agent-reach channels`, and a first-time setup note added. Its three reference files are copied unchanged. Licence: `licenses/Panniantong__Agent-Reach.txt`.

`agent-desktop`, `agent-desktop-windows`, `agent-desktop-macos` and `agent-desktop-linux` come from [vercel-labs/agent-desktop](https://github.com/vercel-labs/agent-desktop) at commit `ae0ebde7055adf08990b02e92cbd47dddf2c56ef` (Apache-2.0, by Vercel Labs), copied unchanged from its `skills/` folder. Licence: `licenses/vercel-labs__agent-desktop.txt`. `agent-desktop-ffi` (for programs that link its C library) and `jev-desktop` (needs a clone of that repo and a third-party API key) were left out.

`desktop-commander-overview`, `terminal`, `computer-health-check`, `knowledge-base`, `ai-tools-setup` and `obsidian-vault` come from [wonderwhy-er/DesktopCommanderMCP](https://github.com/wonderwhy-er/DesktopCommanderMCP) at commit `d8a8b1198ce7de0928b6865e92a7c0ea37ba4f6b` (MIT; copyright Eduard Ruzga and Desktop Commander Contributors), copied unchanged from its `skills/` folder with their reference files. Licence: `licenses/wonderwhy-er__DesktopCommanderMCP.txt`.

`scrapling` was written for this library (it is not a copy of an upstream skill). It installs and uses [D4Vinci/Scrapling](https://github.com/D4Vinci/Scrapling) (BSD-3-Clause; copyright (c) 2024, Karim Shoair), pinned to release 0.5.2, commit `e00416f065f4793e2f2f01a48b2c8787560fbdda`. Its short code examples follow Scrapling's documented API; no Scrapling code is copied into this repo, and the package itself is installed from PyPI when asked. Upstream ships its own agent skill (`agent-skill/Scrapling-Skill`), which is not copied here because it presents Cloudflare solving, cookies and proxies as normal steps. Licence, with its notice kept: `licenses/D4Vinci__Scrapling.txt`.

`gods-eye-view` was written for this library (it is not a copy of an upstream skill). It installs, runs and connects [bilawalsidhu/gods-eye-view](https://github.com/bilawalsidhu/gods-eye-view) (MIT; copyright 2026 Bilawal Sidhu), reviewed at commit `6d4230ff04d8e0c28d47a152dcdbf09d16268f84`. No God's Eye View code is copied into this repo: the skill clones that commit when asked. God's Eye View is a trademark of Metaversity LLC, used here only to name the project. Licence: `licenses/bilawalsidhu__gods-eye-view.txt`.
