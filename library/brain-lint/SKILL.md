---
name: brain-lint
description: "Health-check and clean up the user's central brain (Obsidian vault): run the vault checker, fix broken links and properties, find contradictions, stale statuses and dates, finished work still marked open, duplicate or orphan notes and unfiled inbox items, then rebuild the maps and push. Use when the user says 'clean up my brain', 'lint the vault', 'check my centralbrain', or weekly."
---

# Clean up the brain

**Needs:** the same CentralBrain setup as `brain-save`, plus Python.

## Find the vault
Use the first one that exists:
1. The `CENTRALBRAIN_DIR` environment variable.
2. `"vault"` in `~/.claude/centralbrain/config.json` (written by the agent-skills installer's central brain option).
3. `~/Documents/centralbrain`, then `~/centralbrain`.
4. In a cloud session: a checked-out repo named `centralbrain`. If there isn't one, ask the user to attach their brain repo.

If none exists, tell the user to run `install.ps1 -SetupCentralBrain` (Windows) or `install.sh --setup-centralbrain` (Mac/Linux) from agent-skills, then stop.

Then read `AGENTS.md` at the vault root. It holds the vault's rules and the exact procedure. Where it disagrees with this skill, `AGENTS.md` wins.

## Do it
1. `git pull --ff-only`. Run `python .tools/check_vault.py .` and fix everything it reports (SECRET first, then YAML and LINK).
2. Read `70 Maps/Now.md` and `70 Maps/Open items.md`, then check:
   - contradictions between notes (status, dates, prices, versions); the newer dated fact wins, and the Timeline keeps the history;
   - projects marked active with no activity in 30+ days (ask before changing to paused);
   - open items that a later session or commit shows as done;
   - names mentioned in several notes without a note of their own, and notes nothing links to;
   - duplicate notes (merge into one, keep the other name as an alias);
   - items in `00 Inbox` to file.
3. Fix what is clear. List the rest for the user as questions.
4. Append `## [YYYY-MM-DD] lint | <summary>` to `70 Maps/Log.md`, rebuild the maps, run the check, commit and push.
