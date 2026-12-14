# Everkeep update (a guide your agent runs)

*User: type **`update everkeep`** in any connected agent. The agent runs the steps below. Your personal memory is never changed.*

---

## Instructions for the agent

Run these steps one by one, in the user's language. Never skip the dry run and never apply without a yes.

**What gets updated:** every file the template has, except personal ones. **Personal, never written or deleted:** `core/`, `diary/`, `plans/`, `projects/` (except `projects/_template.md`) and any file the template doesn't have (the user's own skills, notes, scripts). The user's own edits to system files (for example a skill improved by `learn.md`) are kept by a three-way merge: their file, the template version they started from, and the latest template.

### Step 1: Confirm the memory root
The memory root is the folder that contains `EVERKEEP.md`, as named in the connector block of your global instructions. Say its path to the user. Check that `SETUP.md` starts with `SETUP DONE` (else this memory isn't set up: stop and point to `setup`).

### Step 2: Clean state
If the memory root is a git repo, run `git -C <memory root> status --porcelain`. If anything is uncommitted, offer to commit it first through `skills/git.md`, so the update can be undone with git. If the user says no, the script skips those files.
If it is not a git repo, the script copies every file it changes into a backup folder in the system temp folder (`everkeep-backup-<memory>-<time>-…`), never inside or next to the memory root. The same happens for uncommitted files it writes (`--force`, `--resolved`). Tell the user the path; it can be deleted once the update looks right.

### Step 3: Get the latest template
Clone it into a temp folder **outside** the memory root, never inside it (full history, not `--depth 1`):
```
git clone https://github.com/khairulariffinhamzah/everkeep.git <temp>/everkeep-template
```
Never add the template as a remote of the memory repo, and never push anything.

### Step 4: Dry run
```
python <temp>/everkeep-template/extras/update/update.py --memory "<memory root>"
```
(`python3` on macOS/Linux; add `--json` if you prefer to parse it.) It writes nothing. Show the user the report in short form:
- **clean-merge / added:** what will change. Each clean merge has a `diff:` file in the report folder (the user's file → the file after the update). For every file marked "keeps your edits", or with a note like "kept both" or "took the template side", show that diff and say in plain words what changes, so the user can check that nothing they wanted is lost or brought back.
- **local-only:** the file has the user's own edits and nothing new from the template. Nothing is written.
- **conflict:** both the user and the template changed the same lines. These files are not written; Step 6 handles them.
- **skipped-uncommitted:** uncommitted files (Step 2).
- **personal-not-applied:** a template file under `core/` (or another personal path) is new or changed. Nothing is copied.
- **deleted-in-template:** kept; the user may delete it.
- The "What's new" entries from `CHANGELOG.md`.

Wait for the user's yes.

### Step 5: Apply
Run the same command with `--apply`. It writes only clean merges and new files, keeps each file's line endings, and records the new template commit in the first line of `SETUP.md` (only when nothing was skipped or left in conflict).

### Step 6: Conflicts, one by one
For each conflict, open the copy with markers from the report folder (outside the memory). Show the user both sides in plain words: "your version" and "the new template", plus what the template version they started from said. Ask which to keep, or write a combination they approve. Never pick the template side just to get past a conflict. The copy with markers is the whole merged file: write all of it, resolved, over the memory file, with no conflict markers left. (If you edit only the conflicting part of the memory file instead, that is fine too: the script merges the template's other changes on top.) When all are done, run Step 5 again and list the files you resolved:
```
python <temp>/everkeep-template/extras/update/update.py --memory "<memory root>" --apply --resolved <file> [<file> ...]
```
(paths relative to the memory root, for example `skills/save.md`). The script accepts a file only if it has no conflict markers left (uncommitted is fine; it backs the file up first), and then writes the template record.

### Step 7: Commit
If git is used, run `skills/git.md` with the message `memory: update everkeep to <template sha> [agent-name]`. Don't push unless the user asks.

### Step 8: After the update
Do what the report's "After the update" list and the CHANGELOG's "After updating" say, each only after a yes:
- `connectors/CONNECTOR.md` changed: run `SETUP.md` Step 4 ("Connect the agents") for each agent the user uses. Show the diff of each block before writing it; back up the file first.
- Status line or plugin changed: offer to reinstall them (`SETUP.md` Step 4, items 4 and 5).
- New or changed personal templates (for example a missing `core/reminders.md`): show the template version and copy or merge only what the user approves.
- `init project` in each project, if the CHANGELOG asks for it.

Finally delete the temp clone and report in 2–4 lines: files updated, conflicts resolved, actions left.

---

## Without Python (manual fallback)

Same steps, by hand, for each file in the template clone except the personal paths above and `.github/`. Work in a folder outside the memory. Don't use shell redirection (`>`) to write files: Windows PowerShell 5.1 writes UTF-16. Let git write the files itself.
1. **Base:** if `SETUP.md` line 1 has `(template <sha>)`, the base is that commit's version of the file. Otherwise use `git -C <temp> log --format=%H -- <file>` and pick the version closest to the user's file. Get it without redirection: `git -C <temp> worktree add <work>/base <sha>` (remove it at the end with `git -C <temp> worktree remove <work>/base`).
2. **Fill placeholders** in copies of the base and of the new version, the same way the user's file has them. Only `.md` and `.json` files outside `connectors/` are filled. The values: the AI name and the user name from `EVERKEEP.md`, the setup date (the `Set up` line of `EVERKEEP.md`) and the relationship style (the `Role` line of `core/identity.md`), in place of the placeholders listed in `SETUP.md` Step 2. Then give both copies the same line endings as the user's file (CRLF or LF), or every line will conflict.
3. **Merge in place:** copy the user's file to `<work>/<copy>`, then run `git merge-file <work>/<copy> <base copy> <new copy>` (no `-p`, no `>`: git writes the result into `<work>/<copy>` byte for byte). Exit code 0 = clean: copy `<work>/<copy>` over the user's file. Above 0 = conflict: Step 6 (with the markers in `<work>/<copy>`). Below 0 = error: stop.
4. A template file missing in the memory: copy it in (filled only if it is `.md`/`.json` outside `connectors/`). Never delete anything.
5. At the end, write `(template <short sha>, updated YYYY-MM-DD)` after the date on line 1 of `SETUP.md`, then Steps 7 and 8.

## Old memories without this guide

A memory set up before 2026-12-14 has no `UPDATE.md`. The user pastes this one sentence into their agent:

> Clone https://github.com/khairulariffinhamzah/everkeep.git into a temp folder outside my memory, then follow UPDATE.md from that clone to update my Everkeep memory.

## Don't
- Don't write, move or delete personal files.
- Don't leave conflict markers in the memory.
- Don't apply without showing the dry run first and getting a yes.
- Don't add the template remote to the memory repo, and don't push.
