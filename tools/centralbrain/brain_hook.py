#!/usr/bin/env python3
"""Central brain hooks for Claude Code on macOS and Linux (Windows uses brain-hook.ps1).

Installed by agent-skills: ./install.sh --setup-centralbrain. Lives in ~/.claude/centralbrain/
next to config.json (vault path and settings), queue/ and hook.log.

  start    SessionStart hook. Pulls the vault, prints 70 Maps/Now.md so Claude starts with the
           brain in context, retries saves that got stuck, and queues finished Codex sessions.
  end      SessionEnd hook. Queues this session, starts a detached worker, returns at once.
  worker   Internal. Commits and pushes vault changes; if the session had real work and isn't
           saved yet, runs a headless `claude -p` that files it into the brain, then pushes.
  install  Used by install.sh: copies this file to ~/.claude/centralbrain/, writes config.json,
           adds the hooks to ~/.claude/settings.json and the brain block to the global
           CLAUDE.md and Codex AGENTS.md.
  convert  convert TRANSCRIPT OUT: turn a Claude Code or Codex transcript into plain text.

Standard library only. Nothing here sends data anywhere except git push to the user's own
vault remote and the headless Claude run on the user's own Claude account.
"""
import datetime as dt
import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
CONFIG = HERE / "config.json"
QUEUE = HERE / "queue"
WORK = HERE / "work"
LOG = HERE / "hook.log"
MARK_START = "<!-- centralbrain:start -->"
MARK_END = "<!-- centralbrain:end -->"
HOOK_TAG = "centralbrain/brain"  # every hook command we add contains this


def log(event, msg):
    try:
        with open(LOG, "a", encoding="utf-8") as f:
            f.write(f"{dt.datetime.now():%Y-%m-%d %H:%M:%S} {event} {msg}\n")
    except OSError:
        pass


def load_config():
    cfg = {"vault": str(Path.home() / "Documents" / "centralbrain"), "autosave": True,
           "model": "sonnet", "min_prompts": 3, "codex": True}
    try:
        cfg.update(json.loads(CONFIG.read_text(encoding="utf-8")))
    except (OSError, ValueError):
        pass
    return cfg


def git(vault, *args, timeout=30):
    env = dict(os.environ, GIT_TERMINAL_PROMPT="0")
    try:
        p = subprocess.run(["git", *args], cwd=vault, env=env, capture_output=True, text=True, timeout=timeout)
    except (OSError, subprocess.TimeoutExpired) as e:
        log("git", f"{' '.join(args)}: {e}")
        return None
    if p.returncode != 0:
        log("git", f"{' '.join(args)} failed: {p.stderr.strip()[:300]}")
    return p


def sync_vault(vault, message):
    s = git(vault, "status", "--porcelain", timeout=20)
    if s and s.stdout.strip():
        git(vault, "add", "-A", timeout=60)
        git(vault, "commit", "-q", "-m", message, timeout=60)
    p = git(vault, "push", "-q", timeout=90)
    if p is not None and p.returncode != 0:
        git(vault, "pull", "--no-rebase", "-q", timeout=90)
        git(vault, "push", "-q", timeout=90)


def safe_id(s):
    return re.sub(r"[^A-Za-z0-9_.-]", "_", s)


def enqueue(session_id, transcript, cwd, origin):
    QUEUE.mkdir(parents=True, exist_ok=True)
    sid = safe_id(session_id)
    job = {"session_id": session_id, "transcript": transcript, "cwd": cwd, "origin": origin,
           "queued": dt.datetime.now().isoformat()}
    (QUEUE / f"{sid}.json").write_text(json.dumps(job, indent=2), encoding="utf-8")
    return sid


def start_detached(sid):
    WORK.mkdir(parents=True, exist_ok=True)
    with open(os.devnull, "rb") as dn, open(WORK / "worker.err", "ab") as err:
        subprocess.Popen([sys.executable, str(Path(__file__).resolve()), "worker", sid],
                         stdin=dn, stdout=err, stderr=err, start_new_session=True, cwd=str(HERE))


SKIP_USER = re.compile(r"^(<(environment_context|user_instructions|permissions|local-command|command-message|command-name)|# AGENTS\.md instructions)")


def convert(path, out_path, max_msg=3000, max_total=150000):
    """Claude Code / Codex JSONL transcript -> 'USER: / ASSISTANT:' text. Returns real user prompts."""
    parts, prompts = [], 0
    with open(path, encoding="utf-8", errors="replace") as f:
        for line in f:
            if len(line) < 20 or not re.search(r'"role"\s*:\s*"(user|assistant)"', line):
                continue
            try:
                o = json.loads(line)
            except ValueError:
                continue
            if not isinstance(o, dict) or o.get("isSidechain") or o.get("isMeta"):
                continue
            m = None
            for cand in (o.get("message"), o.get("payload"), o):
                if isinstance(cand, dict) and cand.get("role") in ("user", "assistant"):
                    m = cand
                    break
            if not m:
                continue
            content = m.get("content")
            texts = []
            if isinstance(content, str):
                texts.append(content)
            elif isinstance(content, list):
                for c in content:
                    if isinstance(c, dict) and c.get("type") in ("text", "input_text", "output_text") and c.get("text"):
                        texts.append(str(c["text"]))
            text = re.sub(r"(?s)<system-reminder>.*?</system-reminder>", "", "\n".join(texts)).strip()
            if not text:
                continue
            if m["role"] == "user":
                if SKIP_USER.match(text):
                    continue
                prompts += 1
                label = "USER"
            else:
                label = "ASSISTANT"
            if len(text) > max_msg:
                text = text[:max_msg] + " [...]"
            parts.append(f"{label}: {text}\n")
    allt = "\n".join(parts)
    if len(allt) > max_total:
        allt = allt[:30000] + "\n[... middle of the conversation cut ...]\n\n" + allt[-(max_total - 30000):]
    Path(out_path).write_text(allt, encoding="utf-8")
    return prompts


SAVER_PROMPT = """You are saving a finished AI session into the user's central brain. You are already in the vault folder: run git and python commands directly, without cd.
1. Read AGENTS.md and follow its procedure "Save a session" exactly, including the maps, the check, git commit and git push.
2. The session's conversation is in this plain-text file: {text}
   Session id: {sid}. Origin: {origin}. Its working folder: {cwd}. Today: {today}.
3. If 30 Sessions already has a note with this session_id (or clearly the same conversation), update that note instead of creating a new one.
4. If the conversation has no real work, decisions or useful information (greetings, a single quick question), change nothing and stop.
5. You are running unattended: never ask questions. Never write secrets: record "a credential (what) appears in (where) - rotate it" instead.
"""
SAVER_TOOLS = "Read,Write,Edit,Glob,Grep,Bash(git *),Bash(python *),Bash(python3 *),Bash(py *)"


def run_saver(cfg, job, text_path, sid):
    claude = shutil.which("claude")
    if not claude:
        log("worker", "autosave skipped: claude is not on PATH")
        return
    prompt = SAVER_PROMPT.format(text=text_path, sid=job.get("session_id"), origin=job.get("origin"),
                                 cwd=job.get("cwd") or "unknown", today=dt.date.today().isoformat())
    env = dict(os.environ, CENTRALBRAIN_SAVER="1")
    with open(WORK / f"{sid}.out.txt", "w", encoding="utf-8") as out:
        try:
            p = subprocess.run([claude, "-p", "--model", str(cfg.get("model", "sonnet")),
                                "--permission-mode", "acceptEdits", "--allowedTools", SAVER_TOOLS,
                                "--add-dir", str(WORK)],
                               input=prompt, text=True, cwd=cfg["vault"], env=env, stdout=out, stderr=out, timeout=1800)
            log("worker", f"saver for {sid} exited {p.returncode}")
        except (OSError, subprocess.TimeoutExpired) as e:
            log("worker", f"saver for {sid} failed: {e}")


def already_saved(vault, session_id, transcript):
    sess = Path(vault) / "30 Sessions"
    if not sess.is_dir():
        return False
    limit = Path(transcript).stat().st_mtime - 600
    for note in sess.glob("*.md"):
        try:
            if session_id in note.read_text(encoding="utf-8", errors="replace") and note.stat().st_mtime > limit:
                log("worker", f"{session_id} already saved in {note.name}")
                return True
        except OSError:
            pass
    return False


def cmd_worker(sid):
    cfg = load_config()
    vault = cfg["vault"]
    q, run = QUEUE / f"{sid}.json", QUEUE / f"{sid}.running"
    if not q.exists():
        return
    if run.exists() and run.stat().st_mtime > time.time() - 3600:
        return
    WORK.mkdir(parents=True, exist_ok=True)
    run.write_text(dt.datetime.now().isoformat())
    try:
        job = json.loads(q.read_text(encoding="utf-8"))
        sync_vault(vault, f"brain: changes from session {sid}")
        transcript = job.get("transcript") or ""
        if cfg.get("autosave") and transcript and Path(transcript).is_file() \
                and not already_saved(vault, str(job.get("session_id")), transcript):
            txt = WORK / f"{sid}.txt"
            n = convert(transcript, txt)
            if n < int(cfg.get("min_prompts", 3)):
                log("worker", f"{sid}: {n} prompts, below min_prompts; not saved")
            else:
                git(vault, "pull", "--no-rebase", "-q", timeout=90)
                run_saver(cfg, job, str(txt), sid)
                sync_vault(vault, f"brain: auto-save session {sid}")
            txt.unlink(missing_ok=True)
        q.unlink(missing_ok=True)
    except Exception as e:  # never let a hook crash loudly
        log("worker", f"{sid}: {e!r}")
    finally:
        run.unlink(missing_ok=True)


def cmd_end():
    try:
        data = json.loads(sys.stdin.read() or "{}")
    except ValueError:
        return
    cfg = load_config()
    if not data.get("session_id") or not (Path(cfg["vault"]) / "AGENTS.md").exists():
        return
    sid = enqueue(str(data["session_id"]), str(data.get("transcript_path") or ""), str(data.get("cwd") or ""), "claude_code")
    start_detached(sid)


def cmd_start():
    cfg = load_config()
    vault = Path(cfg["vault"])
    if not (vault / "AGENTS.md").exists():
        print(f"Central brain: no vault at {vault} yet (run agent-skills ./install.sh --setup-centralbrain).")
        return
    git(vault, "pull", "--ff-only", "-q", timeout=15)
    now = ""
    try:
        now = (vault / "70 Maps" / "Now.md").read_text(encoding="utf-8")
    except OSError:
        pass
    now = re.sub(r"(?s)^\s*---.*?\n---\s*\n", "", now, count=1)
    if len(now) > 7500:
        now = now[:7500] + "\n[... cut: read the full file]"
    print(f"""# Central brain
The user's central brain is the Obsidian vault at {vault} (a git repo). It holds their projects, repos, past AI sessions, clients, tools and knowledge, and it replaces re-reading old chats.
- Before asking about past work, look it up there: the project's note in 10 Projects, then its links. Vault rules: AGENTS.md at the vault root.
- When this session involves real work or decisions, save it to the brain before you finish (brain-save skill, or AGENTS.md "Save a session"), and say in one line what you saved.
Current state (70 Maps/Now.md):

{now}""")
    sys.stdout.flush()
    try:
        housekeeping(cfg)
    except Exception as e:
        log("start", f"housekeeping: {e!r}")


def housekeeping(cfg):
    started = 0
    if QUEUE.is_dir():
        for f in sorted(QUEUE.glob("*.json")):
            if started >= 2:
                break
            run = QUEUE / f"{f.stem}.running"
            if f.stat().st_mtime > time.time() - 1200:
                continue
            if run.exists() and run.stat().st_mtime > time.time() - 3600:
                continue
            start_detached(f.stem)
            started += 1
    codex_sessions = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex") / "sessions"
    if not (cfg.get("autosave") and cfg.get("codex") and codex_sessions.is_dir()):
        return
    stamp = HERE / "codex-scan.txt"
    cutoff = time.time() - 1800
    if not stamp.exists():
        stamp.write_text(str(cutoff))  # first run: start from now, no backfill
        return
    try:
        last = float(stamp.read_text().strip())
    except ValueError:
        last = cutoff
    new = sorted((p for p in codex_sessions.rglob("rollout-*.jsonl") if last < p.stat().st_mtime <= cutoff),
                 key=lambda p: p.stat().st_mtime)[:5]
    for p in new:
        m = re.search(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}", p.name)
        sid = enqueue("codex-" + (m.group(0) if m else p.stem), str(p), "", "codex")
        start_detached(sid)
    stamp.write_text(str(new[-1].stat().st_mtime if new else cutoff))


# ---- install ---------------------------------------------------------------------------------
def brain_block(vault):
    return f"""{MARK_START}
## Central brain
My central brain is the Obsidian vault at `{vault}` (a git repo). It holds my projects, repos, past AI sessions, clients, tools and knowledge, so you don't need old chats.
- Before you answer about my past work, projects, clients, tools or decisions, read `70 Maps/Now.md` there, then the notes you need (search file names and `aliases`). Don't ask me to re-explain what the brain already says.
- When you write to the brain, follow the vault's `AGENTS.md`.
- When a session has real work or decisions, save it to the brain before you finish (brain-save skill, or AGENTS.md "Save a session") and tell me in one line what you saved.
{MARK_END}
"""


def put_block(path, block):
    path.parent.mkdir(parents=True, exist_ok=True)
    old = path.read_text(encoding="utf-8") if path.exists() else ""
    pat = re.compile(re.escape(MARK_START) + r".*?" + re.escape(MARK_END) + r"\n?", re.S)
    new = pat.sub(lambda _: block, old) if pat.search(old) else (old.rstrip("\n") + "\n\n" + block if old.strip() else block)
    if new != old:
        path.write_text(new, encoding="utf-8")
    return path


def merge_settings(settings_path, start_cmd, end_cmd):
    data = {}
    if settings_path.exists():
        try:
            data = json.loads(settings_path.read_text(encoding="utf-8") or "{}")
        except ValueError:
            raise SystemExit(f"  ! {settings_path} isn't valid JSON; fix it, then run the setup again.")
        shutil.copy2(settings_path, str(settings_path) + ".bak-centralbrain")
    hooks = data.setdefault("hooks", {})
    for event, cmd, matcher, timeout in (("SessionStart", start_cmd, "startup|resume|clear|compact", 30),
                                         ("SessionEnd", end_cmd, None, 60)):
        groups = [g for g in hooks.get(event, []) if HOOK_TAG not in json.dumps(g)]
        group = {"hooks": [{"type": "command", "command": cmd, "timeout": timeout}]}
        if matcher:
            group = {"matcher": matcher, **group}
        hooks[event] = groups + [group]
    settings_path.parent.mkdir(parents=True, exist_ok=True)
    settings_path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def cmd_install(argv):
    import argparse
    ap = argparse.ArgumentParser(prog="brain_hook.py install")
    ap.add_argument("--vault", required=True)
    ap.add_argument("--no-autosave", action="store_true")
    ap.add_argument("--claude-home", default=os.environ.get("CLAUDE_CONFIG_DIR") or str(Path.home() / ".claude"))
    ap.add_argument("--codex-home", default=os.environ.get("CODEX_HOME") or str(Path.home() / ".codex"))
    ap.add_argument("--target", default="both", choices=["claude", "codex", "both"])
    a = ap.parse_args(argv)
    vault = str(Path(a.vault).expanduser().resolve())
    dest = Path(a.claude_home) / "centralbrain"
    dest.mkdir(parents=True, exist_ok=True)
    target = dest / "brain_hook.py"
    if Path(__file__).resolve() != target.resolve():
        shutil.copy2(Path(__file__).resolve(), target)
    cfg_path = dest / "config.json"
    cfg = {}
    try:
        cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        pass
    cfg.update({"vault": vault, "autosave": not a.no_autosave})
    for k, v in (("model", "sonnet"), ("min_prompts", 3), ("codex", True)):
        cfg.setdefault(k, v)
    cfg_path.write_text(json.dumps(cfg, indent=2) + "\n", encoding="utf-8")
    print(f"  config: {cfg_path} (vault {vault}, autosave {'on' if cfg['autosave'] else 'off'})")
    py = shutil.which("python3") or sys.executable
    if a.target != "codex":
        base = f'"{py}" "{target}"'
        merge_settings(Path(a.claude_home) / "settings.json", f"{base} start", f"{base} end")
        print(f"  Claude Code: SessionStart and SessionEnd hooks added to {Path(a.claude_home) / 'settings.json'}")
        print(f"  Claude Code: brain block in {put_block(Path(a.claude_home) / 'CLAUDE.md', brain_block(vault))}")
    if a.target != "claude":
        print(f"  Codex: brain block in {put_block(Path(a.codex_home) / 'AGENTS.md', brain_block(vault))}")


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "start"
    if cmd == "install":
        return cmd_install(sys.argv[2:])
    if cmd == "convert":
        print(convert(sys.argv[2], sys.argv[3]))
        return
    # The headless saver runs Claude Code too; its own hooks must do nothing.
    if os.environ.get("CENTRALBRAIN_SAVER") == "1":
        return
    if cmd == "start":
        cmd_start()
    elif cmd == "end":
        cmd_end()
    elif cmd == "worker" and len(sys.argv) > 2:
        cmd_worker(safe_id(sys.argv[2]))


if __name__ == "__main__":
    main()
