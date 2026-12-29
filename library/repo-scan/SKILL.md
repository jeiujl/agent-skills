---
name: repo-scan
description: Audits a codebase across C/C++, Java/Android, iOS and web in one pass. Tells you how much code is really yours, what is third-party and what is dead weight, gives every module a verdict (keep, merge, rebuild, retire) and can make an HTML report. Use when taking over a large or old codebase, before a big refactor or merge, or to find libraries copied into the source.
argument-hint: "<path> [--level fast|standard|deep|full] [--modules a,b] [--refresh] [--gap-check]"
metadata:
  origin: https://github.com/haibindev/repo-scan (MIT)
---

# repo-scan

**Needs:** Python 3. On Windows, Git Bash is the reliable shell for its scripts.

A Python script does the counting; you read a few files per module and make the judgement calls. It needs Python 3.7 or newer and nothing else; with git installed it also reports commit activity.

The full method is in [workflow.md](workflow.md), written in Chinese by its author. Read it before you start and follow it. This page is the short version in English. **Write the report in the user's language**, whatever language the method is in.

The other files use two placeholders that nothing fills in there: a dollar sign with `{CLAUDE_SKILL_DIR}` is the folder this SKILL.md is in, and a dollar sign with `ARGUMENTS` is the path to scan. Put the real values in yourself before you run a command from them. Do the same with the commands below if they reach you with a variable instead of a path. On Windows, use `py -3` instead of `python3`. On Mac and Linux, use `python3` where the other files say `python`.

## 1. Scan

Ask where the output may go if the user hasn't said; the default writes into the scanned project. Later scans skip a folder called `scan-output`.

```bash
# large project or several projects in one folder: one report per project
python3 "${CLAUDE_SKILL_DIR}/scripts/pre-scan.py" "<path>" -d "<path>/scan-output"

# small project: one file
python3 "${CLAUDE_SKILL_DIR}/scripts/pre-scan.py" "<path>" -o "<path>/repo-scan-data.md"
```

What `-d` writes:

- **Several projects:** `index.md` with one line per project: build system, number and size of source files, tech stack, last change. Read it first. Each project has its own report, `<project>.md`. A project that contains other projects gets a folder with its own `index.md` instead.
- **One project:** only `<folder name>.md`, without an `index.md`. But the script counts every folder with a build file, or with 3 or more source files directly in it, as a project, so one app with a full `src/` folder comes out as several. For a single app, use `-o`.

Third-party libraries found in the source, likely duplicates and git activity are in the project reports and in the single file, not in `index.md`.

With several projects, `-d` leaves out what belongs to none of them: folders without a build file and with fewer than 3 source files, a shared `third_party` folder, and a git repository around the whole folder. Scan the whole folder into one file as well, and read that too:

```bash
python3 "${CLAUDE_SKILL_DIR}/scripts/pre-scan.py" "<path>" -o "<path>/scan-output/repo-scan-data.md"
```

**Scanning again overwrites these files, with everything you added to them.** If the output folder already holds a report, use a new folder, or `--refresh` if only the overall summary is out of date.

## 2. Read, by level

Never read everything unless the level is `full`.

| Level | Files read per module | Use it for |
|---|---|---|
| `fast` | 1 to 2 | hundreds of modules, a first overview |
| `standard` (default) | 2 to 5 | a normal audit |
| `deep` | 5 to 10 | chosen modules: errors, threads, memory, API. Read [deep-mode.md](deep-mode.md) first |
| `full` | all | before merging code bases. Read [full-mode.md](full-mode.md) first |

These options are for you, not for the scripts. `--modules a,b` limits the work to those modules. `--refresh` only rewrites the overall summary (see deep-mode.md).

`--gap-check` looks for C and C++ code that was left behind when modules were merged. Copy `config/gap-config-example.json` to a place outside this skill's folder (an update replaces that folder), fill in the paths, and run:

```bash
python3 "${CLAUDE_SKILL_DIR}/scripts/capability_gap.py" --config "<your copy>" -o "<path>/capability-gap-report.md"
```

It compares only the files directly in the folders you name, not in their subfolders. The report is in Chinese, as `.md` and `.html`.

## 3. Judge

Give every module one verdict, with the evidence for it:

| Verdict | Meaning |
|---|---|
| **Core** | keep and invest |
| **Purify & Merge** | good, but it exists more than once: extract it and merge |
| **Reshape** | needed, but not in this shape: rebuild it |
| **Retire** | no longer needed |

Say what you did not look at. [reference.md](reference.md) helps you recognise build systems and outdated patterns.

## 4. Write the report

Add your analysis to the end of each project's `.md` file. The HTML page only finds the headings, field names and verdicts below, or the Chinese ones in workflow.md. Keep them exactly as they are, also when the text around them is in another language.

````markdown
- **Project**: engine
- **Audit Date**: 2026-01-31
- **Overview**: one sentence

## I. Asset Tree
```text
codec/    # what it is
```

## II. Module Descriptions
### 2.1 codec — short description
- **Physical Location**: engine/codec
- **Capability Matrix**: what it does
- **Core Code Modules**: `FrameQueue`
- **Dependencies**: what it uses and what uses it
- **Third-Party Libs**: name, version, purpose
- **Code Size**: files and size
- **Quality Assessment**:
  - Architecture: ...
  - Legacy: ...
  - Activity: ...
  - **Verdict: Core**

## III. Asset Triage
| Module | Function | Third-party | Dependencies | Activity | Quality | Verdict |
|---|---|---|---|---|---|---|

## Appendix: third-party libraries
| Library | Version | Location | Size | Used by | Usage | Assessment |
|---|---|---|---|---|---|---|

## Audit Summary
### Project Profile
### Key Risks
### Priority Actions
````

The three parts of the summary are lists. For the `deep` level, add `## Deep Analysis` with lists under `### Files Read`, `### Thread Safety`, `### Memory Management`, `### Error Handling`, `### API Consistency`, `### Deep Supplementary Findings` and `### Verdict Revisions`.

With several projects, then read all project reports once more together and add to `index.md` what only shows across projects: duplicates, shared risks, what to do first. If that changes a verdict, change it in the project report too: the totals on the summary page come from there.

````markdown
## Cross-Module Review
### Capability Overlap
| Capability | Modules | Suggestion |
|---|---|---|
### Dependency Topology
| Level | Module | Dependents | Note |
|---|---|---|---|
### Verdict Revisions
| Module | Original | Revised | Reason |
|---|---|---|---|
### Global Critical Risks
| Risk | Severity | Scope | Suggestion |
|---|---|---|---|
### Refactoring Priority
1. ...

## Audit Summary
(the same three parts as above)
````

## 5. HTML report (optional)

Each page gets the name of its `.md` file. A summary page links only to pages that already exist, so make the project pages first, then the `index.md` files, the top one last:

```bash
python3 "${CLAUDE_SKILL_DIR}/scripts/gen_html.py" "<path>/scan-output/<project>.md" --lang en
python3 "${CLAUDE_SKILL_DIR}/scripts/gen_html.py" "<path>/scan-output/index.md" --lang en
```

With one project or a single file, run it once, on the `.md` file that holds your analysis. `--lang` takes `en` or `zh`.

The page leaves out headings it doesn't know, such as the file-by-file part of the `full` level, so give the user the `.md` files too. The script prints a warning (警告) with the names of modules whose verdict it didn't recognise.

`scripts/cleanup.py "<path>/scan-output" --dry-run` lists subfolders that hold nothing but raw scan data you never added to. Without `--dry-run` it deletes them. Show the user the list first. It keeps everything else.
