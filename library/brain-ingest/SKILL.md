---
name: brain-ingest
description: "Process new sources dropped in the user's central brain (Obsidian vault) raw inbox, such as web clippings, claude.ai or ChatGPT chat exports, Codex logs, PDFs and notes: turn each into session or knowledge notes, link them to the right projects and clients, log it, rebuild the maps and push. Use when the user says 'ingest', 'process my raw folder', 'add these chats to my brain' or drops files into 05 Raw."
---

# Ingest sources into the brain

**Needs:** the same CentralBrain setup as `brain-save`, plus files in the vault's `05 Raw` folder.

## Find the vault
Use the first one that exists:
1. The `CENTRALBRAIN_DIR` environment variable.
2. `"vault"` in `~/.claude/centralbrain/config.json` (written by the agent-skills installer's central brain option).
3. `~/Documents/centralbrain`, then `~/centralbrain`.
4. In a cloud session: a checked-out repo named `centralbrain`. If there isn't one, ask the user to attach their brain repo.

If none exists, tell the user to run `install.ps1 -SetupCentralBrain` (Windows) or `install.sh --setup-centralbrain` (Mac/Linux) from agent-skills, then stop.

Then read `AGENTS.md` at the vault root. It holds the vault's rules and the exact procedure. Where it disagrees with this skill, `AGENTS.md` wins.

## Do it
1. `git pull --ff-only`. List the files in `05 Raw/` (clippings, chats, files) that `70 Maps/Log.md` doesn't name in an `ingest` entry yet.
2. Take them **one at a time**. Never edit or delete anything in `05 Raw`.
   - **Chat exports** (claude.ai `conversations.json`, ChatGPT `conversations.json`, Codex `rollout-*.jsonl`): one `30 Sessions` note per conversation with real content, with `origin` set to `claude_ai`, `chatgpt` or `codex`. Skip empty and trivial ones. A big export is worth a short plan first: count the conversations and do them in batches.
   - **Clippings and files**: write or update `55 Knowledge` notes (`sources` links back to the raw file). Update the project, client and tool notes the source touches.
3. Cross-link everything you touched. One source often changes 5-15 notes.
4. Per source, append `## [YYYY-MM-DD] ingest | <file name>` with 1-3 bullets to `70 Maps/Log.md`.
5. Rebuild the maps, run the check, commit and push (see AGENTS.md). Report what was added.

No secrets in notes, ever. Exports contain everything the user typed, including pasted keys: record "a credential (<what>) appears in <where> - rotate it" instead.
