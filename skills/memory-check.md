# Skill: memory check

**Triggered by:** `memory check`, `check memory` (Malay `semak memori`); also worth running before porting anything to the template, and after a new computer setup
**Reads:** everything under the memory root (except `.git/`), the agents' global instruction files (only this memory's connector block), `git` state
**Writes:** nothing, unless the user approves a fix

A read-only health check. It reports; it never fixes anything without a yes.

## Steps
Run every command against the memory root (the folder that contains `EVERKEEP.md`), whatever the current working directory is. Report each check as one line: `OK`, `WARN` or `FAIL`.

1. **Placeholders left behind.**
   - `{{...}}` in `core/`, `EVERKEEP.md`, `AGENTS.md` → `FAIL` (setup or a template port went wrong). Don't scan `projects/` and `diary/`: they may mention placeholders when describing a template port.
   - `<...>` style fill-ins in `core/*.md` → `WARN`, with the count and file names ("not filled in yet"; the user decides whether to fill them).
2. **File sizes.** `core/session.md` over 80 lines → `WARN`, over 150 → `FAIL` (run `compact.md`). `core/user.md` over 80 → `WARN`, over 120 → `FAIL`. A `projects/*.md` file (except `_template.md`) over 60 lines → `WARN`, over 100 → `FAIL` (move old sections to `projects/archive/`, `save.md` step 6). The diary has no limit.
3. **Secrets.** Search every text file (skip `.git/` and this file, which lists the patterns) for: `sk-` / `ghp_` / `github_pat_` / `AKIA` keys, `BEGIN ... PRIVATE KEY`, lines like `password|token|api_key|secret` followed by `:` or `=` and a long value, and card-like numbers of 13–19 digits. Any hit → `FAIL`. Report only `file:line` and the kind of match. **Never print the matched value.** A hit whose value itself contains an obvious placeholder word (`your`, `replace`, `example`, `placeholder`, `xxx`, `...`, `<...>`, `${...}`, `changeme`) is **not** a hit: don't list it, only add one line `N placeholder-looking values ignored`. If you are not sure that a value is a placeholder, treat it as a hit.
4. **Git and remote.**
   - Not a git repo → `WARN` (no history, no undo).
   - Uncommitted changes → `WARN` (offer `git.md`).
   - A remote that points at the Everkeep template (`github.com/khairulariffinhamzah/everkeep`) → `FAIL`.
   - A GitHub remote: run the visibility check from `git.md` step 7. Public → `FAIL`. Check could not run → `WARN`.
   - No remote → `OK` (a local-only memory is fine; say so).
5. **Broken paths.** For every path in backticks that starts with `core/`, `skills/`, `projects/`, `diary/` or `plugins/` in `EVERKEEP.md` and `skills/*.md`, check that it exists. Ignore paths that contain `<`, `YYYY`, `*` or `{{`, and paths under `.everkeep/` (they live in project folders, not here). Missing → `WARN` with the file and line.
6. **Skills are wired in.** Every `skills/*.md` (except `README.md`) has a row in `skills/README.md`, and every skill with user-typed commands has a row in the Keywords table of `EVERKEEP.md`. Missing → `WARN`.
7. **Connector blocks.** For each agent global instruction file you know about (see `core/user.md` → "Accounts & tools", or the project file for this memory), check that it holds the Everkeep block for **this** memory root, and that the path in it still exists on this computer. Read only that block. Never read or change another memory's block. Missing or wrong path → `WARN`, and point to `SETUP.md` ("Another computer"). Also check that each of these files has the `everkeep:work-global` block exactly once: missing → `WARN`, more than once → `WARN` (remove the extra copy after a yes).
8. **Reminders.** `core/reminders.md` exists, and no reminder is overdue by more than 7 days without being mentioned → `WARN` with the count.
9. **Template record.** The first line of `SETUP.md` has `(template <sha>)` → `OK`. No record → `WARN`: "run `update everkeep` once; it records the template version so later updates are exact". Don't fetch the template here: this check needs no network.
10. **Wake-up digest.** `core/digest.md` exists and its `Updated:` is not older than `core/session.md`'s `Updated:` → `OK`. Missing or stale → `WARN` (it rebuilds itself at the next wake-up; you can type `save` to rebuild it now). Don't offer to fix the digest content by hand — it is a cache.
11. **Project work memory** (only when the working folder is a project with `.everkeep/`; read-only, never edit the project):
   - `AGENTS.md` (or `CLAUDE.md`) has the `everkeep:work` block, and `CLAUDE.md` imports `@AGENTS.md` → else `WARN` (offer `init project`).
   - Sharing in `.everkeep/state.md` against the project's remote: `commit` or `team` while the visibility check from `git.md` step 7 says **public** → `FAIL`; the `.gitignore` lines don't match the Sharing mode → `WARN`.
   - Run check 3 (secrets) on `.everkeep/`. Any hit → `FAIL`. Lines that look personal (health, money, family, other people's contact details) → `WARN` with `file:line` only: they belong in the companion memory.
   - `state.md` over 60 lines or `log.md` over 300 lines → `WARN`.
   - The project also has an old `plans/<folder-name>.md` in the memory root → `WARN` (offer the move in `init-project.md` step 11).

## Report
Show a short table (check, result, one-line detail), then at most 3 suggested fixes. Wait for the user to choose. Apply only what they approve, then run `git.md` if git is used.

## Don't
- Don't fix, move or delete anything on your own.
- Don't print secrets, tokens or the matched value, even when reporting a hit.
- Don't read memories that are not this memory root (for example, another companion's folder). The working project's `.everkeep/` is the one exception, for check 10.
- Don't push anything. This check only looks.

## Level History
- 2026-12-14 v4: check 9, the template record in `SETUP.md` (for `update everkeep`) [claude-code]
- 2026-12-14 v3: check 9, the working project's `.everkeep/` (block present, Sharing vs public remote, secrets, personal lines, sizes) [claude-code]
- 2026-12-06 v2: placeholder-looking values (`sk-your...`, `REPLACE`) no longer count as secrets; a dry run on another memory gave false FAILs [claude-code]
