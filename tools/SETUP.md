# Tools that aren't plain skills

These came up alongside the skills, but they're apps, plugins or background services that run code on your computer. They aren't copied into this repo. Install the ones you want yourself, with the commands below (taken from each project's README). Commands that start with `/plugin` are typed inside Claude Code.

> **Don't double up.** Several projects offer both a plugin and plain skills. If you install the plugin version of superpowers, caveman, ponytail, UI UX Pro Max, impeccable or Desktop Commander, remove the copy this repo installed (for example `./install.sh --remove caveman`), so Claude doesn't see the same skill twice.

## PC control: Desktop Commander and agent-desktop

Two tools that let Claude use your own computer. They run on your computer, under your user account, so they can do anything you can do. Keep Claude's tool approvals on, don't leave them running unattended with email or banking open, and never paste passwords into the chat.

### Desktop Commander (files, search, terminal)
[wonderwhy-er/DesktopCommanderMCP](https://github.com/wonderwhy-er/DesktopCommanderMCP) (MIT). Needs [Node.js](https://nodejs.org).

- **Easiest:** add the **Desktop Commander** plugin in Claude → Settings → Plugins. It includes the MCP server and its six skills (`desktop-commander:terminal` and so on). If you use the plugin, don't also install this library's copies of those skills.
- **Claude desktop app, without the plugin:** in a terminal, `npx @wonderwhy-er/desktop-commander@latest setup`, then fully quit and reopen Claude. Remove with `npx @wonderwhy-er/desktop-commander@latest remove`.
- **Claude Code:** `claude mcp add --scope user desktop-commander -- npx -y @wonderwhy-er/desktop-commander@latest` (on Windows put `cmd /c` before `npx`).
- **Check it runs on your PC:** ask Claude to "use Desktop Commander's get_config". `systemInfo.platform` should be `win32` on Windows. (In a Claude Code cloud session it runs in the cloud container instead, and can't see your PC.)
- **Recommended settings** (ask Claude in a separate chat): `defaultShell` = `powershell.exe` on Windows; `allowedDirectories` = the folders you work in (empty means every folder); `telemetryEnabled` = `false` (usage stats go to its developers by default); `fileWriteLineLimit` = 300.
- Its folder and command limits can be bypassed (terminal commands ignore `allowedDirectories`), so treat them as guard rails, not security. For real isolation use its Docker install.

### agent-desktop (operate apps)
[vercel-labs/agent-desktop](https://github.com/vercel-labs/agent-desktop) (Apache-2.0). Reads each app's accessibility tree and clicks, types, scrolls and picks menu items, without screenshots and by default without moving your mouse. Windows 10 1809+ / 11, macOS, Linux. Needs Node.js 18+.

1. **Install the CLI** (pinned version, and connects it to Claude Code):
   ```powershell
   .\install.ps1 -SetupAgentDesktop          # Mac / Linux: ./install.sh --setup-agent-desktop
   ```
   or by hand: `npm install -g agent-desktop`, then `agent-desktop status` (macOS: `agent-desktop permissions --guide` to grant Accessibility).
2. **Claude desktop app:** Settings → Developer → Edit Config, and add inside `"mcpServers"`:
   ```json
   "agent-desktop": { "command": "cmd", "args": ["/c", "agent-desktop", "mcp"] }
   ```
   (Mac / Linux: `"command": "agent-desktop", "args": ["mcp"]`.) Fully quit and reopen Claude.
3. **Claude Code by hand:** `claude mcp add --scope user agent-desktop -- cmd /c agent-desktop mcp` (Mac / Linux: drop `cmd /c`).
4. **Codex:** add to `~/.codex/config.toml`:
   ```toml
   [mcp_servers.agent-desktop]
   command = "agent-desktop"
   args = ["mcp"]
   ```
5. The `agent-desktop` skill (core set) teaches the agent the observe → act → verify loop. The binary also carries guides that match its version: `agent-desktop skills get desktop` and `agent-desktop skills get platform`.

Notes: an app running as administrator can only be controlled from an agent running as administrator too (Windows UIPI). Snapshots and screenshots can contain private content; keep them out of public logs. Remove with `npm uninstall -g agent-desktop` and `claude mcp remove agent-desktop`.

### Remote Control (cloud sessions using a folder on your PC)
In the Claude desktop app: Settings → Claude Code → **Remote Control**, then share specific folders (not your whole user folder). A Claude Code session in the cloud can then ask to work in that folder, and you approve each request. It only works while the desktop app is running, and may not be available on every account.

## SEO tools (claude-seo)

The `seo` skill and the 32 around it (`seo-technical`, `seo-drift`, `seo-schema` and so on) share a set of Python tools: a page fetcher, a before/after comparison, schema and sitemap checks, a PDF report. They are in the `seo` skill and need a one-time setup:

1. **Python 3.11 to 3.14** ([python.org](https://www.python.org/downloads/); on Windows tick "Add python.exe to PATH").
2. Install the skill: `.\install.ps1 -Add seo-technical` (any of them brings `seo` along).
3. In Claude Code, ask: *"Run the SEO skill's setup."* Claude runs `scripts/claude-seo setup`, which puts the Python packages in a folder of their own, so nothing else on your computer changes. **Do this again after an update** if a tool says its packages are out of date.
4. Only for PDF reports: the free library **Pango**. Mac: `brew install pango`. Windows: follow [WeasyPrint's steps](https://doc.courtbouillon.org/weasyprint/stable/first_steps.html#windows). Without it, ask for the report as HTML.

Everything that needs no account works after that. The add-ons in `seo/extensions/` (Ahrefs, DataForSEO, Firecrawl, Bing Webmaster, Matomo, SE Ranking, Profound, Google image generation) each need your own account and key. Run the add-on's `install.ps1` (Mac / Linux: `install.sh`) in your own terminal and type the key there. Never paste a key into a chat. On Windows, the image one has no `install.ps1`: its guide, `seo/extensions/banana/docs/BANANA-SETUP.md`, shows the one command to run. The scripts connect Claude Code; each guide in `docs/` has the lines to add for Codex.

**Set up Ahrefs or DataForSEO before December 24, 2026?** Run its setup script once more. The old one saved the Ahrefs key under a name the server doesn't read, and gave DataForSEO a file that broke its connection.

## Central brain (Obsidian)

One Obsidian vault, kept in a private git repo, that every agent reads from and writes to: Claude Code, Codex, the Claude desktop app, cloud sessions, any other model. It follows Karpathy's ["LLM wiki"](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) pattern: raw sources go in `05 Raw/` and are never edited, agents keep the linked notes (projects, repos, sessions, clients, tools, knowledge) current, and the vault's own `AGENTS.md` holds the rules. You read it in Obsidian (graph view, canvas, dashboards).

**Set it up** (needs [Git](https://git-scm.com/download/win), and [Python](https://www.python.org/downloads/) for the vault's map scripts):

```
.\install.ps1 -SetupCentralBrain                 # Mac / Linux: ./install.sh --setup-centralbrain
.\install.ps1 -SetupCentralBrain -BrainRepo https://github.com/you/brain.git -BrainDir D:\brain
.\install.ps1 -SetupCentralBrain -NoAutoSave     # commit and push only, no background saves
```

What it does:

1. Clones the vault to `Documents\centralbrain` (or `-BrainDir`), or pulls it if it's already there. A GitHub sign-in window can open the first time.
2. Copies the hook script to `~/.claude/centralbrain/` (`brain-hook.ps1` on Windows, plus `brain_hook.py` for the backfill and imports; `brain_hook.py` on Mac and Linux) with `config.json` next to it: `vault`, `autosave`, `model` (default `sonnet`), `min_prompts` (default 3), `codex` (default on).
3. Adds two hooks to `~/.claude/settings.json` (a backup goes to `settings.json.bak-centralbrain`; other hooks are kept):
   - **SessionStart**: `git pull`, then prints `70 Maps/Now.md` (active projects, open items, latest log) into the session, so Claude starts knowing where things stand. Stays under Claude Code's 10,000-character limit.
   - **SessionEnd**: queues the session and starts a background worker, then returns at once. The worker commits and pushes vault changes. If the session had at least `min_prompts` real prompts and no note was saved for it yet, it turns the transcript into plain text and runs `claude -p` (headless, `acceptEdits`, only file tools plus `git` and `python`) in the vault to follow `AGENTS.md` "Save a session", then pushes.
   - Finished **Codex** sessions (`~/.codex/sessions/**/rollout-*.jsonl`) are picked up at the next Claude Code start and saved the same way. The first run only starts the clock; older sessions are filed by the backfill (below).
4. Adds a marked block (`<!-- centralbrain:start -->`) to `~/.claude/CLAUDE.md` and `~/.codex/AGENTS.md`: where the vault is, read `Now.md` first, follow the vault's `AGENTS.md`, save real work before finishing. Re-running replaces the block instead of adding another.
5. Sets `CENTRALBRAIN_DIR` (Windows user variable), installs PyYAML if it's missing, and test-runs the start hook.

**Save older chats (backfill and import).** The hooks only save sessions that end after setup. To file older ones, run this once:

```
# Windows
powershell -ExecutionPolicy Bypass -File $HOME\.claude\centralbrain\brain-hook.ps1 -Event backfill -List     # preview
powershell -ExecutionPolicy Bypass -File $HOME\.claude\centralbrain\brain-hook.ps1 -Event backfill           # save
powershell -ExecutionPolicy Bypass -File $HOME\.claude\centralbrain\brain-hook.ps1 -Event import -Path <export.zip>
# Mac / Linux
python3 ~/.claude/centralbrain/brain_hook.py backfill --list
python3 ~/.claude/centralbrain/brain_hook.py backfill
python3 ~/.claude/centralbrain/brain_hook.py import-chats <export.zip>
```

- **What the backfill files.** It looks back 90 days (`-Days` / `--days`) at:
  - Claude Code transcripts (`~/.claude/projects`);
  - Codex sessions (`~/.codex/sessions` and `archived_sessions`);
  - imported chats in `05 Raw/chats`.
- **What it skips.** Anything already in the brain, short sessions (under `min_prompts`), and the save runs themselves.
- **How it runs.** It lists what it found and asks before it starts. Then it saves one chat at a time with the same headless run as the end hook. `-Max` / `--max` limits a run, and finished chats are recorded in `backfill-done.txt`, so stopping and rerunning is safe.
- **Older chats may be gone.** Claude Code deletes local transcripts after `cleanupPeriodDays` (30 by default), so older sessions may no longer exist.
- **Importing an export.** `import` reads a claude.ai or ChatGPT export (`.zip`, folder, or `conversations.json`) and writes one text file per conversation into `05 Raw/chats/<source>/`. It covers the last 90 days by default (`-Days 0` for all) and blanks out key-like strings and email addresses (except domains listed in `KEEP_EMAIL_DOMAINS` in `brain_hook.py`). Run the backfill afterwards to turn the files into notes.

**Brain Galaxy.** An Obsidian plugin in [`tools/brain-galaxy`](brain-galaxy/README.md) that shows the vault as a 3D galaxy:
- Home is a black hole in the middle, folders are constellations around it, and notes are stars that shine brighter with more links.
- A side panel has search, today's note, active projects, recent sessions and open to-dos.

Copy `dist/` into `<vault>/.obsidian/plugins/brain-galaxy/` and enable it.

The four core skills do the work on request: `brain-save` ("save this to my brain"), `brain-query` ("what does my brain say about..."), `brain-ingest` (file new things from `05 Raw/`), `brain-lint` (clean-up pass).

**Obsidian:** Open folder as vault, pick the vault folder. Settings, Community plugins, turn them on, Browse, install and enable **Git** (by Vinzent). In its settings turn on *Pull on startup* and set *Auto commit-and-sync interval* and *Auto pull interval* to 10 minutes, so notes written by agents on other machines or in the cloud show up. Optional: the [Obsidian Web Clipper](https://obsidian.md/clipper) saving into `05 Raw/clippings`.

**Other places:**
- **Cloud sessions (claude.ai/code, phone):** add the vault repo to the session; Claude reads `AGENTS.md` and pushes to `main`.
- **Claude desktop app / claude.ai chat:** connect GitHub (or Desktop Commander on your PC) so it can read the vault; ask it to save a summary, or export your data and use `import` plus the backfill (above).
- **ChatGPT and other models:** export your data and use `import` plus the backfill; any agent that can read files can follow `AGENTS.md`.

**Good to know:**
- The background save uses your own Claude Code account (one short Sonnet run per session with real work). Turn it off with `-NoAutoSave` or `"autosave": false` in `config.json`; raise `min_prompts` to save fewer sessions.
- The saver's own Claude run sets `CENTRALBRAIN_SAVER=1`, so its hooks don't trigger another save.
- A save whose worker died is retried at a later session start (after 20 minutes). Everything is logged to `~/.claude/centralbrain/hook.log`.
- Notes never hold secrets: `AGENTS.md` tells agents to write "a credential appears in ... - rotate it" instead of a value, and the vault's `check_vault.py` flags key-like strings. Keep the repo private.
- **Turn it off:** delete the two `centralbrain` entries under `hooks` in `~/.claude/settings.json` (or restore the backup), the marked blocks in `CLAUDE.md` and `AGENTS.md`, and the folder `~/.claude/centralbrain`. The vault itself stays.

## Agent Reach

[Agent Reach](https://github.com/Panniantong/Agent-Reach) provides read-only platform search and reading. The library contains its instructions and references, not its Python program, browser or channel tools. Add the skill first:

```powershell
.\install.ps1 -Add agent-reach -NoAgents
```

Mac / Linux: `./install.sh --add agent-reach --no-agents`.

Then install the CLI with [uv](https://docs.astral.sh/uv/getting-started/installation/) (Python 3.10+). The following pins the CLI to the same reviewed source commit as the bundled skill (1.6.1):

```text
uv tool install https://github.com/Panniantong/Agent-Reach/archive/8d9ecc1f5521fe7d223cde782aaa4005695e2671.zip
agent-reach setup
agent-reach doctor --text
```

**Do not run `pip install agent-reach` or `uv tool install agent-reach`: the PyPI package with that name is a different project.** Use the official GitHub URL above. Upstream's [installation guide](https://github.com/Panniantong/Agent-Reach/blob/8d9ecc1f5521fe7d223cde782aaa4005695e2671/docs/install.md) also offers the latest release.

`setup` enables default channels, installs their dependencies and registers the skill with detected agents; it may refresh this library's copy with a generated version. `doctor` reports local readiness; `agent-reach check <channel> --text` tests a channel online. Setup success does not verify every platform.

Add other platforms only when needed with `agent-reach add <channel>`. Some channels install browser tools and can reuse that site's existing browser session; otherwise `agent-reach login <channel>` opens a window for you to sign in. Keys are entered locally through `agent-reach configure <key>`. Sessions and configuration live under `~/.agent-reach/`. The bundled skill forbids posting, commenting, liking and messaging.

Use `agent-reach update` to upgrade the CLI, channel tools and generated skill together. That moves beyond the commit pinned in this library.

## Claude Security (official Anthropic plugin)
Deep vulnerability scanning of your own code inside Claude Code. Each finding is double-checked before it's reported.
```
/plugin install claude-security@claude-plugins-official
```
The same official marketplace also has `security-guidance`, which warns about risky code as Claude writes it.

## OmniRoute: AI gateway ⚠️ read the privacy note first
A local server (`http://localhost:20128/v1`) that sends your AI tools' requests through 375+ providers, many on free tiers, with automatic fallback and prompt compression.
```
npm install -g omniroute
# or with Docker:
docker run -d --name omniroute --restart unless-stopped --stop-timeout 40 \
  -p 127.0.0.1:20128:20128 -v omniroute-data:/app/data diegosouzapw/omniroute:latest
```
**Privacy:** everything you send, including code, client data and files, goes to whichever third-party provider OmniRoute picks, under that provider's terms. Free tiers often use your data for training. **Don't use it for client work** if you've promised clients their data stays private. Using another company's paid subscription through a gateway may also break that company's terms.

## claude-mem: long-term memory for Claude Code
Captures what happens in your sessions, compresses it, and gives it back to Claude in later sessions. It installs hooks and runs a background worker with a local web viewer.
```
npx claude-mem install
```
Note: `npm install -g claude-mem` only installs the library, not the plugin. Your session history is stored on your computer, so treat it like your code.

## Ruflo: agent "meta-harness" for Claude Code and Codex
A large framework for agent teams, swarms and memory. It adds plugins, hooks and an MCP server, and its 300+ skills depend on it, so they aren't in this library.
```
/plugin marketplace add ruvnet/ruflo
/plugin install ruflo-core@ruflo
# or the setup wizard:
npx ruflo@latest init wizard
```
It changes how Claude Code behaves quite a lot. Try it in a test project first.

## browser-use: Python browser agent
A Python library that lets an AI drive a real browser. The `browser-use` and `qa` skills in this library use its command-line tool.
```
uv add browser-use            # in a Python project
uv tool install browser-use   # the CLI the skills use
```
Needs Python and [uv](https://docs.astral.sh/uv/).

## Graphify: knowledge graph of a codebase (saves tokens)
Builds a knowledge graph of a folder (code, docs, PDFs, images, even video transcripts) so Claude and Codex can answer questions about it from the graph instead of re-reading every file. The `graphify` skill in this library's core set runs the `graphifyy` Python package (two y's), which needs Python 3.10+. Install it with the installer:
```
.\install.ps1 -SetupGraphify          # Windows
./install.sh --setup-graphify          # Mac / Linux
```
That uses uv, pipx or pip, whichever you have (uv is best: `uv tool install graphifyy`). Then, in a project, type `/graphify .` once; after that the skill answers architecture and "where is / what calls" questions from `graphify-out/`, and `/graphify . --update` refreshes it after changes. On Windows the installer puts graphify's Windows version of the skill in place automatically.

Don't also run `graphify install`: it writes its own copy of the same skill into your skills folder, and this repo's installer already does that (it would just overwrite it on the next run).

## context-mode: keeps big tool output out of the context window (saves tokens)
An MCP server plus hooks that store large outputs outside the conversation and let Claude search them. Its skills need the server, so they aren't in this library.
```
/plugin marketplace add mksglu/context-mode
/plugin install context-mode@context-mode
npm install -g context-mode
```

## REA (Reverse Engineer Anything): reverse engineering tools for your agent
An MCP server and CLI that lets Claude Code and Codex inspect apps and binaries on your computer: native programs, Electron/JavaScript apps, .NET, Android APKs, firmware, saved network captures and websites. Analysis runs locally; your agent gets the results. Its skill, `reverse-engineer-anything`, is already in this library's core set.

> ⚠️ **Official sources only.** Install REA only from npm [`rea-agents`](https://www.npmjs.com/package/rea-agents) or [github.com/morluto/rea](https://github.com/morluto/rea). Look-alike "reverse engineer anything" repos exist, some offering Windows zip downloads; don't run those.
>
> **Authorised use only.** Use it on software you own or are allowed to analyse (your own apps, security research, malware analysis, interoperability, CTFs). REA's own terms rule out DRM or licence-check circumvention, game cheats and bypassing access controls.

Needs Node.js **22.23.4+**, **24.22.1+** or **26.12.1+** ([nodejs.org](https://nodejs.org)). Then run, from this repo:
```
.\install.ps1 -SetupRea          # Windows
./install.sh --setup-rea         # Mac / Linux
```
That runs REA's official setup pinned to the reviewed release: `npx --yes rea-agents@6.8.0 setup --skill=false`. Setup lists the agents it can connect (Claude Code, Codex, Cursor and others), shows the exact config changes and asks before writing anything. `--skill=false` is there because this library already installs the matching skill. Restart your agents afterwards and check that REA's tools appear.

Optional analysis engines, used only for the tasks that need them (REA never installs these for you, except Hopper with your approval):
- **Ghidra** (free, needs a Java JDK), **Hopper** or **IDA** for native binaries
- **JADX** and a JDK for Android APKs; a Chrome-family browser for websites
- JavaScript and Electron apps need nothing extra

Check what's missing for a task: `npx rea-agents@6.8.0 doctor --json`. Remove REA's registrations: `npx rea-agents@6.8.0 uninstall` (this leaves the library's skill in place; remove it with `./install.sh --remove reverse-engineer-anything`).

**Updating to a newer REA:** run `npx rea-agents@latest setup` yourself. That also installs REA's newer skill, so remove this library's copy first (`./install.sh --remove reverse-engineer-anything`) so the two don't overwrite each other.

## Scrapling: polite web scraping for your agents

[Scrapling](https://github.com/D4Vinci/Scrapling) (BSD-3-Clause, by Karim Shoair) is a Python scraping library: an HTTP fetcher, CSS/XPath selectors that can find an element again after a redesign, a CLI that saves a page as Markdown, spiders, and an MCP server. The `scrapling` skill is in the core set, so a plain `./install.sh` adds it; it carries the rules for using it (public pages only, robots.txt first, one request at a time per site, no logins or cookies, business contact details only, stop at the first block). The Python package is installed separately, pinned to the reviewed release, 0.5.2 (commit `e00416f065f4793e2f2f01a48b2c8787560fbdda`).

**Install** (Python 3.10+):

```bash
python3 -m venv ~/.venvs/scrapling
~/.venvs/scrapling/bin/pip install "scrapling[ai]==0.5.2"     # fetchers, CLI and MCP server, about 430 MB
```

Windows: `py -m venv $env:USERPROFILE\.venvs\scrapling`, then `$env:USERPROFILE\.venvs\scrapling\Scripts\pip install "scrapling[ai]==0.5.2"`. Use `scrapling[fetchers]==0.5.2` instead if you don't want the MCP server. Plain `pip install scrapling` installs only the parser.

**Browser (optional).** Most business sites work over plain HTTP. For pages that need JavaScript, `scrapling install` downloads Chrome for Testing, a headless shell and ffmpeg from cdn.playwright.dev (about 330 MB) and, on Linux, installs system libraries with apt (needs sudo). If Chromium is already on the computer, skip the download and set `SCRAPLING_EXECUTABLE_PATH` to its full path.

**Connect the MCP server** (local, stdio, no key):

```bash
claude mcp add -s user scrapling -- ~/.venvs/scrapling/bin/scrapling-mcp
codex mcp add scrapling -- ~/.venvs/scrapling/bin/scrapling-mcp
```

On Windows the command is `"$env:USERPROFILE\.venvs\scrapling\Scripts\scrapling-mcp.exe"`. Restart Claude Code or Codex; `claude mcp list` should show `scrapling` connected.

- **What was checked** at 0.5.2: the PyPI wheel matches the git tag and was published by the repo's own release workflow; no install-time code and no telemetry; `scrapling install` is the only command that runs other programs. Details in [docs/security-review.md](../docs/security-review.md#scrapling-addition).
- **Version 0.5 removed `DynamicFetcher`.** The only browser left is `StealthyFetcher`, which runs with anti-detection patches. It is available, not a default: never use it, `solve_cloudflare`, proxies or rotating user agents on a site that blocks bots, since getting around a site's bot protection breaks its terms.
- **Keep the MCP server local.** Don't run it with `--http --no-auth` or `--host 0.0.0.0`: anyone who reaches it could fetch any URL from your computer.
- **Updating:** pin the new version in the skill, this section, `docs/security-review.md`, `index.tsv`, `catalog.json` and `NOTICE.md` after reading its changelog; releases often change the API.

## God's Eye View: live 3D world globe for your agents

[God's Eye View](https://github.com/bilawalsidhu/gods-eye-view) (MIT, by Bilawal Sidhu, [godseyeview.ai](https://godseyeview.ai)) is a live 3D globe of public signals: flights and military traffic, ships, satellites, public cameras, earthquakes, fires, weather, radio and launches. It runs on your computer and is also an MCP server, so Claude Code, Codex and Claude Desktop can fly it and query it. Add the skill with `./install.sh --add gods-eye-view` (Windows: `.\install.ps1 -Add gods-eye-view`); the skill walks Claude through the steps below.

**Install** (no account or key needed for the core layers): either Pinokio 8.2+ ([one click](https://pinokio.co/apps/github-com-bilawalsidhu-gods-eye-view)), or Node.js 24.14+ (or 26.x) and git:

```bash
git clone https://github.com/bilawalsidhu/gods-eye-view.git
cd gods-eye-view
git checkout 6d4230ff04d8e0c28d47a152dcdbf09d16268f84
npm ci
npm run doctor
npm run dev        # http://localhost:4173
```

**Connect it to Claude Code** (app running, from the checkout):

```bash
npm run build:panel
claude mcp add gods-eye-view -- node "$(pwd)/server/mcp/stdio.js" --api-base http://localhost:4173
```

Restart Claude Code and ask: "Show San Diego in God's Eye View with military flights on." Codex and Claude Desktop setup: `docs/MCP_SETUP.md` in the checkout.

- **What was checked** at that commit: no install hooks (no `preinstall`, `postinstall` or `prepare`), 18 runtime dependencies, a dev server that binds to `localhost` with restricted allowed hosts, and an `/mcp` endpoint that accepts only direct local requests. Its own [SECURITY.md](https://github.com/bilawalsidhu/gods-eye-view/blob/main/SECURITY.md) explains the threat model.
- **Keys are optional** (Cesium ion or Google Maps for photorealistic 3D, OpenAI or Gemini for voice and chat). Add them in the app's POWER UP and Provider Settings panels, and set spend limits with each provider: the dev server spends your keys for anyone who can reach it.
- **Keep it local.** `HOST=0.0.0.0` or publishing the Docker port beyond `127.0.0.1` lets every device on your network spend your keys.
- Use it for public awareness only: never to follow or identify a person.

## Free open-source apps that replace paid ones

Nine apps from an Instagram list (@chiefagent.ai, Nov 2026), each checked on GitHub on Nov 9, 2026 (the commit is the one checked). They are full apps, not skills, so nothing is copied here. "Free" means no subscription for the software: you still host it yourself or bring your own API keys. Get them **only from the repos below**: several have copycat forks (OpenSEO alone has at least three).

| Replaces | App | Repo (commit) | Licence | How you run it | Worth it for Flowa? |
|---|---|---|---|---|---|
| Calendly | Cal.diy | [calcom/cal.diy](https://github.com/calcom/cal.diy) (`2eb48ec`) | MIT | Self-host (Docker, Node, Postgres). Cal.com's own hosted plan is closed-source now; Cal.diy is its open community edition | **Yes**: a booking link for jerryliu.ca and for client builds. If you don't want to run a server, Cal.com's free hosted plan does the same job |
| Intercom | Chatwoot | [chatwoot/chatwoot](https://github.com/chatwoot/chatwoot) (`fa611d2`) | MIT (except its `enterprise/` folder) | Self-host (Docker) or Chatwoot Cloud | **Yes**: one inbox for chat, email, WhatsApp and Instagram DMs; a good base for client lead follow-up systems |
| Semrush / Ahrefs | OpenSEO | [every-app/open-seo](https://github.com/every-app/open-seo) (`46b815b`) | MIT | Self-host (it can run on Cloudflare); you pay only for the SEO data you use (data-provider API key) | **Yes** for HayesX and local SEO work, instead of a $140+/mo plan |
| Loom | Cap | [CapSoftware/Cap](https://github.com/CapSoftware/Cap) (`5a2823d`) | AGPL-3.0 (a few parts MIT) | Desktop app (Mac, Windows) | Yes: demo videos for prospects |
| Higgsfield | ComfyUI | [Comfy-Org/ComfyUI](https://github.com/Comfy-Org/ComfyUI) (`fca60fe`) | GPL-3.0 | Runs on your own computer; needs a strong GPU (NVIDIA best) to be usable | Only with a good graphics card; otherwise keep Higgsfield |
| ElevenLabs | VoiceStudio | [debpalash/voicestudio](https://github.com/debpalash/voicestudio) (`0095a56`) | AGPL-3.0 | Runs on your own computer (a GPU helps) | Later: voiceovers for ad videos. Only clone voices you have permission to use |
| Wispr Flow | OpenWhispr | [OpenWhispr/openwhispr](https://github.com/OpenWhispr/openwhispr) (`2e4768a`) | MIT | Desktop app; local models, or cloud models with your own key | Optional: dictate prompts and emails |
| Notion | AppFlowy | [AppFlowy-IO/AppFlowy](https://github.com/AppFlowy-IO/AppFlowy) (`8fcee27`) | AGPL-3.0 | Desktop and mobile apps; optional self-hosted sync | Skip for now |
| Asana | OpenProject | [opf/openproject](https://github.com/opf/openproject) (`384689f`) | GPL-3.0 | Self-host (Docker) | Skip for now |

**Before you build client work on one of these:**
- **AGPL apps** (Cap, VoiceStudio, AppFlowy): if you change the code and run it as a service for a client, you must share your changed source. Using them unmodified, or for yourself, is fine.
- **Self-hosting is a job:** updates, backups and security are on you, or on your client's monthly fee if you run it for them. Price that in.
- Check each repo's README for its current install steps; these change often.

## Plugin versions of skills in this library
Use one of these *instead of* the copies in `library/` if you'd like automatic updates from the authors:
```
/plugin install superpowers@claude-plugins-official

/plugin marketplace add JuliusBrussee/caveman
/plugin install caveman@caveman

/plugin marketplace add DietrichGebert/ponytail
/plugin install ponytail@ponytail

/plugin marketplace add nextlevelbuilder/ui-ux-pro-max-skill
/plugin install ui-ux-pro-max@ui-ux-pro-max-skill

npx impeccable install      # in a terminal, not inside Claude Code
```

The 11 Closer sales skills (`sales` category) also come as a plugin. If you use it, remove this repo's copies first (`./install.sh --remove sales`), because the plugin's skills are named `/closer-skill:prospector` and so on, and Claude would see both:
```
/plugin marketplace add Jakeschincariol/closer-skill
/plugin install closer-skill@closer-skill
```

## Skills installed from their own repo

`docx`, `xlsx`, `pdf`, and `pptx` are downloaded from Anthropic's skills repo at install time. Their licence does not allow copying them into this library, so a Windows fix cannot be patched in here.

`docx` and `xlsx` convert files with LibreOffice through `scripts/office/soffice.py`. That helper probes Unix sockets and, when the probe fails, tries to compile a shim with `gcc`. On Windows that compile step can fail even when LibreOffice is installed. If it does, call LibreOffice directly:

```powershell
& "$env:ProgramFiles\LibreOffice\program\soffice.exe" --headless --convert-to pdf output.docx
```

`pdf` needs Poppler (`pdftoppm`) to turn pages into images. `pptx` needs Node and `pptxgenjs` to build a deck from scratch.

## The `skills` command
[skills.sh](https://skills.sh) has a command that installs single skills from GitHub into Claude Code, Codex and other agents. For example, the one you mentioned:
```
npx skills add mattpocock/skills --skill chief-of-staff
```
(`chief-of-staff` is already in this library's core set.)
