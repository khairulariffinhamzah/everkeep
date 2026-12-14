# Skill: init project

**Triggered by:** `init project`, `setup project`; or offer it when the working folder is a project without `AGENTS.md` or without `.everkeep/`
**Writes:** `AGENTS.md` + `CLAUDE.md` + `.everkeep/` in the **project folder** (and its `.gitignore` if needed), `projects/<folder-name>.md` in Everkeep

Goal: every project has **one** rules file (`AGENTS.md`) that every agent reads, and **one work memory** (`.everkeep/`) that every agent can resume from, **whether or not the companion was called**. `CLAUDE.md` contains only `@AGENTS.md` so Claude Code reads the same file.

> Why `CLAUDE.md` is still needed: Claude Code reads `CLAUDE.md` first and only falls back to `AGENTS.md` when there is no `CLAUDE.md`. If `CLAUDE.md` exists without `@AGENTS.md`, `AGENTS.md` is **ignored**. Details: `connectors/README.md` → "Claude: which files are read".

## Two layers of memory
| Layer | Where | Who reads it | Holds |
|---|---|---|---|
| **Work memory** | `<project>/.everkeep/` | any agent opened in the project, through the block in `AGENTS.md`; no name needed | state, plan, tasks, technical decisions, handoff log |
| **Companion memory** | the Everkeep root | only when the companion's name is called | who the user is, reminders, diary, personal notes about the project |

Work memory holds **work only**. Anything personal stays in the companion memory, because `.everkeep/` may be committed.

## Steps
1. **Make sure this is a project folder.** Never run it in the home folder, the Everkeep root, or a system folder. If unsure, ask the user.
2. **Check the existing files** in the project folder: `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.cursorrules`, `.clinerules`, `.everkeep/`, `.gitignore`.
3. **Rules file. Act on what you find:**

   | Situation | Action |
   |---|---|
   | No `AGENTS.md`, no `CLAUDE.md` | Draft `AGENTS.md` (step 4), then create `CLAUDE.md` containing `@AGENTS.md` |
   | `CLAUDE.md` but no `AGENTS.md` | Offer to move the contents of `CLAUDE.md` to `AGENTS.md`, then make `CLAUDE.md` just `@AGENTS.md`. If the user says no, put the work-memory block (step 6) in `CLAUDE.md` instead |
   | `AGENTS.md` but no `CLAUDE.md` | Create `CLAUDE.md` containing `@AGENTS.md` |
   | Both exist | Check that `CLAUDE.md` references `@AGENTS.md`. If not, show the difference and ask the user. Never merge without permission |
   | `.cursorrules` / `.clinerules` / `GEMINI.md` exist | Use their contents as draft material. Don't delete those files |

4. **Draft `AGENTS.md`** (only if it doesn't exist) by reading the project (README, `package.json` / `composer.json` / `pyproject.toml`, folder layout). Short, facts only:

   ```markdown
   # <Project name>

   <One sentence: what this project is>

   ## Stack
   - <language, framework, hosting>

   ## Commands
   - Install: `<...>`
   - Dev: `<...>`
   - Build / test: `<...>`

   ## Layout
   - `<folder>/`: <purpose>

   ## Rules
   - <code style, things that are not allowed, the right account/deploy target>
   ```

   Only write things confirmed by the project files or the user. If unsure, leave `<...>` and ask.

5. **Decide whether `.everkeep/` is committed.** Run the visibility check from `git.md` step 7 on the **project's** remote (`git -C <project> remote get-url origin`), then propose:

   | Project repo | Proposal | Why |
   |---|---|---|
   | Not a git repo, no remote, or remote **private** and used by one person | **commit** all of `.everkeep/` | The state travels with the code to every computer and every agent, and matches the commit it sits on |
   | Remote **public** (or the check says `200`) | **ignore**: add `.everkeep/` to the project's `.gitignore` | Work notes shouldn't be public |
   | Private repo shared with a team | **team**: commit `plan.md` + `decisions.md`, ignore `state.md` + `log.md` | Plans and decisions help everyone; "what I'm doing now" belongs to one person |
   | The check couldn't run | ask the user whether the repo is public, then use the rows above | |

   Tell the user the proposal and the reason in two lines and let them choose. Record the answer as the **Sharing** line in `state.md` (step 7).

6. **The work-memory block.** Add this to `AGENTS.md` (or to `CLAUDE.md`, see step 3), at the end, between the markers. It is written for any agent, so it must work without reading Everkeep:

   ```markdown
   <!-- everkeep:work:start -->
   ## Work memory (`.everkeep/`)
   This project keeps its working state in `.everkeep/`, shared by every coding agent. Follow this whether or not a companion was called.
   - **Start of session:** read `.everkeep/state.md` and `.everkeep/plan.md` if they exist, then carry on from "Next". If the user's request starts something new, say so and continue.
   - **On `save`** (or when the user says they're done, or a big task is finished, ask once first): re-read, then rewrite `state.md` (Now, Next, Blockers, Don't forget); tick finished tasks in `plan.md` as `[x] ... (done YYYY-MM-DD)`; append to `decisions.md` as `- YYYY-MM-DD [agent] decision (reason: ...)` only when a real choice between alternatives was made (most saves have none: then leave the file alone); append one entry to `log.md` as `### YYYY-MM-DD HH:MM [agent]` + 1–3 lines.
   - If `state.md` or `log.md` is missing (e.g. a fresh clone of a team repo, where they are git-ignored), create it: `state.md` = `# Work state: <folder name>`, then `- **Updated:** <time> [agent]`, `- **Sharing:** commit | ignore | team` (`team` if `.gitignore` lists `.everkeep/state.md`, `ignore` if it lists `.everkeep/`, else `commit`), then the sections `## Now`, `## Next`, `## Blockers`, `## Don't forget`; `log.md` = `# Handoff log: <folder name>`.
   - Get the date and time from the system clock (Windows: PowerShell `Get-Date -Format 'yyyy-MM-dd HH:mm zzz'`; others: `date '+%Y-%m-%d %H:%M %z'`). `[agent]` is your harness name, e.g. `[claude-code]`, `[opencode]`, `[codex]`, `[pi]`.
   - Saving never runs `git commit`. Commit only when the user asks (or the plan says `Commit per task: yes`). **Sharing** in `state.md` only says whether git tracks `.everkeep/`; it is not an instruction to commit.
   - Work only: no secrets, no personal information, no chat transcripts. Project rules belong in this file, not in `.everkeep/`.
   - Keep project state here, not in your harness's private memory or plan folder.
   <!-- everkeep:work:end -->
   ```

   If the block already exists, replace only what is between the markers, and only if it differs.

7. **Create `.everkeep/`** (skip any file that already exists):

   `state.md`:
   ```markdown
   # Work state: <project folder name>

   - **Updated:** YYYY-MM-DD HH:MM +zone [agent]
   - **Sharing:** commit | ignore | team

   ## Now
   - <what is in progress>

   ## Next
   - <the next concrete step>

   ## Blockers
   - none

   ## Don't forget
   - <pitfalls, things to check>
   ```
   `plan.md`: `# Plan: <project folder name>` and the line `No active plan.` (the format is in `work-plan.md`).
   `decisions.md`: `# Decisions: <project folder name>` and `*Newest last. Append only.*`
   `log.md`: `# Handoff log: <project folder name>` and `*Append only, one entry per save.*`

   For **ignore**, add `.everkeep/` to the project's `.gitignore`. For **team**, add `.everkeep/state.md` and `.everkeep/log.md`.

8. **Show the user everything before writing:** the `AGENTS.md` draft or the block to be added, the `.gitignore` lines, the list of `.everkeep/` files. Wait for a yes. `AGENTS.md` is shared with anyone who opens the project.
9. **Optional:** if the user uses Gemini CLI, offer a `GEMINI.md` containing `@AGENTS.md`.
10. **Everkeep memory:** if `projects/<folder-name>.md` doesn't exist yet, create it from `projects/_template.md`. Fill in **only Folder, Project rules (the `AGENTS.md` path), Work memory (the `.everkeep/` path and its Sharing mode) and Status** (one of `idea`, `building`, `live`, `paused`; ask if unsure). Leave the other sections as the template has them. Don't copy anything from `AGENTS.md` or `.everkeep/`.
11. **Existing plan:** if `plans/<folder-name>.md` exists in the Everkeep root (the old location), offer to move it to `.everkeep/plan.md` and archive the old file to `plans/archive/<folder-name>-YYYYMMDD.md`.
12. If the memory root is a git repo, run `git.md` for it (the new `projects/<folder-name>.md`, and the archived plan if step 11 moved one), as every save does. **Don't commit the project repo** unless the user asks.
13. Report the files created, in the project and in the memory, and whether the memory commit was made.

## Don't
- Don't put personal information, companion memory, secrets or API keys in the project's `AGENTS.md` or `.everkeep/`.
- Don't overwrite an existing `AGENTS.md`, `CLAUDE.md` or `.everkeep/` file without permission.
- Don't create `.everkeep/` inside the Everkeep root.
- Don't propose **commit** for a public repo, even if the user is in a hurry; explain and let them decide.

## Level History
- 2026-12-14 v2: adds the project work memory `.everkeep/` and the `AGENTS.md` block, so any harness can resume the work without the companion being called; commit/ignore/team chosen from the repo's visibility [claude-code]
- 2026-12-14 v4: block: `decisions.md` only for real choices (agents logged trivial ones); how to create a missing `state.md` / `log.md` in a team clone (PiG invented its own format) [claude-code]
- 2026-12-14 v3: step 12 commits the memory root through `git.md`, like every save; a test left `projects/<folder-name>.md` uncommitted [claude-code]
- 2026-12-14 v5: step 10: Status is one of the four values, and the other sections stay as in the template (PiG wrote `sandbox` and filled in Personal context) [claude-code]
