# Security review

How the skills in `library/` were checked before being added, and what to know about the ones that run code.

## What was checked

- Every file in every skill was scanned automatically for: piping downloads into a shell, `rm -rf` on home or root, reads of SSH keys or saved credentials, reverse shells, encoded or obfuscated code, `sudo`, startup-file persistence, hidden Unicode characters, prompt-injection phrases, and scripts that send environment variables over the network. Also binaries and files over 1 MB.
- Every skill's name and description was read, and every flagged file was read in full.
- Result: **nothing malicious found, and no skill excluded for security reasons.** Every flag was a false positive: security skills describing attacks, skills warning Claude *not* to follow instructions hidden in web pages, documentation examples, or official installers (e.g. `uv`).

`reverse-engineer-anything` (REA) was taken from the published npm package `rea-agents` 6.8.0, whose download matched npm's recorded sha512 hash, and every file was scanned and read. It is instructions only, with no scripts. The REA tool it works with is not in this repo: it is an MCP server that runs analysis tools (and, with your approval, Ghidra, Hopper or IDA) on files on your computer. The installer only runs its official setup when you pass `--setup-rea` / `-SetupRea`, pinned to version 6.8.0, and that setup asks before changing anything.

The 283 agents in `agents/` (The Agency) were scanned with the same checks. They are Markdown instructions with no scripts or binaries; no names clash. The 21 flagged lines were all false positives: security agents describing attacks they defend against (exfiltration, persistence checks during incident response, detection rules for `Invoke-Expression`), a prompt-engineering agent that tests "ignore previous instructions" attacks, and CI examples using a keychain profile. 17 agents declare a `tools:` list (Read, Write, Edit, WebFetch, WebSearch, and for 7 of them Bash), which limits what those agents may use in Claude Code. The Codex `.toml` files are generated from the same text by `maintenance/build_agents.py`.

The 23 ads worker agents from AgriciDaniel/claude-ads (division `ads`, commit `fc3908e`) were scanned with the same checks: no flags, no hidden characters, no scripts. Each declares its tools: 20 may only read files (Read, Glob, Grep), `research-worker` and `source-verifier` may also search and fetch web pages, and `visual-designer` may also write files. The only change from upstream is the path rewrite noted in NOTICE.md.

`ai-ads-strategist` (zubair-trabzada/ai-ads-claude, commit `d1df3f5`) was scanned with the same checks and its PDF script read in full: it uses only the Python standard library plus reportlab, reads the JSON file you give it (and a font from your system, for letters the PDF's own font lacks) and writes one PDF, with no network use. The script here is our own version since 2026-12-24: upstream's filled missing figures with invented ones, and this one marks them "Not yet analyzed". Only its `--demo` report has invented data, and says so. The only flags were the `curl … | bash` install line in upstream's README and installer, neither of which is copied here. Its skills tell Claude to use web search and fetch on the business being analysed and its competitors. Its CPM, CPC, CPA and ROAS figures are industry estimates, so the added note in `SKILL.md` says to label them as estimates for clients.

`library-router` was written for this library. It is instructions only: it reads this repo's `catalog.json`, `index.tsv` and `agents/index.tsv`, then the 1-3 skill or agent files it picks, and never runs the installers without asking. The installers fill in the repo's location in its `SKILL.md` when they copy it.

The 11 Closer sales skills (`sales` category, from Jakeschincariol/closer-skill at commit `0b01076`) were scanned with the same checks (no flags) and every SKILL.md and script was read in full. The scripts use only the Python standard library and write only inside a `closer/` folder in your project (the pipeline file, leads, briefs, proposals, contracts, call notes, calendar `.ics` files), with file names built from cleaned-up contact names. Two of them read the internet: `prospector` fetches one public page per prospect website and `researcher` up to four, each with a 15-second timeout and a user agent that names the project; neither sends anything else. `contract-writer` runs your own Chrome in headless mode to print the contract to PDF. No script sends email: the instructions draft every email, invite and contract and send it through Claude's Gmail and Calendar connectors only after your explicit "yes" for that one message (never "yes to all"), and a scheduled run never sends. `sales-coach` reads live call captions as text and tells you to let everyone on the call know first, since some places require everyone's consent. Their bundled unit tests were not run here.

The four skills added by hand later (`learn`, `humanizer`, `study-guide-builder`, `false-flag-humanizer`) were checked by reading every file in full. Their two scripts use only the Python standard library, make no network calls, and only read the input file and write the output files you name.

## Skills that include scripts

Most skills are just instructions. These also ship scripts that Claude may run when you use the skill. Scripts that use the network only contact the services listed.

| Skill | Scripts | Network (from its scripts) | Needs |
|---|---|---|---|
| `ai-ads-strategist` | 1 | none | Python 3 + reportlab (PDF report only) |
| `algorithmic-art` | 1 | none |  |
| `anatomy` | 98 | local only | Node.js 20.10+ and Chrome |
| `antislop-human` | 2 | none |  |
| `brainstorming` | 4 | primeradiant.com, github.com |  |
| `caveman-compress` | 7 | local only | Claude Code CLI or ANTHROPIC_API_KEY |
| `caveman-explore` | 1 | none |  |
| `caveman-learn` | 2 | none |  |
| `claude-ads-ads` | 30 | the page you name; for images the service you chose (Google, OpenAI, Stability AI or Replicate) | Python 3.11+; optional ad-platform API tokens |
| `claude-api` | 4 | api.anthropic.com |  |
| `code-improver` | 2 | none | Claude Code (it runs a Claude Code workflow); uv |
| `codeql` | 15 | none | CodeQL CLI, jq, uv |
| `contract-writer` | 2 | none (runs your local Chrome to make the PDF) | Python 3.8+; Gmail + Google Calendar connectors recommended; install all 11 together |
| `conversion-tracking` | 28 | none |  |
| `design-taste-frontend` | 12 | archive.org, www.artic.edu, collectionapi.metmuseum.org, api.openverse.org, api.artic.edu, images-api.nasa.gov |  |
| `devcontainer-setup` | 2 | none | Docker + VS Code or the devcontainer CLI |
| `diagnosing-bugs` | 1 | none |  |
| `diagram-design` | 6 | none |  |
| `diagramming-code` | 2 | none | uv (it downloads Trailmark) |
| `executing-plans` | 2 | none |  |
| `false-flag-humanizer` | 1 | none | Python 3 |
| `follow-up` | 2 | none | Python 3.8+; Gmail + Google Calendar connectors recommended; install all 11 together |
| `forecaster` | 2 | none | Python 3.8+; Gmail + Google Calendar connectors recommended; install all 11 together |
| `frontend-design-direction` | 1 | none |  |
| `frontend-slides` | 4 | none |  |
| `git-guardrails-claude-code` | 1 | none |  |
| `github-triage` | 1 | none |  |
| `hallmark` | 10 | upload.wikimedia.org, github.com, api.together.xyz | optional TOGETHER_API_KEY for images |
| `icm-architect` | 4 | none (the page `viz.py` makes loads cytoscape and marked from cdn.jsdelivr.net) | Python 3 (optional, for its checking scripts) |
| `idea-refine` | 1 | none |  |
| `impeccable` | 7 | local only |  |
| `last30days` | 131 | github.com, api.github.com, www.youtube.com, www.reddit.com, x.ai, x.com | Python 3; optional keys for TikTok, Instagram, Threads, LinkedIn, X, Bluesky |
| `mcp-builder` | 2 | none |  |
| `n8n-self-hosting` | 1 | none | a Linux server with SSH and a domain |
| `nano-banana-parallax` | 2 | generativelanguage.googleapis.com | GEMINI_API_KEY or GOOGLE_API_KEY; Node 22+; Playwright |
| `open-sourcing` | 2 | none |  |
| `patching-bugs` | 14 | none | uv, or Python 3.13+; Mac, Linux or WSL for its regression hunt |
| `pipeline` | 3 | none | Python 3.8+; Gmail + Google Calendar connectors recommended; install all 11 together |
| `planning-with-files` | 22 | none |  |
| `proposal-writer` | 2 | none | Python 3.8+; Gmail + Google Calendar connectors recommended; install all 11 together |
| `prospector` | 2 | prospects' public websites (one page per site) | Python 3.8+; Gmail + Google Calendar connectors recommended; install all 11 together |
| `record-keeper` | 2 | none | a Gmail connector, or pasted emails |
| `remotion` | 1 | storage.googleapis.com | Google Stitch account + MCP server; Node |
| `repo-scan` | 8 | none | Python 3 |
| `researcher` | 2 | prospects' public websites (up to 4 pages per site) | Python 3.8+; Gmail + Google Calendar connectors recommended; install all 11 together |
| `reverse-engineer-marketing` | 1 | the public site and archives you name; optional Scrapecreators | Node.js 18+; optional paid data keys |
| `review-walkthrough` | 1 | none |  |
| `sales-coach` | 2 | none | pasted transcript works anywhere; live coaching needs Meet + Claude in Chrome |
| `sarif-parsing` | 2 | none |  |
| `scheduler` | 2 | none | Google Calendar and Gmail connectors, or a calendar file |
| `security-audit` | 4 | none |  |
| `semgrep` | 3 | none | Semgrep CLI, uv |
| `seo` | 81 | the site you check; and only for the tools you use: Google, Bing, IndexNow, Moz, DataForSEO, Keywords Everywhere, Common Crawl, GitHub, WHOIS servers, your own Matomo | Python 3.11+ (run its setup once); Pango for PDF reports |
| `setup-ts-deep-modules` | 1 | none |  |
| `shadcn-ui` | 1 | none |  |
| `skill-creator` | 10 | none | pip install pyyaml |
| `slack-gif-creator` | 4 | none | pip install pillow imageio numpy |
| `slicing-code-context` | 2 | none | uv (it downloads Trailmark) |
| `stageshow` | 28 | local only | Node.js 20.19+; Playwright Chromium to film |
| `statechart` | 80 | GitHub releases for pinned TLC and Lean, when those tools are missing | Node 22.18+; Java and TLC, or Lean v4.34.1 |
| `stitch-extract-static-html` | 3 | local only | Node, Chrome and puppeteer |
| `stitch-react-components` | 2 | local only | Google Stitch account + MCP server |
| `stitch-react-native` | 2 | local only | Google Stitch account + MCP server |
| `stitch-upload-to-stitch` | 1 | stitch.googleapis.com | Google Stitch account + key |
| `study-guide-builder` | 1 | none | Python 3 |
| `subagent-driven-development` | 3 | none |  |
| `supply-chain-risk-auditor` | 8 | registry.npmjs.org, api.github.com, api.osv.dev, api.npmjs.org, pypi.org, proxy.golang.org | uv; GitHub CLI sign-in recommended |
| `systematic-debugging` | 2 | none |  |
| `taste-application` | 61 | fal.ai | FAL_KEY + FFmpeg to make new clips |
| `tdd-workflow` | 5 | none |  |
| `testing-handbook-generator` | 1 | none (uv fetches PyYAML from PyPI) | uv |
| `ui-ux-pro-max` | 18 | local only | Python 3 |
| `unslop` | 4 | the page you ask it to snapshot | Node.js; Playwright for snapshots; ffmpeg for story video |
| `uupm-brand` | 5 | none |  |
| `uupm-design` | 11 | api.atlascloud.ai, api.muapi.ai | optional GEMINI_API_KEY for images |
| `uupm-design-system` | 10 | none |  |
| `uupm-ui-styling` | 4 | none |  |
| `web-artifacts-builder` | 2 | none |  |
| `webapp-testing` | 4 | none |  |
| `win-back` | 2 | none | Python 3.8+; Gmail + Google Calendar connectors recommended; install all 11 together |
| `wizard` | 1 | none |  |
| `writing-skills` | 1 | none |  |

## Repaired skills (2026-12-24)

Some skills had arrived without the shared tools of their project. Those files were added from the same project at the commit in `index.tsv`, scanned with the same checks, and read (a few long report builders only in part). Nothing malicious was found. Mistakes were corrected with the patches in `maintenance/patches/`; every patch was read in full. What the added code does:

- **`seo`** (and the 32 skills that use it). `scripts/claude-seo setup` downloads Python packages from PyPI and Chromium from Playwright into its own folder, outside the skill. `unlighthouse_run.py` and the add-on servers are npm packages at fixed versions, started with `npx`. Pages are loaded through a check that refuses private addresses, unless you list your own (`CLAUDE_SEO_LOCAL_TARGETS`). Results, caches and keys go in `~/.cache/claude-seo` and `~/.config/claude-seo`.
  - **Keys** of the add-ons are typed at a hidden prompt in your own terminal (only IndexNow's, which is public anyway, is shown). Those for Google, Moz and Keywords Everywhere you put in a file yourself. All are saved as plain text in files on your computer: `~/.claude.json` (Ahrefs, DataForSEO, Firecrawl, Google images), `~/.claude/settings.json` (SE Ranking, Profound, Bing, IndexNow) and `~/.config/claude-seo` (Google, Moz, Keywords Everywhere, Matomo).
  - **Others can see** what `indexnow_submit.py` and `indexing_notify.py` do: they tell search engines about your pages. `agentic_check.py --ua-matrix` visits a site under the names of AI crawlers. `iptc_ai_label.py inject` changes the picture itself, without a backup. None of the four runs as part of another check.
- **`claude-ads-ads`**: loads only the public page you name. Making images sends your prompt to the service you chose, with your key. The browser tools need a signed permission file first.
- **`patching-bugs`**: `arms.py` runs the build and test commands the agent gives it, with your rights, in temporary git worktrees that it removes afterwards. No network.
- **`code-improver`**: tells agents to edit the folder you name, and makes it a git repository with a first commit if it wasn't one.
- **`repo-scan`**: reads the folder you name, writes reports and runs two read-only git commands. Upstream's instructions started Codex and Claude with their safety checks off: removed. Upstream's `cleanup.py` could delete finished reports: it now deletes only folders of its own raw scan data, unchanged since the scan.
- **`testing-handbook-generator`, `tdd-workflow`, `anatomy` examples, `cavecrew`, checklists and rules**: small helpers and text. No network, except that `uv` fetches PyYAML for the first.

`stitch-upload-to-stitch` still reads your Stitch key from the agent's settings and passes it to its script, so it can show up in that session's log. It no longer asks for the key in chat.

## Agent Reach addition

The Agent Reach instructions (English entry point and three upstream reference files) were read before inclusion at commit `8d9ecc1f5521fe7d223cde782aaa4005695e2671`, with its MIT licence. The added folder contains Markdown only: no executable scripts, binaries, bundled dependencies or credentials. Version and channel-table placeholders were resolved and a first-time setup note was added.

On 2026-12-04 the pin moved from `c70ae6d` (2026-11-08) to `8d9ecc1` (2026-11-24, still version 1.6.1). The five upstream commits in between were read: the skill now uses a mounted Agent Reach MCP server first when one is present (the routing rules are otherwise unchanged), and the code changes are hardening fixes (b23.tv links must be on that host, the browser debug connection stays on its own loopback port, bili-cli can no longer read the user's own browser cookies, and a CloakBrowser/Playwright version cap). The reference files are unchanged.

This review covers the bundled instructions, not a full audit or live validation of the separate CLI and its dependencies. Setup and channel additions download and run tools; browser channels may copy a site's existing session into a dedicated browser. Queries can send URLs, search terms and platform requests to external services. Platform login and optional keys remain separate setup steps. The skill restricts use to reading and forbids asking for passwords or printing credentials. See [setup](../tools/SETUP.md#agent-reach).

## Scrapling addition

`library/scrapling` was written for this library: Markdown only, no scripts, binaries or credentials (it passes the same automated checks with no flags). On request it installs [D4Vinci/Scrapling](https://github.com/D4Vinci/Scrapling) 0.5.2 from PyPI (BSD-3-Clause, commit `e00416f065f4793e2f2f01a48b2c8787560fbdda`). What was checked at that release:

- **Package and install.** The PyPI wheel (sha256 `b5a6b5fb98d8c61e60af69ebc7d420dbffcd7c5ea94f2a81491333f57c6a6bda`) is pure Python, its package files are identical to the git tag's, and it carries a PyPI provenance attestation from the repo's own `release-and-publish.yml` workflow. It builds with setuptools and has no `setup.py`, so installing runs no package code. With the `ai` extra, pip resolves 48 packages, all wheels; the two biggest are the Playwright and Patchright browser drivers (about 430 MB in all).
- **`scrapling install`** (optional, only for JavaScript pages) runs `patchright install chromium`, which downloads Chrome for Testing, its headless shell and ffmpeg from cdn.playwright.dev (about 330 MB), then `patchright install-deps chromium`, which installs system libraries with apt and needs root or sudo on Linux, then refreshes the public suffix list from publicsuffix.org. This is the package's only use of `subprocess`. Pointing `SCRAPLING_EXECUTABLE_PATH` at an existing Chromium avoids the download.
- **Network and telemetry.** No telemetry or analytics. The package contacts only the sites you scrape, plus Cloudflare DNS-over-HTTPS when you turn that option on. The MCP SDK brings in `opentelemetry-api`, which records nothing unless you install and configure an OpenTelemetry SDK.
- **Defaults the skill changes.** The HTTP fetcher imitates Chrome's TLS fingerprint and adds a Google referer by default, browser fetches add the Google referer too, and the fetcher, CLI and spiders do not read robots.txt unless a spider sets `robots_txt_obey`. The skill sends an honest User-Agent with `impersonate=None` and `stealthy_headers=False`, checks robots.txt itself, waits between requests and stops at the first block. Since 0.5.0 the only browser class is `StealthyFetcher` (Patchright with anti-detection patches); the skill lists it as available, not as a default, and forbids it, `solve_cloudflare` and proxies on sites that block bots.
- **MCP server.** stdio by default. The HTTP transport binds to 127.0.0.1 and refuses to start without a bearer token unless `--no-auth` is given. Its tools can save and load browser login state to files on your computer, run JavaScript in a page and connect to a running browser over CDP; the skill rules out the login-state tools, cookies and reusing a logged-in browser. Its built-in instructions include a tip on solving slider challenges, which the skill overrides. Since 0.5.2 the browser executable can only be set through an environment variable, not by a tool call.
- **Other.** Spider checkpoints (`crawldir`) are Python pickles, so the skill says to resume only from folders you created. Adaptive selectors store element fingerprints in an SQLite file inside the installed package. The automated checks flagged one line in the package, `--use-mock-keychain`, a standard Chromium flag that keeps the browser away from the system keychain.

Upstream also ships an agent skill (`agent-skill/Scrapling-Skill`); it was read but not copied, because it presents Cloudflare solving, cookies and proxies as normal steps. This is a read of the source, not a full audit of its dependencies (curl_cffi, Patchright, Playwright, the MCP SDK). See [setup](../tools/SETUP.md#scrapling-polite-web-scraping-for-your-agents).

## God's Eye View addition

`library/gods-eye-view` was written for this library: Markdown only, no scripts, binaries or credentials. On request it clones [bilawalsidhu/gods-eye-view](https://github.com/bilawalsidhu/gods-eye-view) at commit `6d4230ff04d8e0c28d47a152dcdbf09d16268f84` (MIT) and adds its stdio MCP server to Claude Code or Codex. That commit was read before adding: `package.json` has no install hooks and 18 runtime dependencies; the dev server binds to `localhost` with restricted allowed hosts; `/mcp` answers only direct local requests; server-side keys never reach the browser; optional OpenAI voice can reuse a local Codex sign-in (opt-in). The app reads public feeds and can spend the user's own API keys. This is a read of the source and its SECURITY.md, not a full audit of its npm dependencies. The skill forbids using it to follow or identify people, keeps it on localhost, and never asks for keys in chat. See [setup](../tools/SETUP.md#gods-eye-view-live-3d-world-globe-for-your-agents).

## Folder skills (added 2026-12-25)

Both were read in full and run through the same scan as the rest of the library, with no flags and no hidden characters.
- **`folder-structure-designer`** (mohitagw15856/pm-claude-skills, commit `8e4c830`): instructions only, with one reference file. Only this skill and the naming guide it links to were read, not the rest of that project.
- **`icm-architect`** (RinDig/icm-architect, commit `8bc2f56`): instructions, templates and four Python scripts that use only the standard library and make no network calls. `index.py` writes an `_index.md` in the folders you name, `links.py` and `viz.py` write the graph and page you ask for, and `quotes.py` only reads. The page from `viz.py` loads two pinned libraries (cytoscape and marked) from cdn.jsdelivr.net when you open it. It holds the full text of your notes, so treat it as you would the notes. As published it also ran any HTML found inside a note; here that HTML is shown as text.

## Before you trust a new skill

Skills can tell Claude to run commands, so treat a skill like any code you download. Read its `SKILL.md`, look at any `scripts/` folder, and be wary of skills that ask for API keys, install things globally, or contact services unrelated to what they do.

## Desktop control skills (added 2026-12-03)

The 10 `desktop` skills were read in full and run through the same scan as the rest of the library (`maintenance/scan.py`). None contains scripts or binaries. Three scan hits, all expected:
- `ai-tools-setup/references/hermes.md`: shows the official Hermes Agent install commands (`curl … | bash`, `iex (irm …)`) as documentation for the user to run; the skill doesn't run them itself.
- `computer-health-check/references/macos.md`: lists `~/Library/LaunchAgents` read-only to report startup items, and only suggests removing one after the user confirms.
- `terminal/SKILL.md`: warns *against* piping downloaded scripts into a shell.

The tools these skills drive run code on your computer:
- **agent-desktop** (`npm install -g agent-desktop`, pinned to 1.4.0 by `-SetupAgentDesktop`): its npm `postinstall` downloads the matching native binary from the project's GitHub release and checks its SHA-256 against the release's checksum file before using it. The Rust code has no HTTP client and no telemetry. It acts headless by default (accessibility APIs, no mouse or keyboard) and refuses physical input unless run with `--headed`. It can operate any app at your privilege level, including sending messages or buying things, so keep tool approvals on.
- **Desktop Commander** gives full file access and a terminal. Its own docs say `allowedDirectories` and `blockedCommands` can be bypassed (terminal commands ignore `allowedDirectories`), so treat them as guard rails. It sends pseudonymous usage telemetry (no file contents, paths or command arguments) to Google Analytics by default; turn it off with `set_config_value telemetryEnabled false`.


## Central brain skills and hooks (added 2026-12-03)

`brain-save`, `brain-query`, `brain-ingest` and `brain-lint` were written for this library. They are instructions only: they find the vault (`CENTRALBRAIN_DIR`, then `~/.claude/centralbrain/config.json`, then `~/Documents/centralbrain`), follow the vault's own `AGENTS.md`, and run `git` and the vault's two Python scripts (`.tools/build_maps.py`, `.tools/check_vault.py`, standard library plus PyYAML, no network).

`-SetupCentralBrain` / `--setup-centralbrain` installs `tools/centralbrain/brain-hook.ps1` (Windows) or `brain_hook.py` (Mac/Linux, standard library only) as Claude Code SessionStart and SessionEnd hooks. What they do and don't do:
- Network: only `git pull` / `git push` to the vault's own remote (with `GIT_TERMINAL_PROMPT=0` and timeouts), and a headless `claude -p` on the user's own Claude account. Nothing else is contacted and nothing is sent to third parties.
- The headless run is limited to `Read, Write, Edit, Glob, Grep, Bash(git *), Bash(python *)` with `--permission-mode acceptEdits`, works inside the vault folder, and gets the transcript as a plain-text file (tool output and `<system-reminder>` blocks stripped, capped at about 150,000 characters). Its prompt tells it to write no secrets.
- It sets `CENTRALBRAIN_SAVER=1`, and both hooks exit at once when they see it, so a save can't start another save.
- On Windows the worker is started through `Win32_Process.Create` (CIM) so it outlives Claude Code; it runs as the same user with no extra rights. On Mac/Linux it's a detached `python3` process.
- Files written: `~/.claude/centralbrain/` (script, `config.json`, `queue/`, `work/`, `hook.log`), the `hooks` entries in `~/.claude/settings.json` (backed up first; other entries kept), and a marked block in `~/.claude/CLAUDE.md` and `~/.codex/AGENTS.md`.
