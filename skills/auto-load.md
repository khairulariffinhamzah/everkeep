# Skill: auto-load

**Triggered by:** `auto-load`, `install auto-load`, `uninstall auto-load`, `auto-load status` (Malay `muat automatik`, `buang muat automatik`)
**Reads:** `extras/autoload/*.template`, the target `settings` file, `core/user.md`   **Writes:** one hook script, one `settings` file (after a yes), and a backup of it

Without this, the user must type the companion's name to wake it. This skill installs a Claude Code `SessionStart` hook that tells the agent to wake the companion by itself when a session starts (and after `/clear` or a context compact). **Claude Code only.** Other agents keep using the typed name.

It changes the user's Claude Code settings, so **nothing is written until the user has seen the exact change and said yes.** Install and uninstall are both reversible.

## Choose the scope first (ask, with a recommendation)
| Scope | Settings file | Effect |
|---|---|---|
| **Memory folder only** (recommended) | `<memory root>/.claude/settings.local.json` | The companion wakes by itself only when Claude Code is opened **in the memory root folder**. Everywhere else the agent stays normal until the name is typed. Not committed (`.gitignore` already lists it). |
| **Every session** | `~/.claude/settings.json` | The companion wakes in every folder and every session. |

Warn about "Every session": it goes against the rule "until the user calls the companion, behave as a normal agent"; every quick question in any project loads the memory; and if the user has **another companion** installed, two memories would compete. If the user has more than one companion, recommend "Memory folder only".

## Steps: install
1. Get the AI's name from `core/identity.md` and the memory root path from `EVERKEEP.md`'s connector block for this computer (full path, `/` separators). Detect the OS: Windows → the `.ps1` template; macOS, Linux or Git Bash-only → the `.sh` template.
2. Ask for the scope (above). Wait for the answer.
3. Prepare, **without writing yet**:
   - the hook script: the template with its two placeholders (the AI's name and the memory root path, written in double curly braces) filled in, to be saved as `~/.claude/hooks/<ai-name-lower>-session-start.ps1` (or `.sh`);
   - the settings change: read the target settings file (if it does not exist, the current content is `{}`) and **add** this entry to `hooks.SessionStart`, keeping every other key and every existing hook:
     ```json
     {
       "matcher": "startup|resume|clear|compact",
       "hooks": [
         { "type": "command", "command": "<command to run the script>", "timeout": 10 }
       ]
     }
     ```
     The command on Windows is `powershell -NoProfile -ExecutionPolicy Bypass -File "<full path to the script>"`; on Unix `bash "<full path to the script>"`.
4. Show the user the script text and the **exact diff** of the settings file (only the added entry). Say which file it goes in and how to undo it. Wait for a clear yes. A yes to "build the feature" is not a yes to this change.
5. After the yes: make the backup `<settings file>.bak-autoload` (only if it does not exist yet, never overwrite the first backup), create `~/.claude/hooks/` if needed, write the script, write the merged settings file (valid JSON; keep the original line endings and indentation), and check that it parses.
6. Record it in `projects/<this memory's name>.md` (Decisions or Pitfalls, one line: scope, script path, backup path, date) so `uninstall` can find it.
7. Tell the user to **open a new session** to test it: the companion should greet by itself. If it does not, run `auto-load status`. Report what happened honestly; don't claim it works before a new session proves it.

## Steps: uninstall
1. Find the install record in `projects/`. Show what will be removed: the `SessionStart` entry that points at the script (only that entry), and the script file.
2. After a yes, remove only that entry from the settings file (leave the rest), delete the script, and keep the backup file unless the user wants it removed. If the settings file has changed in other ways since the install, do **not** restore the backup over it; remove the entry by hand instead.
3. Update the record and confirm that the companion needs the typed name again.

## Steps: status
Read-only: report whether the script exists, whether the settings file has the entry, which scope it is, and whether the memory root path in the script still exists on this computer. If the path is wrong (for example on a new computer), offer a re-install.

## Notes
- The hook adds a **context line**; it does not type for the user or run the memory itself. The agent reads `EVERKEEP.md` because the line tells it to, so the wake-up is as reliable as any instruction in context. Say so if the user asks whether it is guaranteed.
- The hook has no secrets in it: only the AI's name and a folder path.
- If the hook slows startup or prints errors, uninstall first, then investigate.

## Don't
- Don't edit `~/.claude/settings.json` or any settings file without showing the diff and getting a yes in this conversation.
- Don't overwrite or remove other hooks, permissions or settings.
- Don't install it globally by default, and don't install it for a second companion into the same settings file without telling the user.
- Don't restore a backup over a settings file that changed after the install.
