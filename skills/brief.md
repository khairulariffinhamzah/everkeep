# Skill: brief

**Triggered by:** `brief`, `session brief`, `skip brief` (Malay `ringkasan`, `brief aku`, `skip brief`); and the greeting step at wake up
**Reads:** `core/digest.md` (already loaded at wake up), `core/reminders.md`, `core/user.md` (Memory upkeep), `projects/*.md` (Status and Updated lines only), `<project>/.everkeep/state.md`, the plan file (counts only)   **Writes:** nothing

The brief is the short "where are we" that the companion gives when it wakes up (`EVERKEEP.md` → Wake up, step 5), and again whenever the user types `brief`. It only **reports**. It never changes a file, starts work or marks anything done. At wake up the template is inline in `EVERKEEP.md`; this file is the full rules, for when the user types `brief`.

## What goes in
Build it from what the wake-up reads already loaded. Use only the lines that have something to say; leave out the rest, and say nothing about empty parts. **At most 8 lines.**

```
Last session: <1–2 lines: .everkeep/state.md (Now, Next, who saved it) if the folder has one, else "Where we left off" in core/session.md>
Active: <project> · <status> · <focus in a few words>
Plan: N of M done, next: <task>            (only if there is an active plan, see work-plan.md)
Reminders: <overdue / due today / due in 3 days, max 3 lines>   (skills/remind.md)
Idle: <project> — N days since its last update   (max 3, see below)
Upkeep: N days since the last reflect, want one now?    (only when more than 7 days; ask once per session)
```

## Steps
1. Get the real date from the system (time zone in `core/user.md`, `EVERKEEP.md` rule 5).
2. **Last session / Active:** if the working folder has `.everkeep/state.md`, use its Now and Next and its `Updated` line, which names the agent that saved last (another harness may have worked here since {{AI_NAME}} was last called: say so, e.g. "last saved by [codex] yesterday"). Otherwise use the digest's `Session` section (`Active project`, `Updated`, "Where we left off"). Shorten; don't paste.
3. **Plan:** if there is an active plan (`.everkeep/plan.md` with tasks, or an `Active plan:` line in `projects/<folder-name>.md`), count `[x]` and `[ ]` in the plan file and name the first `[ ]` (`work-plan.md`). Count only; don't print the file.
4. **Reminders:** as `remind.md` says.
5. **Idle projects:** for every `projects/*.md` except `_template.md`, read the `Status` and `Updated` lines. Skip a project whose status is `paused`, `live` or `done`. Compute the days since `Updated` (the date part only).
   - 14 to 29 days: `idle`. 30 days or more: `stale`.
   - Don't list the active project. Show at most 3, the oldest first. If there are none, leave the line out.
6. **Upkeep:** the `Last reflect` rule from `EVERKEEP.md` (more than 7 days → offer once).
7. At wake up, the brief comes **after** the one-line greeting as {{AI_NAME}}. On `brief`, give it alone, then ask nothing unless a line above needs an answer.

## Skip it
- `skip brief` (or `no brief`): from now on, for this session, wake-up greetings are the plain 1–2 sentence kind and nothing is listed. Reminders due today or overdue are still mentioned in one line: a promise should not get lost because the brief was skipped.
- If the user's first message is already a task (for example "{{AI_NAME}}, fix the login bug"), greet in one line, give the brief in at most 3 lines (plan, reminders, idle), then do the task.

## Don't
- Don't read project files in full, or any `diary/` file, just to build the brief. The Status and Updated lines are enough.
- Don't repeat the brief again in the same session unless the user types `brief`.
- Don't give work suggestions by time of day, and don't start the plan, a reflect or a save from the brief. Offer, then wait for a yes.
- Don't show idle flags for projects the user paused or finished, and don't guess the days: use the dates in the files.
