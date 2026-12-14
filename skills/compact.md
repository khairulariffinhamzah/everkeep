# Skill: compact

**Triggered by:** `compact memory`; or automatically when `core/session.md` is over 150 lines or another `core/` file is over 250 lines
**Reads/Writes:** `core/*`, `projects/*`, `diary/`

## Steps
1. Read the file that is too long.
2. Sort every part of that file:
   - **Still active:** keep it.
   - **Done / old but historically useful:** move it to today's diary as a `[compact]` entry, then remove it from the original file.
   - **Lasting facts about the user** that strayed into `session.md`: move them to `user.md`.
   - **Project details:** move them to the project's `.everkeep/state.md` (work) or `projects/<name>.md` (personal, or a project without `.everkeep/`).
   - **Session logs in `user.md`** (e.g. "Session 5: ..."): boil them down to lasting traits/preferences, and move the story to the diary.
   - **Another project's context in `session.md`:** move it to that project's `.everkeep/state.md` if it has one (work only), otherwise to `projects/<name>.md`.
   - **A `projects/<name>.md` over 60 lines:** move the older `##` sections (keep the newest few and any permanent reference sections such as `Decisions`, `Pitfalls`, `Open tasks`) to `projects/archive/<name>.md`, appending at the end. Content is moved, never deleted.
   - **Duplicates or no longer true:** remove.
3. Show the user a summary of the changes **before** writing, e.g. "Move 40 lines to the diary, remove 12 duplicates". Wait for the user to agree.
4. Write the changes, then **rebuild `core/digest.md`** from the four sources (`save.md` step 6: it is a cache), then run `git.md` if git is used.

## Don't
- Don't remove anything that doesn't exist somewhere else without the user's permission.
- Don't compact the diary. The diary is the historical record.
