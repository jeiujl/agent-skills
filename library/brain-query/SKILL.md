---
name: brain-query
description: "Answer a question from the user's central brain (their Obsidian vault of projects, repos, sessions, clients, tools and knowledge) instead of re-reading old chats, citing the notes used, and file answers worth keeping back into the vault. Use when the user asks 'ask my brain', 'what do I know about X', 'what did we decide about', 'what's open on', or any question about their own past work, projects, clients or decisions."
---

# Ask the brain

**Needs:** the same CentralBrain setup as `brain-save`.

## Find the vault
Use the first one that exists:
1. The `CENTRALBRAIN_DIR` environment variable.
2. `"vault"` in `~/.claude/centralbrain/config.json` (written by the agent-skills installer's central brain option).
3. `~/Documents/centralbrain`, then `~/centralbrain`.
4. In a cloud session: a checked-out repo named `centralbrain`. If there isn't one, ask the user to attach their brain repo.

If none exists, tell the user to run `install.ps1 -SetupCentralBrain` (Windows) or `install.sh --setup-centralbrain` (Mac/Linux) from agent-skills, then stop.

Then read `AGENTS.md` at the vault root. It holds the vault's rules and the exact procedure. Where it disagrees with this skill, `AGENTS.md` wins.

## Do it
1. Read `70 Maps/Now.md` (active projects, to-dos, latest log) and `70 Maps/Home.md` (the index).
2. Find the matching notes: grep the vault for the names, `aliases` and keywords in the question. Open the project or client note first, then follow its links only as far as you need.
3. Answer with `[[Note name]]` links to the notes you used. Give dates. Say plainly what the brain doesn't know, and don't fill gaps with guesses.
4. If the answer took real work and will be useful again (a comparison, a summary across projects, a decision record), save it as a `55 Knowledge` note. Append `## [YYYY-MM-DD] query | <question>` to `70 Maps/Log.md`, rebuild the maps, run the check, commit and push (see AGENTS.md).
