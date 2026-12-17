#!/usr/bin/env python3
"""Export Claude Code conversations to Markdown: conversation/<date>_<time>_<title>.md.

Reads ~/.claude/projects/*/*.jsonl. By default exports only the CURRENT session
(CLAUDE_SESSION_ID env var, else the most recently written session of this repo).
Re-running is safe: files are keyed by session id.
Usage: export_conversations.py [--session ID] [--all-sessions] [--all] [--out DIR] [--since YYYY-MM-DD]
"""
import argparse, json, os, re, sys
from datetime import datetime
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[3]

CLAUDE_PROJECTS = Path.home() / ".claude" / "projects"
REMINDER = re.compile(r"<(system-reminder|ide_[a-z_]+|command-[a-z]+|local-command-[a-z]+)>.*?</\1>", re.S)
MAX_TOOL_CHARS = 200


def text_of(content, role):
    if isinstance(content, str):
        return content
    parts = []
    for b in content or []:
        if not isinstance(b, dict):
            continue
        t = b.get("type")
        if t == "text":
            parts.append(b.get("text", ""))
        elif t == "tool_use" and role == "assistant":
            arg = json.dumps(b.get("input", {}), ensure_ascii=False)
            parts.append(f"> _tool:_ `{b.get('name')}` {arg[:MAX_TOOL_CHARS]}")
    return "\n\n".join(p for p in parts if p)


def parse(path):
    title, msgs, first_ts, cwd = None, [], None, None
    for line in path.open(encoding="utf-8", errors="replace"):
        try:
            d = json.loads(line)
        except ValueError:
            continue
        if d.get("type") == "ai-title":
            title = d.get("aiTitle") or title
        elif d.get("type") == "custom-title":
            title = d.get("customTitle") or title
        if d.get("type") in ("user", "assistant") and not d.get("isSidechain"):
            role = d["type"]
            txt = text_of(d.get("message", {}).get("content"), role)
            if role == "user":
                txt = REMINDER.sub("", txt).strip()
            if not txt.strip():
                continue
            ts = d.get("timestamp")
            first_ts = first_ts or ts
            cwd = cwd or d.get("cwd")
            msgs.append((role, ts, txt.strip()))
    if not title and msgs:
        title = next((m[2] for m in msgs if m[0] == "user"), "untitled").splitlines()[0][:60]
    return title or "untitled", first_ts, cwd, msgs


def under_repo(cwd):
    if not cwd:
        return False
    try:
        Path(cwd).resolve().relative_to(REPO_ROOT)
        return True
    except ValueError:
        return False


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:60] or "untitled"


def local(ts):
    return datetime.fromisoformat(ts.replace("Z", "+00:00")).astimezone()


def current_session_file(files):
    """The session being run: env var if set, else the most recently written repo session."""
    sid = os.environ.get("CLAUDE_SESSION_ID") or os.environ.get("CLAUDE_CODE_SESSION_ID")
    if sid:
        return next((f for f in files if f.stem == sid), None)
    return max(files, key=lambda f: f.stat().st_mtime, default=None)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="conversation")
    ap.add_argument("--session", help="export this session id only")
    ap.add_argument("--all-sessions", action="store_true", help="export every session of this repo")
    ap.add_argument("--project", help="only project folders containing this text")
    ap.add_argument("--all", action="store_true", help="export sessions from every folder on the machine")
    ap.add_argument("--since", help="only sessions starting on/after YYYY-MM-DD")
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)

    files = sorted(CLAUDE_PROJECTS.glob("*/*.jsonl"))
    if a.session:
        files = [f for f in files if f.stem == a.session]
    elif not a.all and not a.all_sessions:
        # default: only the current session, found among this repo's sessions
        repo_files = []
        for f in files:
            if a.project and a.project.lower() not in f.parent.name.lower():
                continue
            _, _, cwd, msgs = parse(f)
            if msgs and under_repo(cwd):
                repo_files.append(f)
        cur = current_session_file(repo_files)
        files = [cur] if cur else []

    n = skipped = 0
    for f in files:
        if a.project and a.project.lower() not in f.parent.name.lower():
            continue
        title, ts, cwd, msgs = parse(f)
        if not msgs or not ts:
            skipped += 1
            continue
        if not a.all and not under_repo(cwd):
            continue
        start = local(ts)
        if a.since and start.date().isoformat() < a.since:
            continue
        sid = f.stem[:8]
        name = f"{start:%Y-%m-%d_%H-%M}_{slug(title)}_{sid}.md"
        for old in out.glob(f"*_{sid}.md"):  # title may have changed since last export
            if old.name != name:
                old.unlink()
        lines = [f"# {title}", "", f"- Date: {start:%Y-%m-%d %H:%M %Z}", f"- Session: {f.stem}",
                 f"- Folder: {cwd}", f"- Messages: {len(msgs)}", "", "---", ""]
        for role, mts, txt in msgs:
            who = "User" if role == "user" else "Claude"
            at = f" ({local(mts):%H:%M})" if mts else ""
            lines += [f"## {who}{at}", "", txt, ""]
        (out / name).write_text("\n".join(lines), encoding="utf-8")
        n += 1
    print(f"Exported {n} conversations to {out.resolve()} (skipped {skipped} empty)")


if __name__ == "__main__":
    sys.exit(main())
