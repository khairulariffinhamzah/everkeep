#!/usr/bin/env python3
"""Update an Everkeep memory folder to the latest template, keeping everything personal.

  python update.py --memory <memory root>                   dry run: report only, writes nothing
  python update.py --memory <memory root> --apply           apply the clean merges
  python update.py ... --template <git path or URL>         template to update from (default: GitHub)
  python update.py ... --json                               machine-readable report
  python update.py ... --force                              also touch files with uncommitted changes
  python update.py ... --apply --resolved <file> ...        conflicts you resolved by hand: accept them

Personal paths (core/, diary/, plans/, projects/ except projects/_template.md, and any
file the template doesn't have) are never written or deleted. Every other template file
is merged three-way (your file, the template version you started from, the latest
template) with `git merge-file`. Real conflicts are never written into the memory: the
file is left as it is and a copy with conflict markers is saved in a report folder.
Nothing is committed and no remote is touched. Run it from a fresh template clone.
"""
import argparse
import datetime
import difflib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

TEMPLATE_URL = "https://github.com/khairulariffinhamzah/everkeep.git"
HERE = os.path.dirname(os.path.abspath(__file__))
PLACEHOLDERS = ("AI_NAME", "USER_NAME", "RELATIONSHIP_STYLE", "SETUP_DATE", "AI_NAME_LOWER")
SETUP_LINE = re.compile(r"^﻿?SETUP (DONE|SELESAI):?\s*(\d{4}-\d{2}-\d{2})?(.*)$")
RECORD = re.compile(r"template ([0-9a-f]{7,40})(, updated \d{4}-\d{2}-\d{2})?")
# Built from pieces so the string survives anyone filling placeholders in this file.
AI_NAME_TOKEN = "{" + "{AI_NAME}" + "}"
MARKER_LINE = re.compile(r"^(<{7,}|>{7,}) ", re.M)


def git(args, cwd=None, check=True):
    r = subprocess.run(["git"] + args, cwd=cwd, capture_output=True)
    if check and r.returncode != 0:
        sys.exit(f"STOP: git {' '.join(args)} failed:\n{r.stderr.decode('utf-8', 'replace')}")
    return r


def is_personal(path):
    top = path.split("/")[0]
    return top in ("core", "diary", "plans") or (top == "projects" and path != "projects/_template.md")


def is_template_dev(path):
    """Template-development files: not part of a memory, never added or merged."""
    return path.split("/")[0] in (".github", "_dev")


def fillable(path):
    """Files SETUP.md fills placeholders in (Step 2): .md and .json, except connectors/."""
    return path.endswith((".md", ".json")) and not path.startswith("connectors/")


def is_inside(child, parent):
    """True if child is parent or inside it. False for different drives / UNC roots."""
    c = os.path.normcase(os.path.realpath(child))
    p = os.path.normcase(os.path.realpath(parent))
    try:
        return os.path.commonpath([c, p]) == p
    except ValueError:
        return False


def read_bytes(path):
    with open(path, "rb") as f:
        return f.read()


def decode(data):
    """Bytes -> (LF text, eol, bom). eol is the majority line ending."""
    bom = data.startswith(b"\xef\xbb\xbf")
    text = data[3:].decode("utf-8") if bom else data.decode("utf-8")
    crlf = text.count("\r\n")
    lf = text.count("\n") - crlf
    return text.replace("\r\n", "\n"), ("\r\n" if crlf > lf else "\n"), bom


def encode(text, eol, bom):
    if eol == "\r\n":
        text = text.replace("\n", "\r\n")
    return (b"\xef\xbb\xbf" if bom else b"") + text.encode("utf-8")


def distance(a, b):
    a, b = a.splitlines(), b.splitlines()
    ops = difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes()
    return sum((i2 - i1) + (j2 - j1) for tag, i1, i2, j1, j2 in ops if tag != "equal")


def fill(text, values):
    for key, val in values.items():
        if val:
            text = text.replace("{{%s}}" % key, val)
    return text


class Template:
    def __init__(self, repo):
        self.repo = repo
        self.cache = {}
        self.head = git(["rev-parse", "HEAD"], repo).stdout.decode().strip()
        self.order = git(["rev-list", "HEAD"], repo).stdout.decode().split()
        self.batch = subprocess.Popen(["git", "cat-file", "--batch"], cwd=repo,
                                      stdin=subprocess.PIPE, stdout=subprocess.PIPE)

    def close(self):
        self.batch.stdin.close()
        self.batch.wait()

    def files(self, rev="HEAD"):
        out = git(["ls-tree", "-r", "-z", "--name-only", rev], self.repo).stdout.decode("utf-8")
        return [p for p in out.split("\0") if p]

    def show(self, rev, path):
        key = (rev, path)
        if key not in self.cache:
            self.batch.stdin.write(f"{rev}:{path}\n".encode("utf-8"))
            self.batch.stdin.flush()
            header = self.batch.stdout.readline().decode("utf-8").split()
            if len(header) == 3 and header[1] == "blob":
                data = self.batch.stdout.read(int(header[2]))
                self.batch.stdout.read(1)
                try:
                    self.cache[key] = data.decode("utf-8").replace("\r\n", "\n")
                except UnicodeDecodeError:
                    self.cache[key] = None
            else:
                if len(header) == 3:
                    self.batch.stdout.read(int(header[2]) + 1)
                self.cache[key] = None
        return self.cache[key]

    def commits_for(self, path):
        out = git(["log", "--format=%H", "HEAD", "--", path], self.repo).stdout.decode()
        return out.split()

    def resolve(self, sha):
        r = git(["rev-parse", "--verify", "--quiet", sha + "^{commit}"], self.repo, check=False)
        return r.stdout.decode().strip() if r.returncode == 0 else None

    def is_ancestor(self, a, b):
        return git(["merge-base", "--is-ancestor", a, b], self.repo, check=False).returncode == 0


def find_memory(arg):
    if arg:
        return os.path.abspath(arg)
    for cand in (os.path.dirname(os.path.dirname(HERE)), os.getcwd()):
        p = os.path.join(cand, "EVERKEEP.md")
        if os.path.exists(p) and AI_NAME_TOKEN not in open(p, encoding="utf-8").readline():
            return os.path.abspath(cand)
    sys.exit("STOP: memory root not found. Pass --memory <folder that contains EVERKEEP.md>.")


def get_template(arg, memory, temps):
    if not arg:
        root = os.path.dirname(os.path.dirname(HERE))
        p = os.path.join(root, "EVERKEEP.md")
        inside = git(["rev-parse", "--is-inside-work-tree"], root, check=False).returncode == 0
        if inside and os.path.exists(p) and AI_NAME_TOKEN in open(p, encoding="utf-8").readline():
            arg = root
        else:
            arg = TEMPLATE_URL
    if os.path.isdir(arg):
        return os.path.abspath(arg)
    tmp = tempfile.mkdtemp(prefix="everkeep-template-")
    temps.append(tmp)
    if is_inside(tmp, memory):
        sys.exit("STOP: the temp folder is inside the memory root.")
    git(["clone", "--quiet", arg, tmp])
    return tmp


def read_values(memory):
    values = dict.fromkeys(PLACEHOLDERS, "")
    with open(os.path.join(memory, "EVERKEEP.md"), encoding="utf-8") as f:
        text = f.read().replace("\r\n", "\n")
    m = re.search(r"^# EVERKEEP: (.+)$", text, re.M)
    if not m or "{{" in m.group(1):
        sys.exit("STOP: EVERKEEP.md has no '# EVERKEEP: <name>' title. Is this memory set up?")
    values["AI_NAME"] = m.group(1).strip()
    values["AI_NAME_LOWER"] = values["AI_NAME"].lower().replace(" ", "-")
    m = re.search(r"^- \*\*(?:User|Pengguna):\*\* (.+)$", text, re.M)
    values["USER_NAME"] = m.group(1).strip() if m else ""
    m = re.search(r"^- \*\*(?:Set up|Dipasang):\*\* (.+)$", text, re.M)
    values["SETUP_DATE"] = m.group(1).strip() if m else ""
    ident = os.path.join(memory, "core", "identity.md")
    if os.path.exists(ident):
        with open(ident, encoding="utf-8") as f:
            m = re.search(r"^- \*\*(?:Role|Peranan):\*\* (.+)$", f.read(), re.M)
        values["RELATIONSHIP_STYLE"] = m.group(1).strip() if m else ""
    return values


def split_setup_line(text):
    """Return (setup line or None, rest of SETUP.md, gap). gap is the line break(s) between
    the setup line and the rest, so writing line + gap + rest keeps the file's layout."""
    lines = text.split("\n")
    for i, line in enumerate(lines):
        if not line.strip():
            continue
        if SETUP_LINE.match(line):
            rest = lines[i + 1:]
            blank = 0
            while rest and not rest[0].strip():
                rest.pop(0)
                blank += 1
            return line, "\n".join(rest), "\n" * (1 + blank)
        break
    return None, text, "\n\n"


def new_setup_line(old, short, today, values):
    m = SETUP_LINE.match(old or "")
    date = (m and m.group(2)) or (re.match(r"\d{4}-\d{2}-\d{2}", values["SETUP_DATE"]) or [""])[0]
    rest = (m.group(3) if m else "").strip()
    notes = rest[1:-1] if rest.startswith("(") and rest.endswith(")") else rest
    notes = "; ".join(p.strip() for p in RECORD.sub("", notes).split(";") if p.strip(" ,"))
    record = f"template {short}, updated {today}"
    return f"SETUP DONE: {date} ({notes + '; ' if notes else ''}{record})"


def merge(ours, base, theirs, labels, fill_gaps, union=True):
    """Three-way merge. Returns (text, real_conflicts, notes).
    - Both sides only added lines at the same place (base part empty): keep both, the
      memory's lines first (typical: a local and a template Level History entry).
    - fill_gaps (no template record): hunks where the memory side is empty take the
      template side, because an old memory may simply lack older template content. With a
      record, an empty memory side means the user deleted those lines: a real conflict."""
    size = 7
    while any(re.search(r"^[<=>|]{%d}" % size, t, re.M) for t in (ours, base, theirs)):
        size += 4
    tmp = tempfile.mkdtemp(prefix="everkeep-merge-")
    try:
        paths = []
        for name, text in (("ours", ours), ("base", base), ("theirs", theirs)):
            p = os.path.join(tmp, name)
            with open(p, "w", encoding="utf-8", newline="\n") as f:
                f.write(text)
            paths.append(p)
        r = git(["merge-file", "-p", "--diff3", f"--marker-size={size}",
                 "-L", labels[0], "-L", labels[1], "-L", labels[2]] + paths, check=False)
        if r.returncode < 0 or r.returncode > 127:
            sys.exit("STOP: git merge-file failed: " + r.stderr.decode("utf-8", "replace"))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    out, real, section, buf, notes = [], 0, None, {}, set()
    start, mid, sep, end = "<" * size, "|" * size, "=" * size, ">" * size
    for line in r.stdout.decode("utf-8").split("\n"):
        if section is None and line.startswith(start + " "):
            section, buf = "ours", {"ours": [], "base": [], "theirs": [], "head": line}
        elif section == "ours" and line.startswith(mid):
            section, buf["mid"] = "base", line
        elif section == "base" and line == sep:
            section = "theirs"
        elif section == "theirs" and line.startswith(end + " "):
            ours_empty = not "".join(buf["ours"]).strip()
            base_empty = not "".join(buf["base"]).strip()
            if union and base_empty and not ours_empty:
                out.extend(buf["ours"] + buf["theirs"])
                notes.add("both sides added lines at the same place: kept both, yours first")
            elif ours_empty and (fill_gaps or base_empty):
                out.extend(buf["theirs"])
                if not base_empty:
                    notes.add("took the template side where your file lacked template lines")
            else:
                real += 1
                out.extend([buf["head"]] + buf["ours"] + [buf["mid"]] + buf["base"] + [sep]
                           + buf["theirs"] + [line])
            section = None
        elif section:
            buf[section].append(line)
        else:
            out.append(line)
    return "\n".join(out), real, sorted(notes)


def dirty_files(memory):
    """Paths (relative to the memory root) with uncommitted changes, or None if not a git repo."""
    if git(["rev-parse", "--is-inside-work-tree"], memory, check=False).returncode != 0:
        return None
    prefix = git(["rev-parse", "--show-prefix"], memory).stdout.decode("utf-8").strip()
    out = git(["status", "--porcelain=v1", "-z", "--untracked-files=all"], memory).stdout.decode("utf-8")
    dirty, items = set(), out.split("\0")
    i = 0
    while i < len(items):
        item = items[i]
        if item:
            path = item[3:]
            if item[0] in "RC":
                i += 1
            if path.startswith(prefix):
                dirty.add(path[len(prefix):])
        i += 1
    return dirty


def untracked_existing(memory, paths):
    """Existing files among paths that git can't restore (not tracked, or ignored, or the
    memory is no git repo). They get a backup copy before they are changed."""
    existing = [p for p in paths if os.path.exists(os.path.join(memory, *p.split("/")))]
    if not existing:
        return []
    if git(["rev-parse", "--is-inside-work-tree"], memory, check=False).returncode != 0:
        return existing
    r = git(["ls-files", "-z", "--"] + existing, memory, check=False)
    tracked = set(p for p in r.stdout.decode("utf-8").split("\0") if p) if r.returncode == 0 else set()
    return [p for p in existing if p not in tracked]


def rel_path(memory, arg):
    """A --resolved argument as a path relative to the memory root, with forward slashes."""
    rel = arg
    if os.path.isabs(arg):
        rel = os.path.relpath(os.path.abspath(arg), memory)
    rel = rel.replace("\\", "/")
    while rel.startswith("./"):
        rel = rel[2:]
    return rel


def resolve_marked(memory, results, paths):
    """--resolved: accept files the user resolved by hand. Returns rejections.
    - Still a conflict: accepted when no marker lines are left, and kept as it is.
    - No longer a conflict (the user's edit already matches the template there, so only
      the template's other, non-conflicting changes are left): accepted too; a clean merge
      of those changes is still written on top of the user's file.
    - Marker lines left: rejected, and the file is never written."""
    by_path = {e["path"]: e for e in results}
    rejected = []
    for rel in (rel_path(memory, a) for a in paths):
        e = by_path.get(rel)
        if not e or e["status"] not in ("conflict", "clean-merge", "local-only", "unchanged"):
            rejected.append(f"{rel}: not a file this update merges")
            continue
        try:
            text = decode(read_bytes(os.path.join(memory, *rel.split("/"))))[0]
        except (OSError, UnicodeDecodeError):
            rejected.append(f"{rel}: can't read it")
            continue
        if MARKER_LINE.search(text):
            rejected.append(f"{rel}: still has conflict markers")
            if e["status"] != "conflict":
                e.update(status="conflict", note="still has conflict markers; not written")
                e.pop("_new", None)
                e.pop("_diff", None)
                e["_conflict"] = text
            continue
        if e["status"] == "conflict":
            e.update(status="resolved", note="resolved by hand; kept as it is")
            e.pop("_conflict", None)
        elif e["status"] == "clean-merge":
            e["note"] = "; ".join(x for x in ("resolved by hand", e.get("note")) if x) + \
                "; the template's remaining changes are merged on top"
    return rejected


def changelog_entries(tpl, base):
    text = tpl.show("HEAD", "CHANGELOG.md") or ""
    entries, cur = [], None
    for line in text.split("\n"):
        if line.startswith("## "):
            cur = [line]
            entries.append(cur)
        elif cur is not None:
            cur.append(line)
    new = []
    for entry in entries:
        m = re.search(r"`([0-9a-f]{7,40})?\.\.([0-9a-f]{7,40})?`", entry[0])
        if base and m:
            start = m.group(1) and tpl.resolve(m.group(1))
            end = m.group(2) and tpl.resolve(m.group(2))
            if end and tpl.is_ancestor(end, base):
                continue
            if not end and start and start != base and tpl.is_ancestor(start, base):
                continue
        new.append("\n".join(entry).strip())
    return new


def plan(memory, tpl, values):
    """Work out what happens to every file. Writes nothing."""
    setup_path = os.path.join(memory, "SETUP.md")
    setup_text = decode(read_bytes(setup_path))[0] if os.path.exists(setup_path) else ""
    setup_line = split_setup_line(setup_text)[0]
    m = RECORD.search(setup_line or "")
    recorded = tpl.resolve(m.group(1)) if m else None
    head_files = tpl.files()
    results, bases = [], []

    for path in head_files:
        if is_template_dev(path):
            continue
        full = os.path.join(memory, *path.split("/"))
        entry = {"path": path, "status": "", "base": "", "variant": "", "note": ""}
        results.append(entry)
        new_raw = tpl.show("HEAD", path)
        if is_personal(path):
            entry["status"] = "personal"
            continue
        if new_raw is None:
            entry.update(status="skipped", note="binary file")
            continue
        fill_ok = fillable(path)
        if not os.path.exists(full):
            entry.update(status="added", variant="filled" if fill_ok else "raw")
            entry["_new"] = (fill(new_raw, values) if fill_ok else new_raw, "\n", False)
            continue
        try:
            user, eol, bom = decode(read_bytes(full))
        except UnicodeDecodeError:
            entry.update(status="skipped", note="not UTF-8 text")
            continue
        if path == "SETUP.md":
            user = split_setup_line(user)[1]
        variants = [("raw", lambda t: t)]
        if fill_ok:
            variants.insert(0, ("filled", lambda t: fill(t, values)))
        candidates = [recorded] if recorded else tpl.commits_for(path)
        ranked = []
        for rev in candidates:
            text = tpl.show(rev, path)
            if text is None:
                continue
            for name, fn in variants:
                b = fn(text)
                if path == "SETUP.md":
                    b = split_setup_line(b)[1]
                pos = tpl.order.index(rev) if rev in tpl.order else len(tpl.order)
                ranked.append((distance(user, b), pos, len(ranked), rev, name, b))
        ranked.sort()
        no_base = not ranked
        if no_base:
            ranked = [(0, 0, 0, recorded or "", variants[0][0], "")]
        _, _, _, rev, name, base = ranked[0]
        fn = dict(variants)[name]
        theirs = fn(new_raw)
        if path == "SETUP.md":
            theirs = split_setup_line(theirs)[1]
        entry.update(base=rev[:7], variant=name, _base_text=base, _theirs=theirs,
                     local_edits=user != base)
        if rev:
            bases.append(rev)
        if user == theirs:
            entry["status"] = "unchanged"
            continue
        labels = ["your memory", f"base {rev[:7] or 'none'}", f"template {tpl.head[:7]}"]
        if no_base:
            # The memory has its own file where the base template had none: never mix them.
            merged, real, notes = merge(user, "", theirs, labels, fill_gaps=False, union=False)
            real = max(real, 1)
            notes = ["your own file at a path the template now uses"]
        else:
            merged, real, notes = merge(user, base, theirs, labels, fill_gaps=not recorded)
        if real:
            entry.update(status="conflict", note="; ".join([f"{real} conflicting part(s)"] + notes))
            entry["_conflict"] = merged
        elif merged == user:
            # Nothing from the template to bring in (its change is already there, or the file
            # has only local edits). Not "unchanged": the file differs from the template.
            entry.update(status="local-only", note="keeps your edits; no template change to apply")
        else:
            entry.update(status="clean-merge", note="; ".join(
                (["keeps your edits"] if user != base else []) + notes))
            entry["_new"] = (merged, eol, bom)
            entry["_diff"] = "".join(difflib.unified_diff(
                user.splitlines(True), merged.splitlines(True),
                f"your memory/{path}", f"after update/{path}"))

    if recorded:
        global_base = recorded
    elif bases:
        global_base = min(bases, key=lambda c: tpl.order.index(c) if c in tpl.order else len(tpl.order))
    else:
        global_base = None

    # Personal files are never written: only report template changes to them.
    for entry in results:
        if entry["status"] != "personal":
            continue
        path = entry["path"]
        if not os.path.exists(os.path.join(memory, *path.split("/"))):
            # Only if it is new since the base: a file the user removed is not re-offered.
            if not global_base or tpl.show(global_base, path) is None:
                entry.update(status="personal-not-applied", note="new template file, missing in the memory")
        elif global_base and tpl.show(global_base, path) != tpl.show("HEAD", path):
            entry.update(status="personal-not-applied", note="the template version changed")

    # Files the template has deleted since the base: reported only.
    if global_base:
        deleted = git(["log", "--no-renames", "--diff-filter=D", "--name-only", "--format=",
                       f"{global_base}..HEAD"], tpl.repo).stdout.decode("utf-8").split("\n")
        for path in sorted(set(p for p in deleted if p and p not in head_files)):
            if (os.path.exists(os.path.join(memory, *path.split("/"))) and not is_personal(path)
                    and not is_template_dev(path)):
                results.append({"path": path, "status": "deleted-in-template", "base": "",
                                "variant": "", "note": "kept; delete it yourself if you don't need it"})
    return results, recorded, global_base, setup_line


def after_update(results, tpl, global_base):
    todo = []
    by_path = {e["path"]: e for e in results}
    conn = by_path.get("connectors/CONNECTOR.md")
    if conn and (conn["status"] == "added" or conn.get("_base_text") != conn.get("_theirs")):
        todo.append("connectors/CONNECTOR.md changed: refresh the connector blocks in each agent's global "
                    "instructions file (SETUP.md Step 4, 'Connect the agents'; show the diff first).")
    changed = [e["path"] for e in results if e["status"] in ("clean-merge", "added")]
    if any(p.startswith("extras/statusline/") for p in changed):
        todo.append("The status line changed: offer to reinstall it (python extras/statusline/install.py).")
    if any(p.startswith("plugins/") or p.startswith(".claude-plugin/") for p in changed):
        todo.append("The Claude Code plugin changed: offer to update it "
                    "(claude plugin marketplace update everkeep, then claude plugin update everkeep-skills@everkeep).")
    if any(e["status"] == "personal-not-applied" for e in results):
        todo.append("Some personal template files are new or changed (listed above). They were not touched: "
                    "show the user the template version and copy or merge only what they approve.")
    return todo


def apply(memory, results, tpl, setup_line, values, dirty):
    today = datetime.date.today().isoformat()
    changes = [e for e in results if e["status"] in ("clean-merge", "added")]
    blocked = any(e["status"] in ("conflict", "skipped-uncommitted") for e in results)
    setup_rel = "SETUP.md"
    record_old = RECORD.search(setup_line or "")
    want_record = not blocked and (not record_old or tpl.resolve(record_old.group(1)) != tpl.head)
    # The record only rewrites line 1 of SETUP.md, so it is safe even if SETUP.md is uncommitted.
    backup = None
    to_touch = [e["path"] for e in changes] + ([setup_rel] if want_record else [])
    # Back up every existing file git can't restore: no git repo, or a file that is not
    # tracked (for example a memory inside a parent repo that ignores it).
    unsafe = untracked_existing(memory, to_touch) if to_touch else []
    # Uncommitted edits (--force, or a file named in --resolved) can't be restored by git either.
    unsafe += [p for p in to_touch if dirty and p in dirty and p not in unsafe
               and os.path.exists(os.path.join(memory, *p.split("/")))]
    if unsafe:
        stamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
        # In the temp folder, never next to the memory: for a memory at a drive root
        # (C:/Alexis) "next to it" would be the drive root itself.
        name = re.sub(r"[^A-Za-z0-9_.-]", "_", os.path.basename(os.path.normpath(memory))) or "memory"
        backup = tempfile.mkdtemp(prefix=f"everkeep-backup-{name}-{stamp}-")
        for rel in unsafe:
            src = os.path.join(memory, *rel.split("/"))
            dst = os.path.join(backup, *rel.split("/"))
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copy2(src, dst)
    setup_full = os.path.join(memory, setup_rel)
    for e in changes:
        text, eol, bom = e["_new"]
        full = os.path.join(memory, *e["path"].split("/"))
        if e["path"] == setup_rel and setup_line:
            gap = split_setup_line(decode(read_bytes(full))[0])[2]
            text = setup_line + gap + text
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "wb") as f:
            f.write(encode(text, eol, bom))
    if want_record and os.path.exists(setup_full):
        text, eol, bom = decode(read_bytes(setup_full))
        line = new_setup_line(setup_line, tpl.head[:7], today, values)
        _, rest, gap = split_setup_line(text)
        with open(setup_full, "wb") as f:
            f.write(encode(line + gap + rest, eol, bom))
    return backup, want_record, blocked


def main():
    ap = argparse.ArgumentParser(description="Update an Everkeep memory to the latest template.")
    ap.add_argument("--memory")
    ap.add_argument("--template")
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--resolved", nargs="+", default=[], metavar="FILE",
                    help="conflicting files you resolved by hand (no markers left): accept them as they are")
    args = ap.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")  # consoles that can't show every character

    memory = find_memory(args.memory)
    if not os.path.exists(os.path.join(memory, "EVERKEEP.md")):
        sys.exit(f"STOP: {memory} has no EVERKEEP.md.")
    temps, tpl = [], None
    try:
        tpl = Template(get_template(args.template, memory, temps))
        if tpl.show("HEAD", "EVERKEEP.md") is None or AI_NAME_TOKEN not in tpl.show("HEAD", "EVERKEEP.md"):
            sys.exit("STOP: the template is not the Everkeep template.")
        if os.path.normcase(os.path.realpath(tpl.repo)) == os.path.normcase(os.path.realpath(memory)):
            sys.exit("STOP: the template and the memory are the same folder.")
        if is_inside(tpl.repo, memory):
            sys.exit("STOP: the template clone is inside the memory root. Clone it into a temp folder "
                     "outside the memory, and delete this one.")
        values = read_values(memory)
        results, recorded, global_base, setup_line = plan(memory, tpl, values)
        if not setup_line:
            sys.exit("STOP: SETUP.md does not start with 'SETUP DONE'. Run setup first; nothing was changed.")
        dirty = dirty_files(memory)
        # A file named in --resolved is uncommitted on purpose (the user just resolved it):
        # never skip it for that. It gets a backup before it is written (see apply()).
        resolved = set(rel_path(memory, a) for a in args.resolved)
        if dirty is not None:
            for e in results:
                if (e["status"] in ("clean-merge", "added") and e["path"] in dirty
                        and e["path"] not in resolved and not args.force):
                    e["status"], e["note"] = "skipped-uncommitted", "commit it first, or use --force"
        rejected = resolve_marked(memory, results, args.resolved)
        report_dir = None
        to_save = [e for e in results if e["status"] == "conflict" or "_diff" in e]
        if to_save:
            report_dir = tempfile.mkdtemp(prefix="everkeep-update-report-")
            for e in to_save:
                if e["status"] == "conflict":
                    key, name, data = "markers", e["path"], e["_conflict"]
                else:
                    key, name, data = "diff", e["path"] + ".diff", e["_diff"]
                dst = os.path.join(report_dir, *name.split("/"))
                os.makedirs(os.path.dirname(dst), exist_ok=True)
                with open(dst, "w", encoding="utf-8", newline="\n") as f:
                    f.write(data)
                e[key] = dst.replace("\\", "/")
        backup, recorded_now, blocked = None, False, False
        if args.apply:
            backup, recorded_now, blocked = apply(memory, results, tpl, setup_line, values, dirty)
        else:
            blocked = any(e["status"] in ("conflict", "skipped-uncommitted") for e in results)
        report = {
            "memory": memory.replace("\\", "/"),
            "template_head": tpl.head[:7],
            "base": (recorded or global_base or "")[:7],
            "base_source": "SETUP.md record" if recorded else "closest template version per file",
            "applied": args.apply,
            "files": [{k: v for k, v in e.items() if not k.startswith("_")}
                      for e in results if e["status"] not in ("personal",)],
            "after_update": after_update(results, tpl, global_base),
            "changelog": changelog_entries(tpl, recorded or global_base),
            "report_dir": report_dir and report_dir.replace("\\", "/"),
            "conflict_dir": (report_dir.replace("\\", "/")
                             if report_dir and any(e["status"] == "conflict" for e in results) else None),
            "resolved_rejected": rejected,
            "backup_dir": backup and backup.replace("\\", "/"),
            "record_written": recorded_now,
        }
        to_change = [e for e in results if e["status"] in ("clean-merge", "added")]
        report["blocked"] = blocked
        report["nothing_to_do"] = not to_change and not blocked and recorded == tpl.head
        report["record_pending"] = not args.apply and not blocked and recorded != tpl.head
        print_report(report, args)
    finally:
        if tpl:
            tpl.close()
        for t in temps:
            try:
                shutil.rmtree(t, onerror=_force_remove)
            except OSError:
                print(f"NOTE: could not remove the temp folder {t}; delete it yourself.")


def _force_remove(func, path, _):
    os.chmod(path, 0o700)
    func(path)


def print_report(r, args):
    if args.json:
        print(json.dumps(r, indent=2))
        return
    print(f"Everkeep update {'(applied)' if r['applied'] else '(dry run, nothing written)'}")
    print(f"  memory:   {r['memory']}")
    print(f"  template: {r['template_head']}   base: {r['base'] or '?'} ({r['base_source']})")
    if r["nothing_to_do"]:
        print("OK: Nothing to do. The memory is up to date.")
    for msg in r["resolved_rejected"]:
        print(f"NOT accepted as resolved: {msg}")
    order = ["conflict", "skipped-uncommitted", "clean-merge", "added", "resolved", "personal-not-applied",
             "deleted-in-template", "skipped", "local-only", "unchanged"]
    for status in order:
        items = [f for f in r["files"] if f["status"] == status]
        if not items:
            continue
        if status == "unchanged":
            print(f"\nunchanged: {len(items)} file(s)")
            continue
        print(f"\n{status}:")
        for f in items:
            print(f"  {f['path']}" + (f"  ({f['note']})" if f["note"] else ""))
            if f.get("markers"):
                print(f"      with markers: {f['markers']}")
            if f.get("diff"):
                print(f"      diff: {f['diff']}")
    if r["conflict_dir"]:
        print(f"\nConflict copies are outside the memory and never written into it: {r['conflict_dir']}")
        print("Resolve each with the user, write the result into the memory file, then run "
              "--apply --resolved <file> ...")
    if r["backup_dir"]:
        print(f"\nBackup of the changed files git could not restore: {r['backup_dir']}"
              "\n(in the temp folder; delete it once the update looks right)")
    if r["applied"]:
        if r["record_written"]:
            print("\nSETUP.md: template record updated.")
        elif r["blocked"]:
            print("\nSETUP.md: template record NOT updated. Resolve the conflicts / skipped files, "
                  "then run --apply again.")
    if r["record_pending"]:
        print(f"\nSETUP.md: --apply will record template {r['template_head']} on its first line.")
    if r["after_update"]:
        print("\nAfter the update:")
        for t in r["after_update"]:
            print(f"  - {t}")
    if r["changelog"]:
        print("\nWhat's new (CHANGELOG.md):")
        for c in r["changelog"]:
            print("  " + c.replace("\n", "\n  ") + "\n")


if __name__ == "__main__":
    main()
