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
  import-chats EXPORT [--days N]
           Turn a claude.ai or ChatGPT data export (.zip, folder or conversations.json) into one
           text file per conversation in the vault's 05 Raw/chats/, keys and emails redacted.
  backfill [--days N] [--max N] [--list] [--yes]
           Save past chats into the brain, one headless run at a time: Claude Code and Codex
           sessions on this computer from the last N days (default 90), plus imported chats in
           05 Raw/chats that aren't filed yet. Skips chats already saved; safe to stop and rerun.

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


SAVER_MARK = "You are saving a finished AI session into the user's central brain"
SAVER_PROMPT = SAVER_MARK + """. You are already in the vault folder: run git and python commands directly, without cd.
1. Read AGENTS.md and follow its procedure "Save a session" exactly, including the maps, the check, git commit and git push.
2. The session's conversation is in this plain-text file: {text}
   Session id: {sid}. Origin: {origin}. Its working folder: {cwd}. Started: {started}. Last active: {last}. Today: {today}.
   Name and date the session note by when it started, not by today.
3. If 30 Sessions already has a note with this session_id (or clearly the same conversation), update that note instead of creating a new one.
4. Write the full work record that procedure asks for: the prompts note (every message the user wrote, verbatim and redacted, with its result and quality tags), one 32 Outputs note per deliverable with its status (shipped / partial / failed / abandoned), one 34 Issues note per failure, bug, blocker or mistake (the agent's own included) with cause, fix and lesson, the 25 Code notes for code that changed, and 36 Lessons when a lesson repeats or is new. Be specific (files, commits, numbers) and honest.
5. If the conversation has no real work, decisions or useful information (greetings, a single quick question), change nothing and stop.
6. You are running unattended: never ask questions. Never write secrets: record "a credential (what) appears in (where) - rotate it" instead.
"""
RAW_PROMPT = """You are filing an imported chat into the user's central brain. You are already in the vault folder: run git and python commands directly, without cd.
1. Read AGENTS.md and follow its procedure "Ingest sources" for this one source only: "{raw}" (a {origin} conversation, started {started}, last active {last}). Read the plain-text copy at {text}; don't edit the source.
2. Make or update one session note in 30 Sessions for it, with session_id {sid} and origin {origin}, named and dated by when it started, and its work record (prompts note, outputs, issues, code and lessons, as AGENTS.md's "Save a session" step 3 describes). Update the projects, businesses, tools and knowledge notes it touches. If 30 Sessions already has a note with this session_id, update that note instead.
3. If the chat has no real work, decisions or useful information, make no session note. Either way, add the Log entry "## [{today}] ingest | {name}" (add "nothing to keep" as its bullet in that case) so it isn't read again, then run the maps and the check, commit and push.
4. You are running unattended: never ask questions. Never write secrets: record "a credential (what) appears in (where) - rotate it" instead.
"""
SAVER_TOOLS = "Read,Write,Edit,Glob,Grep,Bash(git *),Bash(python *),Bash(python3 *),Bash(py *)"


def transcript_dates(path):
    """(started, last_active) as 'YYYY-MM-DD HH:MM' strings: first timestamp in the file, and its mtime."""
    started = None
    try:
        with open(path, encoding="utf-8", errors="replace") as f:
            for i, line in enumerate(f):
                m = re.search(r'"timestamp"\s*:\s*"(\d{4}-\d\d-\d\dT\d\d:\d\d)', line)
                if m:
                    started = m.group(1).replace("T", " ") + " UTC"
                    break
                if i > 200:
                    break
        last = dt.datetime.fromtimestamp(Path(path).stat().st_mtime, dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    except OSError:
        return "unknown", "unknown"
    return started or "unknown", last


def run_saver(cfg, job, text_path, sid, prompt=None):
    claude = shutil.which("claude")
    if not claude:
        log("worker", "autosave skipped: claude is not on PATH")
        return False
    if prompt is None:
        started, last = transcript_dates(job.get("transcript") or "")
        prompt = SAVER_PROMPT.format(text=text_path, sid=job.get("session_id"), origin=job.get("origin"),
                                     cwd=job.get("cwd") or "unknown", started=started, last=last,
                                     today=dt.date.today().isoformat())
    env = dict(os.environ, CENTRALBRAIN_SAVER="1")
    with open(WORK / f"{sid}.out.txt", "w", encoding="utf-8") as out:
        try:
            p = subprocess.run([claude, "-p", "--model", str(cfg.get("model", "sonnet")),
                                "--permission-mode", "acceptEdits", "--allowedTools", SAVER_TOOLS,
                                "--add-dir", str(WORK)],
                               input=prompt, text=True, encoding="utf-8", errors="replace",
                               cwd=cfg["vault"], env=env, stdout=out, stderr=out, timeout=1800)
            log("worker", f"saver for {sid} exited {p.returncode}")
            return p.returncode == 0
        except (OSError, subprocess.TimeoutExpired) as e:
            log("worker", f"saver for {sid} failed: {e}")
            return False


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


# ---- import chat exports ---------------------------------------------------------------------
# Same patterns as the vault's .tools/check_vault.py, so imported chats pass its SECRET check.
SECRET_RES = [re.compile(p) for p in (
    r'\b(gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,})',
    r'\bsk-(ant-)?[A-Za-z0-9_\-]{20,}',
    r'\bAKIA[0-9A-Z]{16}\b',
    r'\bxox[abposr]-[A-Za-z0-9-]{10,}',
    r'\bAIza[0-9A-Za-z_\-]{30,}',
    r'\b(sk|rk|pk)_(live|test)_[A-Za-z0-9]{16,}',
    r'\beyJ[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}',
    r'\b[a-z+]+://[^\s:/@]+:[^\s@/]{3,}@',
    r'-----BEGIN [A-Z ]*PRIVATE KEY-----',
    r'(?i)\b(password|passwd|pwd|secret|api[_-]?key|auth[_-]?token)\b\s*[:=]\s*["\']?[A-Za-z0-9!@#$%^&*_\-+=/]{8,}',
    r'(?i)mcp_token=[A-Za-z0-9]+',
    r'\bre_[A-Za-z0-9]{20,}',
    r'(?i)\bvercel[_-]?token\b\s*[:=]\s*\S{10,}',
    r'(?i)(secret|token|key)[^\n]{0,20}\b[0-9a-f]{32,}\b',
)]
EMAIL_RE = re.compile(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b')
KEEP_EMAIL_DOMAINS = ("@onvlo.com",)


def redact(text):
    for _ in range(3):
        before = text
        for r in SECRET_RES:
            text = r.sub("[REDACTED secret]", text)
        if text == before:
            break
    return EMAIL_RE.sub(lambda m: m.group(0) if m.group(0).lower().endswith(KEEP_EMAIL_DOMAINS) else "[email]", text)


def safe_title(s):
    s = re.sub(r'[\x00-\x1f<>:"/\\|?*#^\[\]]', " ", str(s or "")).strip()
    s = re.sub(r"\s+", " ", s)[:80].rstrip(" .")
    return s or "Untitled chat"


def _day(value):
    """ISO string or epoch seconds -> datetime (UTC) or None."""
    if value in (None, ""):
        return None
    try:
        if isinstance(value, (int, float)):
            return dt.datetime.fromtimestamp(float(value), dt.timezone.utc)
        return dt.datetime.fromisoformat(str(value).replace("Z", "+00:00")).astimezone(dt.timezone.utc)
    except (ValueError, OverflowError, OSError):
        return None


def _claude_ai_chat(c):
    msgs = []
    for m in c.get("chat_messages") or []:
        texts = []
        for part in m.get("content") or []:
            if isinstance(part, dict) and part.get("type") == "text" and part.get("text"):
                texts.append(part["text"])
        if not texts and m.get("text"):
            texts.append(m["text"])
        for a in m.get("attachments") or []:
            if isinstance(a, dict):
                body = (a.get("extracted_content") or "")[:1500]
                texts.append(f"[attachment: {a.get('file_name') or 'file'}]" + (f"\n{body}" if body else ""))
        for fl in m.get("files") or []:
            if isinstance(fl, dict) and fl.get("file_name"):
                texts.append(f"[file: {fl['file_name']}]")
        text = "\n".join(t for t in texts if t).strip()
        if text:
            msgs.append(("USER" if m.get("sender") == "human" else "ASSISTANT", text))
    return {"source": "claude_ai", "id": str(c.get("uuid") or ""), "title": c.get("name") or "",
            "created": _day(c.get("created_at")), "updated": _day(c.get("updated_at")), "messages": msgs}


def _chatgpt_chat(c):
    mapping = c.get("mapping") or {}
    node, chain = c.get("current_node"), []
    while node and node in mapping and len(chain) < 100000:
        chain.append(mapping[node])
        node = mapping[node].get("parent")
    msgs = []
    for n in reversed(chain):
        m = n.get("message") or {}
        role = (m.get("author") or {}).get("role")
        meta = m.get("metadata") or {}
        if role not in ("user", "assistant") or meta.get("is_visually_hidden_from_conversation"):
            continue
        content = m.get("content") or {}
        if content.get("content_type") not in ("text", "multimodal_text"):
            continue
        texts = [p if isinstance(p, str) else "[image]" for p in content.get("parts") or []]
        text = "\n".join(t for t in texts if t).strip()
        if text:
            msgs.append(("USER" if role == "user" else "ASSISTANT", text))
    return {"source": "chatgpt", "id": str(c.get("conversation_id") or c.get("id") or ""), "title": c.get("title") or "",
            "created": _day(c.get("create_time")), "updated": _day(c.get("update_time")), "messages": msgs}


def load_export(path):
    """Every conversation in a claude.ai or ChatGPT export, normalised."""
    import zipfile
    p = Path(path).expanduser()
    blobs = []
    name_ok = re.compile(r"(^|/)conversations(-\d+)?\.json$")
    if p.is_dir():
        blobs = [f.read_bytes() for f in sorted(p.rglob("*.json")) if name_ok.search(f.as_posix())]
    elif p.suffix.lower() == ".zip":
        with zipfile.ZipFile(p) as z:
            blobs = [z.read(n) for n in sorted(z.namelist()) if name_ok.search(n)]
    elif p.is_file():
        blobs = [p.read_bytes()]
    chats = []
    for b in blobs:
        data = json.loads(b.decode("utf-8-sig"))
        for c in data if isinstance(data, list) else []:
            if isinstance(c, dict) and "chat_messages" in c:
                chats.append(_claude_ai_chat(c))
            elif isinstance(c, dict) and "mapping" in c:
                chats.append(_chatgpt_chat(c))
    return chats


def raw_chat_index(chats_dir):
    """source_id -> file for imported chats already in 05 Raw/chats."""
    idx = {}
    for f in chats_dir.rglob("*.md"):
        try:
            head = f.read_text(encoding="utf-8", errors="replace")[:1500]
        except OSError:
            continue
        m = re.search(r"(?m)^source_id:\s*(\S+)", head)
        if m:
            idx[m.group(1)] = f
    return idx


def cmd_import_chats(argv):
    import argparse
    ap = argparse.ArgumentParser(prog="brain_hook.py import-chats",
                                 description="Put a claude.ai or ChatGPT export into 05 Raw/chats, one file per chat.")
    ap.add_argument("export", help="the export .zip, its unzipped folder, or conversations.json")
    ap.add_argument("--days", type=int, default=90, help="only chats active in the last N days (0 = all; default 90)")
    ap.add_argument("--vault", default=None)
    a = ap.parse_args(argv)
    vault = Path(a.vault or load_config()["vault"]).expanduser()
    if not (vault / "AGENTS.md").exists():
        raise SystemExit(f"No vault at {vault} (no AGENTS.md). Pass --vault.")
    chats = load_export(a.export)
    if not chats:
        raise SystemExit("No conversations found. Point this at the export .zip, or at conversations.json inside it.")
    cutoff = dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=a.days) if a.days > 0 else None
    out_root = vault / "05 Raw" / "chats"
    idx = raw_chat_index(out_root) if out_root.is_dir() else {}
    wrote = old = empty = had = 0
    for c in chats:
        when = c["updated"] or c["created"]
        if cutoff and (when is None or when < cutoff):
            old += 1
            continue
        if not any(r == "USER" for r, _ in c["messages"]):
            empty += 1
            continue
        sid = f"{c['source']}-{c['id']}"
        if sid in idx:
            had += 1
            continue
        start = c["created"] or when
        title = safe_title(c["title"])
        folder = out_root / c["source"]
        folder.mkdir(parents=True, exist_ok=True)
        base = f"{start:%Y-%m-%d} {title}"
        f, n = folder / f"{base}.md", 2
        while f.exists():
            f, n = folder / f"{base} ({n}).md", n + 1
        body = []
        for role, text in c["messages"]:
            if len(text) > 20000:
                text = text[:20000] + " [...]"
            body.append(f"{role}: {redact(text)}\n")
        f.write_text("\n".join([
            "---",
            f"source: {c['source']}",
            f"source_id: {sid}",
            f"title: {json.dumps(redact(c['title'] or title), ensure_ascii=False)}",
            f"created: {start:%Y-%m-%d %H:%M} UTC",
            f"updated: {when:%Y-%m-%d %H:%M} UTC",
            f"messages: {len(c['messages'])}",
            "---",
            "",
        ]) + "\n".join(body), encoding="utf-8", newline="\n")
        idx[sid] = f
        wrote += 1
    print(f"{len(chats)} conversations in the export: {wrote} added to {out_root}, {had} were already there, "
          f"{old} older than {a.days} days, {empty} empty.")
    if wrote:
        print("Next: run the backfill to file them into the brain (see 60 Guides/Import more chats).")


# ---- backfill past sessions --------------------------------------------------------------------
UUID_RE = re.compile(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}")
DONE = HERE / "backfill-done.txt"


def _first_cwd(path):
    try:
        with open(path, encoding="utf-8", errors="replace") as f:
            for i, line in enumerate(f):
                if '"cwd"' in line:
                    try:
                        o = json.loads(line)
                    except ValueError:
                        continue
                    cwd = o.get("cwd") or (o.get("payload") or {}).get("cwd")
                    if cwd:
                        return str(cwd)
                if i > 200:
                    break
    except OSError:
        pass
    return ""


def backfill_candidates(cfg, days):
    now = time.time()
    oldest, newest = now - days * 86400, now - 1800  # skip anything touched in the last 30 min
    items = []
    projects = Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude") / "projects"
    if projects.is_dir():
        for f in projects.glob("*/*.jsonl"):
            mt = f.stat().st_mtime
            if oldest <= mt <= newest:
                items.append({"session_id": f.stem, "transcript": str(f), "origin": "claude_code", "mtime": mt})
    codex = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex")
    for sub in ("sessions", "archived_sessions"):
        if (codex / sub).is_dir():
            for f in (codex / sub).rglob("rollout-*.jsonl"):
                mt = f.stat().st_mtime
                if oldest <= mt <= newest:
                    m = UUID_RE.search(f.name)
                    items.append({"session_id": "codex-" + (m.group(0) if m else f.stem), "transcript": str(f),
                                  "origin": "codex", "mtime": mt})
    chats = Path(cfg["vault"]) / "05 Raw" / "chats"
    if chats.is_dir():
        for sid, f in raw_chat_index(chats).items():
            head = f.read_text(encoding="utf-8", errors="replace")[:1500]
            src = re.search(r"(?m)^source:\s*(\S+)", head)
            upd = re.search(r"(?m)^updated:\s*(\d{4}-\d\d-\d\d)", head)
            mt = time.mktime(time.strptime(upd.group(1), "%Y-%m-%d")) if upd else f.stat().st_mtime
            items.append({"session_id": sid, "raw": str(f), "origin": src.group(1) if src else "other", "mtime": mt})
    return sorted(items, key=lambda x: x["mtime"])


def _saved_text(vault):
    parts = []
    for d in ("30 Sessions",):
        for f in (Path(vault) / d).rglob("*.md"):
            try:
                parts.append(f.read_text(encoding="utf-8", errors="replace"))
            except OSError:
                pass
    try:
        parts.append((Path(vault) / "70 Maps" / "Log.md").read_text(encoding="utf-8", errors="replace"))
    except OSError:
        pass
    return "\n".join(parts)


def _raw_text(raw, out_path, max_total=150000):
    t = Path(raw).read_text(encoding="utf-8", errors="replace")
    t = re.sub(r"(?s)^---\n.*?\n---\n", "", t, count=1)
    if len(t) > max_total:
        t = t[:30000] + "\n[... middle of the conversation cut ...]\n\n" + t[-(max_total - 30000):]
    Path(out_path).write_text(t, encoding="utf-8")
    return len(re.findall(r"(?m)^USER: ", t))


def cmd_backfill(argv):
    import argparse
    ap = argparse.ArgumentParser(prog="brain_hook.py backfill", description="Save past chats into the brain.")
    ap.add_argument("--days", type=int, default=90, help="Claude Code and Codex sessions from the last N days (default 90)")
    ap.add_argument("--max", type=int, default=0, help="save at most N chats this run (0 = all)")
    ap.add_argument("--list", action="store_true", help="only list what would be saved")
    ap.add_argument("--yes", action="store_true", help="don't ask before starting")
    a = ap.parse_args(argv)
    try:
        sys.stdout.reconfigure(errors="replace")
    except (AttributeError, ValueError):
        pass
    cfg = load_config()
    vault = cfg["vault"]
    if not (Path(vault) / "AGENTS.md").exists():
        raise SystemExit(f"No vault at {vault}. Run the agent-skills installer with the central brain option first.")
    if not shutil.which("claude"):
        raise SystemExit("Claude Code (claude) isn't on PATH; the backfill needs it to write the notes.")
    WORK.mkdir(parents=True, exist_ok=True)
    git(vault, "pull", "--no-rebase", "-q", timeout=90)
    done = set(DONE.read_text(encoding="utf-8").split()) if DONE.exists() else set()
    saved = _saved_text(vault)
    min_p = int(cfg.get("min_prompts", 3))
    todo, counts = [], {"saved": 0, "short": 0, "saver": 0}
    print("Scanning past chats...")
    for it in backfill_candidates(cfg, a.days):
        sid = it["session_id"]
        if sid in done:
            continue
        name = Path(it["raw"]).stem if it.get("raw") else ""
        if sid in saved or (name and f"ingest | {name}" in saved):
            counts["saved"] += 1
            continue
        txt = WORK / f"bf-{safe_id(sid)}.txt"
        n = _raw_text(it["raw"], txt) if it.get("raw") else convert(it["transcript"], txt)
        head = txt.read_text(encoding="utf-8", errors="replace")[:400]
        if SAVER_MARK in head or head.startswith("USER: You are filing an imported chat"):
            counts["saver"] += 1
            txt.unlink(missing_ok=True)
            continue
        if n < (1 if it.get("raw") else min_p):  # imported chats count even with one question
            counts["short"] += 1
            txt.unlink(missing_ok=True)
            continue
        first = head.split("\n\n", 1)[0]
        first = re.sub(r"\s+", " ", first[6:] if first.startswith("USER: ") else first)[:70]
        todo.append({**it, "text": str(txt), "first": first})
    print(f"Found {len(todo)} chats to save. Skipped: {counts['saved']} already in the brain, "
          f"{counts['short']} too short (Claude Code or Codex sessions with fewer than {min_p} prompts), "
          f"{counts['saver']} auto-save runs.")
    if a.max and len(todo) > a.max:
        print(f"This run saves the oldest {a.max}; run it again for the rest.")
        todo = todo[:a.max]
    for i, it in enumerate(todo, 1):
        day = dt.datetime.fromtimestamp(it["mtime"]).strftime("%Y-%m-%d")
        print(f"  {i:>3}. {day}  {it['origin']:<11} {it['first']}")
    if a.list or not todo:
        for it in todo:
            Path(it["text"]).unlink(missing_ok=True)
        return
    if not a.yes:
        print(f"\nEach chat is one short Claude run ({cfg.get('model', 'sonnet')}) on your Claude plan, about 1-3 minutes each.")
        if input("Start? [y/N] ").strip().lower() not in ("y", "yes"):
            return
    today = dt.date.today().isoformat()
    for i, it in enumerate(todo, 1):
        sid, sfx = it["session_id"], safe_id(it["session_id"])
        print(f"[{i}/{len(todo)}] {it['first']}", flush=True)
        git(vault, "pull", "--no-rebase", "-q", timeout=90)
        if it.get("raw"):
            head = Path(it["raw"]).read_text(encoding="utf-8", errors="replace")[:1500]
            cr = re.search(r"(?m)^created:\s*(.+)$", head)
            up = re.search(r"(?m)^updated:\s*(.+)$", head)
            rel = Path(it["raw"]).relative_to(vault).as_posix()
            prompt = RAW_PROMPT.format(raw=rel, origin=it["origin"], text=it["text"], sid=sid, today=today,
                                       started=cr.group(1).strip() if cr else "unknown",
                                       last=up.group(1).strip() if up else "unknown", name=Path(it["raw"]).name)
            ok = run_saver(cfg, {"session_id": sid}, it["text"], sfx, prompt)
        else:
            job = {"session_id": sid, "transcript": it["transcript"], "origin": it["origin"],
                   "cwd": _first_cwd(it["transcript"])}
            ok = run_saver(cfg, job, it["text"], sfx)
        sync_vault(vault, f"brain: backfill {sfx}")
        Path(it["text"]).unlink(missing_ok=True)
        if ok:
            done.add(sid)
            with open(DONE, "a", encoding="utf-8") as f:
                f.write(sid + "\n")
        else:
            print(f"      didn't finish; it's retried next run. Details: {WORK / (sfx + '.out.txt')}")
    print("Done. Open Obsidian (or Git: Pull) to see the new notes in 30 Sessions.")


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
    if cmd == "import-chats":
        return cmd_import_chats(sys.argv[2:])
    if cmd == "backfill":
        if os.environ.get("CENTRALBRAIN_SAVER") == "1":
            return
        return cmd_backfill(sys.argv[2:])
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
