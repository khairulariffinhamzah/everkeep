# Skill: save

**Triggered by:** `save`, `save memory`, `remember ...`
**Reads:** `core/*`, `projects/<name>.md`, `<project>/.everkeep/*`   **Writes:** the same files

There are two places to save to:
- **Work memory**, `<project>/.everkeep/`: state, plan, technical decisions, handoff log. Any agent opened in the project reads it, with or without the companion.
- **Companion memory**, the Everkeep root: the user, reminders, personal notes, the session pointer.

If the companion was **not** called, this file is not read: the agent follows the block in the project's `AGENTS.md` and saves to `.everkeep/` only. This file is the full save, used when the companion is awake.

## Steps: full save
1. Look back over the conversation and list what is **new and useful for future sessions**: progress, decisions, open tasks, things learned about the user.
2. **Sort each item:**

   | Item | Goes to |
   |---|---|
   | What is in progress, next step, blockers, pitfalls of this project | `.everkeep/state.md` |
   | Tasks finished or added in the active plan | `.everkeep/plan.md` |
   | Technical decision about the project, with its reason | `.everkeep/decisions.md` |
   | Project rule everyone must follow (stack, commands, code style) | the project's `AGENTS.md` (ask first, step 6) |
   | Personal context about the project (why the user cares, deals, people, money) | `projects/<folder-name>.md` |
   | Facts about the user | `core/user.md` |

   If an item could be read as personal, it goes to the companion memory, never to `.everkeep/`.
3. **Re-read** every target file before writing it, because another agent may have changed it.
4. **If the active project has changed** (the working folder differs from "Active project" in `session.md`): make sure the old project's state is saved first (its `.everkeep/state.md`, or `projects/<old-project>.md` if it has no `.everkeep/`), then rewrite `session.md` for the new project. `session.md` never holds more than one project.
5. **Work memory**, if the working folder has `.everkeep/`:
   - `state.md`: **rewrite** (don't append) Now, Next, Blockers and Don't forget; update the `Updated` line with the time and agent name. Keep it under ~60 lines.
   - `plan.md`: tick finished tasks `[x] ... (done YYYY-MM-DD)`; new tasks only if the user approved them (`work-plan.md`).
   - `decisions.md`: append `- YYYY-MM-DD [agent] decision (reason: ...)`, only when a real choice between alternatives was made. Most saves have none.
   - `log.md`: append `### YYYY-MM-DD HH:MM [agent]` and 1–3 lines on what was done.
   - If **Sharing** in `state.md` is `ignore`, also copy Now and Next (at most 6 lines) into the `Last state` section of `projects/<folder-name>.md`, so another computer can see where the work stopped through the Everkeep repo.

   If the working folder is a project **without** `.everkeep/`, save project progress to `projects/<folder-name>.md` as before, and offer `init project` once.
6. **Companion memory:**
   - `core/session.md`: **rewrite** (don't append). "Active project" is the folder; "Where we left off" is **one or two lines** and, when the project has `.everkeep/`, points to `<project>/.everkeep/state.md` instead of repeating it. "Don't forget" holds only cross-project or personal items. Update the `Updated` line with the time in the user's time zone (`core/user.md`), obtained as `EVERKEEP.md` rule 5 describes (on Windows: PowerShell `Get-Date`).
   - `projects/<folder-name>.md`: personal context only, plus the `Work memory:` line. If the file doesn't exist yet, copy it from `projects/_template.md`. If it is over 60 lines, move the older `##` sections (keep the newest few and any permanent reference sections such as `Decisions`, `Pitfalls`, `Open tasks`) to `projects/archive/<folder-name>.md`, appending at the end, and say so in the report. Content is moved, never deleted.
   - `core/user.md`: lasting facts only (preferences, rules, new focus), summarised. Write each fact as `YYYY-MM-DD [said|guess] fact` (see `learn.md`). Update the existing line when a fact changes. Never write session logs here.
   - `core/identity.md`: change only if the user asks, or after they agree to your suggestion.
   - `core/digest.md`: **rebuild** from the four sources (identity, user, session, reminders) in ~40 lines: Me (3), User (8), Session (6), Reminders (6). It is a cache: write it without asking, and if a source is not yet read, read it first. `EVERKEEP.md` → Wake up step 1 shows the fallback if a source is newer.
   - A new project rule: show the exact line for `AGENTS.md` and write it only after a yes.
7. **Learn:** follow `learn.md` (corrections → lessons, dated facts, skill fixes). Small lessons are saved and reported in one line each; skill changes are shown as a diff and wait for a yes.
8. If `core/session.md` is over 150 lines, `core/user.md` is over 80 lines, or a `projects/*.md` file (except `_template.md`) is over 60 lines, run `compact.md` (it proposes the changes and waits for a yes). If `.everkeep/log.md` is over 300 lines, move entries older than the current month to `.everkeep/log-YYYY-MM.md`.
9. If git is used, run `git.md` for the Everkeep root. **Don't commit the project repo** (where `.everkeep/` lives) unless the user asks; mention that `.everkeep/` has changes if its Sharing is `commit` or `team`.
10. Report to the user in 2–4 lines: which files were written (work memory and companion memory separately) and the gist, plus the one-line lessons from step 7.

## Steps: single fact ("remember ...")
1. Decide where the fact lives: about the user → `user.md`; project progress or a technical decision → `.everkeep/` (`state.md` or `decisions.md`), or `projects/<name>.md` if the project has no `.everkeep/`; personal context about a project → `projects/<name>.md`; **project rule** (stack, build commands, code style) → `AGENTS.md` in the project folder (show the text and ask permission first, since that file is shared); about how the AI talks → `identity.md` (ask permission first).
2. Add one dated line. If an old fact conflicts, replace the old fact; don't keep both.
3. Confirm in one sentence.

## Don't
- Don't copy the conversation word for word. Write the gist only.
- Don't store secrets, anywhere.
- Don't put personal information in `.everkeep/` or in the project's `AGENTS.md`.
- Don't write the same item in both `.everkeep/` and the companion memory (except the short `Last state` copy for `ignore`).
- Don't duplicate rules already in the project's `AGENTS.md` / `CLAUDE.md` into Everkeep.
- Don't delete facts about the user without a clear reason.

## Level History
- 2026-12-06 v2: same time fix as `diary.md` (UTC was written as local time) [claude-code]
- 2026-12-14 v3: saves work to the project's `.everkeep/` (state, plan, decisions, log) so any harness can resume; `session.md` points to it; personal items stay in the companion memory [claude-code]
