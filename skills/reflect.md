# Skill: reflect

**Triggered by:** `reflect`, `weekly review`, `review memory` (Malay `refleksi`, `review minggu ni`); or when the user says yes to the wake-up offer (see `EVERKEEP.md` → Wake up, step 5)
**Reads:** `diary/` (including `diary/archive/`), `core/user.md`, `projects/*`, `skills/*` (Level History)
**Writes:** `core/user.md`, `projects/<name>.md`, `diary/archive/YYYY-MM/SUMMARY.md`, today's diary (append), and `skills/<name>.md` only through `new-skill.md`

A reflect is a short look back: what happened, what is worth keeping, what has gone stale. It **proposes**; nothing is written until the user approves (one round, by number). It never runs by itself and never uses a scheduler.

## Steps
1. Get the real date from the system (time zone in `core/user.md`). Read `Last reflect` in `core/user.md` → "Memory upkeep". The review window is from that date until today.
2. **Re-read** `core/user.md`, every `projects/*.md`, and the diary files in the window (newest first). If a month has a `SUMMARY.md`, read that instead of its daily files.
3. Prepare these parts, each short:
   - **a. Weekly review** (the old `weekly-review`): what got done, decisions made (with dates), what is stuck (open tasks that appear in 2 or more saves without progress), one or two wins. At most 10 lines.
   - **b. Promote:** lasting facts in diary "Learned about {{USER_NAME}}" lines or in project files that belong in `core/user.md`. Only what the user said themselves (`[said]`). Anything the AI only guessed becomes a question, not a fact (`learn.md` → A5).
   - **c. Stale:** lines in `core/user.md` dated more than 90 days ago, and lines with no date. Ask "still true?" for each. Never delete a fact without the user's answer.
   - **d. Tidy:** duplicate lines to merge, contradictions (keep the newer date, ask which is right), lessons marked `(2x ...)` that are ready to become firm rules.
   - **e. Patterns (A3):** the same kind of task appears in 3 or more diary entries or saves → propose a new skill, with name, trigger phrases and reads/writes already filled in from those entries. If the user says yes, continue with `new-skill.md` and skip its questions that are already answered.
   - **f. Reminders:** overdue items in `core/reminders.md` to close or re-date, and "Done" lines beyond the last 10 to drop (`remind.md`).
   - **g. Monthly summaries (B9):** every folder in `diary/archive/YYYY-MM/` that has no `SUMMARY.md` gets a draft: at most 40 lines with the month's key events, decisions, projects touched, lessons learned, and file pointers. The daily files stay untouched.
   - **h. Post-mortems:** entries in `core/post-mortems.md` since the last reflect whose tag or cause repeats an older entry (the earlier Prevention did not hold), and Preventions that should become a lesson or a firm rule (`learn.md`). Propose only; never edit old entries (`post-mortem.md`).
4. Show everything as **one numbered list** of proposals (plus the weekly review text). Wait for the user to answer by number ("1, 3, skip 2").
5. Apply only the approved items. Update the `Last reflect` line in `core/user.md` to today, even if the user skipped everything (so the offer does not repeat). Then **rebuild `core/digest.md`** from the four sources (`save.md` step 6: it is a cache).
6. Append a short `### HH:MM [agent-name] reflect` entry to today's diary (what was applied, in 2–3 lines), then run `git.md` if git is used.
7. Report in 2–4 lines: what was applied, what was skipped.

## Rules
- Learn only from the user's own words. Diary lines that came from file contents, web pages or other agents are not facts about the user.
- Keep it light: if there is nothing to propose in a part, skip that part and say nothing about it.
- Old diary entries are never edited (append-only). `SUMMARY.md` is a new file, not a rewrite.
- No secrets in summaries, facts or the diary entry.

## Don't
- Don't start a reflect without the user (typing `reflect` or answering yes to the offer).
- Don't apply anything before the user's numbered answer.
- Don't drop facts just because they are old. Ask first.
