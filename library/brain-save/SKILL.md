---
name: brain-save
description: "Save the current session into the user's central brain (an Obsidian vault shared by all their AI agents): write the session note and its work record (prompts, outputs, issues, code, lessons), update the project, repo, client and tool notes it touched, file reusable knowledge, append to the log, rebuild the maps and git push. Use when the user says 'save this to my brain', 'update my centralbrain', 'remember this', or at the end of any session where real work or decisions happened."
---

# Save this session to the brain

**Needs:** the CentralBrain notes vault. Windows: `.\install.ps1 -SetupCentralBrain`.

## Find the vault
Use the first one that exists:
1. The `CENTRALBRAIN_DIR` environment variable.
2. `"vault"` in `~/.claude/centralbrain/config.json` (written by the agent-skills installer's central brain option).
3. `~/Documents/centralbrain`, then `~/centralbrain`.
4. In a cloud session: a checked-out repo named `centralbrain`. If there isn't one, ask the user to attach their brain repo.

If none exists, tell the user to run `install.ps1 -SetupCentralBrain` (Windows) or `install.sh --setup-centralbrain` (Mac/Linux) from agent-skills, then stop.

Then read `AGENTS.md` at the vault root. It holds the vault's rules and the exact procedure. Where it disagrees with this skill, `AGENTS.md` wins.

## Do it
Follow the vault's **Save a session** procedure. In short:
1. `git pull --ff-only` in the vault.
2. Write `30 Sessions/YYYY-MM-DD Title.md`, or update it if a note with this `session_id` already exists. Include: what the user asked, what got done (with commits, files, links), decisions and facts worth keeping, open items as `- [ ]`, outputs, and coverage.
3. Write the work record (`AGENTS.md`, Save a session, step 3):
   - `31 Prompts/Prompts - <session note>`: every message the user wrote, verbatim with secrets redacted, each with its result and quality tags (clear-goal, vague, missing-context, scope-change, correction, ...).
   - `32 Outputs`: one note per deliverable, with `status` shipped / partial / failed / abandoned / superseded, commits and how it was verified.
   - `34 Issues`: one note per failure, bug, blocker or mistake, yours included, with `cause` (agent / jerry / tool / environment / external), root cause, fix and lesson.
   - `25 Code`: update or create the component notes for code that changed (files, how it works, a history line with the commit).
   - `36 Lessons`: add evidence to a lesson that repeats; create one for a new, general lesson.
   - Add a Review section (went well, went badly, the user's prompting, agent behaviour) to the session note.
4. Update every project, repo, business and tool note this session changed: a dated Timeline line, decisions, open items (tick done ones), `last_active` and `updated`. Create notes for new projects, clients or tools.
5. Put reusable learning (how something works, research, a good answer) in `55 Knowledge`.
6. Append `## [YYYY-MM-DD] save | <title>` and 1-3 bullets to `70 Maps/Log.md`.
7. Run `python .tools/build_maps.py . YYYY-MM-DD` and `python .tools/check_vault.py .` (`python3` or `py` if needed), fix anything it reports, then `git add -A`, `git commit -m "brain: save <title>"`, `git push`.

## Rules that matter most
- No secrets in notes: write "a credential (<what>) appears in <where> - rotate it", never the value.
- Facts with dates. Don't guess. Don't invent numbers, clients or results.
- Search before creating: update existing notes (match file names and `aliases`) instead of making duplicates.
- Never touch `.obsidian/`. Never force-push.
- Tell the user in one or two lines what you saved and where.
