# Rebuilding the library

These scripts built `library/`, the catalog and the security review. To refresh from the latest versions of the sources:

```bash
cd maintenance
./fetch.sh                 # clone or update every source into ./src
python3 inventory.py       # list every SKILL.md in the sources
python3 build.py           # pick canonical copies → ./out/agent-skills/library
python3 scan.py            # security scan → ./build/scan.json
python3 generate.py        # catalog, index, core profile, licences
python3 secdoc.py          # docs/security-review.md
python3 validate.py        # check every skill's frontmatter
```

Then **read the scan results** (`build/scan.json`) and any new or changed scripts before copying `out/agent-skills/*` over the repo. What to include from each source, renames and the core set are set at the top of `build.py` and `generate.py`. Needs Python 3 with PyYAML.

`learn`, `humanizer`, `study-guide-builder` and `false-flag-humanizer` were added to `library/` by hand (not from `sources.txt`), along with their rows in `index.tsv`, `catalog.json`, `CATALOG.md` and `profiles/core.txt`. A rebuild from the sources doesn't know about them, so copy them back over the rebuilt output.

The 11 `sales` skills (`contract-writer`, `follow-up`, `forecaster`, `pipeline`, `proposal-writer`, `prospector`, `record-keeper`, `researcher`, `sales-coach`, `scheduler`, `win-back`) were added by hand from [Jakeschincariol/closer-skill](https://github.com/Jakeschincariol/closer-skill) at commit `0b0107690e202010710a59eb7d0b47d331255e59`, with their rows in `index.tsv`, `catalog.json`, `CATALOG.md` and `profiles/core.txt`. Keep their folder names unchanged: their scripts load `../pipeline/deals.py` by relative path.

`ai-ads-strategist` was added by hand from [zubair-trabzada/ai-ads-claude](https://github.com/zubair-trabzada/ai-ads-claude) at commit `d1df3f544249191cbc600c8301e2b9d5ddd121c8`: upstream `ads/SKILL.md` plus the added frontmatter and layout note is `SKILL.md`, and upstream `skills/`, `agents/` and `scripts/` (with `requirements.txt` moved into `scripts/`) are copied into the folder, with `~/.claude/skills/ads/` rewritten to `~/.claude/skills/ai-ads-strategist/`. Copy it back after a rebuild.

`scrapling` was written by hand for this library (Markdown only) and pins [D4Vinci/Scrapling](https://github.com/D4Vinci/Scrapling) release 0.5.2, commit `e00416f065f4793e2f2f01a48b2c8787560fbdda`. Keep it, its line in `profiles/core.txt` and its rows in `index.tsv`, `catalog.json`, `CATALOG.md` and `NOTICE.md` after a rebuild. To move to a newer Scrapling, read the release's changelog and migration notes, compare the PyPI wheel with the git tag, re-read `scrapling install`, the MCP server and the default headers, rerun the skill's Python examples, and update the version and commit in the skill, `tools/SETUP.md`, `docs/security-review.md`, `index.tsv`, `catalog.json` and `NOTICE.md`.

`reverse-engineer-anything` was also added by hand, from the npm package `rea-agents` (it ships in `package/skills/`). To update it, download the new version's tarball, check its hash against `npm view rea-agents@<version> dist.integrity`, copy `package/skills/reverse-engineer-anything` over `library/`, and change `REA_VERSION` in `install.sh` and `$ReaVersion` in `install.ps1` to the same version, so the skill and the server always match.

`gods-eye-view` was written by hand for this library (Markdown only) and points at [bilawalsidhu/gods-eye-view](https://github.com/bilawalsidhu/gods-eye-view) commit `6d4230ff04d8e0c28d47a152dcdbf09d16268f84`. Keep it and its rows in `index.tsv`, `catalog.json`, `CATALOG.md` and `NOTICE.md` after a rebuild. To move to a newer God's Eye View, read the new commit (install hooks, scripts, network binding, MCP endpoint) and update the commit in the skill, `tools/SETUP.md`, `docs/security-review.md`, `index.tsv`, `catalog.json` and `NOTICE.md`.

`folder-structure-designer` and `icm-architect` were added by hand on 2026-12-25, from [mohitagw15856/pm-claude-skills](https://github.com/mohitagw15856/pm-claude-skills) (one skill of that project's many) and [RinDig/icm-architect](https://github.com/RinDig/icm-architect) (the project is the skill: copy `SKILL.md`, `references/`, `assets/` and `scripts/`), at the commits in `index.tsv`. `build.py` doesn't pick them up, so copy them back after a rebuild with their rows in `index.tsv`, `catalog.json` and `CATALOG.md`, then run `repair.py`.

On 2026-12-29 these were also added by hand, at the commits in `index.tsv`: `stageshow`, `unslop`, `reverse-engineer-marketing`, `ui-research`, `workers-best-practices`, `draft-outreach`, `gestures`, `nano-banana-parallax` and `statechart`. Copy them back after a rebuild, with their licence files, catalog rows and the `draft-outreach` approval rule. `reverse-engineer-marketing` also carries the tool notes it links to, under `tools/`.

## Repairs, links and lists

`build.py` copies each skill's own folder and nothing else, so skills that lean on files elsewhere in their project arrive broken. Three scripts deal with that. Run them after a rebuild, and after adding or editing a skill:

```bash
python3 -I maintenance/repair.py maintenance/src   # copy the missing files and rewrite the paths
python3 -I maintenance/check_links.py              # is every file a skill names really there?
python3 -I maintenance/refresh.py                  # catalog, needs, counts
```

- **`repair.py`** needs the sources checked out at the commits in `index.tsv` (one folder per project, named `<owner>_<repo>`; `fetch.sh` makes them). It reports every text it expected and didn't find: those are the places where a project changed and the repair needs a look. Running it twice leaves the library as it was; the numbers it prints include files that it copies and patches again. `fetch.sh` gets the newest version of each project, so check out the commit from `index.tsv` first; `repair.py` stops if a project is at another one, because a newer version hasn't been read yet.
  - `patches/` holds corrections to single files, named after the file they change (`patches/seo/requirements.txt.patch`). The first line says what was wrong. To add one, commit the repaired library, edit the file in `library/`, and save `git diff --relative=library -- library/<file>` under that name, with such a line and an empty one above it. If the file already has a patch, it must hold both changes: compare with the file as it is without the patch.
  - `overrides/` holds the files that are ours: the repo-scan introduction and the ads PDF script with its instructions.
- **`check_links.py`** fails if a skill names a missing file, still uses `{baseDir}` (Claude Code does not fill that in), or uses another skill's folder without saying so in `profiles/requires.tsv`. The installers read that same list to add what a skill needs. Paths that are only examples go in `link-exceptions.tsv`, with the reason. Run it on `~/.claude/skills` to check an install.
- **`refresh.py`** writes the counts and the catalog rows. What a skill needs from outside goes in `needs.tsv`.

`repo-scan` comes from [haibindev/repo-scan](https://github.com/haibindev/repo-scan), not from ecc, whose version is only a pointer that downloads it. After a rebuild, put its rows in `index.tsv` and `catalog.json` back.

## Agents

`agents/` is built by `build_agents.py` from [msitarzewski/agency-agents](https://github.com/msitarzewski/agency-agents), plus the ads worker agents of [AgriciDaniel/claude-ads](https://github.com/AgriciDaniel/claude-ads) with `--ads`. Always pass `--ads`, or the `ads` division is dropped. To refresh:

```bash
git clone --depth 1 https://github.com/msitarzewski/agency-agents /tmp/agency
git clone --depth 1 https://github.com/AgriciDaniel/claude-ads /tmp/claude-ads
python3 -I maintenance/build_agents.py /tmp/agency "$(git -C /tmp/agency rev-parse HEAD)" \
  --ads /tmp/claude-ads "$(git -C /tmp/claude-ads rev-parse HEAD)"
```

`--ads` copies claude-ads' `agents/*.md` (except `release-verifier.md` and `skill-reviewer.md`, which are for its maintainers) into the `ads` division and rewrites `ads/SKILL.md` and `ads/references/` to `claude-ads-ads/...`, the skill's folder name here (`<plugin_root>/ads/references/` becomes `<plugin_root>/references/`). Use the same claude-ads commit as the `claude-ads-*` skills in `index.tsv`.

`profiles/agents-core.txt` lists the agents installed by default; check its ids still exist after a refresh (`./install.sh --list-agents` marks them with `*`). `library/library-router` was written by hand for this library: its `{{AGENT_SKILLS_ROOT}}` placeholder is replaced with the repo's path by the installers.

It reads only the division folders listed in the checkout's `divisions.json`, copies the agent files to `agents/claude/` unchanged, writes Codex `.toml` versions to `agents/codex/` (checking each one parses back to the same text), and rewrites `agents/index.tsv`, which the installers read. Scan the new files (the same rules as `scan.py`) before committing, then update the agent counts in `README.md`, the agents list in `CATALOG.md` and the commit in `NOTICE.md`. Agents removed upstream are removed from people's machines the next time they run the installer.

## Graphify

`library/graphify` is updated by hand from [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify): `graphify/skill.md` becomes `SKILL.md`, `graphify/skill-windows.md` becomes `SKILL.windows.md` (install.ps1 swaps it in on Windows; install.sh deletes it), and `graphify/skills/claude/references/` becomes `references/`. Update the commit in `index.tsv` and `catalog.json` when you refresh it. The skill needs the `graphifyy` package, which `--setup-graphify` / `-SetupGraphify` installs.

## Agent Reach

`agent-reach` was added by hand from `Panniantong/Agent-Reach` at `8d9ecc1f5521fe7d223cde782aaa4005695e2671`. Preserve it and its catalog/index entries after rebuilding. Copy `agent_reach/skill/SKILL_en.md` as `library/agent-reach/SKILL.md`, fill the version from `pyproject.toml`, replace the generated channel-table placeholder with a pointer to `agent-reach channels`, retain the first-time setup note, and copy `agent_reach/skill/references/` unchanged. Refresh the MIT licence and provenance in `NOTICE.md`, and review the new instructions before updating.

## Desktop control

The 10 `desktop` skills were added by hand on 2026-12-03, with their rows in `index.tsv`, `catalog.json`, `CATALOG.md` and (for `agent-desktop`) `profiles/core.txt`. Preserve them after a rebuild.
- `agent-desktop`, `agent-desktop-windows`, `agent-desktop-macos`, `agent-desktop-linux`: copied unchanged from `skills/` of [vercel-labs/agent-desktop](https://github.com/vercel-labs/agent-desktop) at `ae0ebde7055adf08990b02e92cbd47dddf2c56ef`. When you refresh them, also update `AGENT_DESKTOP_VERSION` in `install.sh` and `$AgentDesktopVersion` in `install.ps1` to the npm version built from that commit, so the skill matches the CLI it drives.
- `desktop-commander-overview`, `terminal`, `computer-health-check`, `knowledge-base`, `ai-tools-setup`, `obsidian-vault`: copied unchanged from `skills/` of [wonderwhy-er/DesktopCommanderMCP](https://github.com/wonderwhy-er/DesktopCommanderMCP) at `d8a8b1198ce7de0928b6865e92a7c0ea37ba4f6b`.

The 4 `brain` skills (`brain-save`, `brain-query`, `brain-ingest`, `brain-lint`) were written by hand for this library on 2026-12-03, with their rows in `index.tsv`, `catalog.json`, `CATALOG.md` and `profiles/core.txt`. The hooks behind `-SetupCentralBrain` live in `tools/centralbrain/` (`brain-hook.ps1` for Windows, `brain_hook.py` for Mac/Linux; keep their behaviour in step). Preserve them after a rebuild.

