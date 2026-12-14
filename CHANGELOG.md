# Changelog

Newest first. Each entry gives the template commit range it covers (`after..last`; an open range `after..` is the release in progress). To get these changes into an existing memory, type `update everkeep` (see `UPDATE.md`).

## 2026-12-14: token-lean wake-up (`e8a8080..`)

**What's new**
- Wake-up reads one small cache, `core/digest.md` (~40 lines), instead of the four `core/` files in full: a typical wake-up now reads ~4× less and makes fewer round trips (`EVERKEEP.md` → Wake up).
- The digest rebuilds itself: every `save`, `remember`, reminder add/done, `compact` and `reflect` rewrites it; if it is missing or stale (older than `core/session.md`), the next wake-up rebuilds it. It is a cache — agents write it without asking.
- Wake-up reads only the top 30 lines of the active project's `projects/<name>.md`, and never opens skill files (the reminder and brief rules are inline in `EVERKEEP.md`).
- `EVERKEEP.md` is ~16% smaller: the Keywords and Memory map tables became short summaries; the full trigger → file table lives in `skills/README.md` (new skills are added there only).
- Size caps keep memories lean: `core/user.md` ≤ 80 lines and `projects/*.md` ≤ 60 lines (older `##` sections move to `projects/archive/`, content is never deleted); `memory check` flags the new limits and a stale digest.

**After updating**
- Nothing to do: the digest builds itself at your next wake-up or `save`. The first wake-up after the update is a little slower (it reads the four files once to build the cache).

## 2026-12-14: `update everkeep` (`4a49dec..e8a8080`)

**What's new**
- `update everkeep` (Malay `kemas kini everkeep`) updates your memory to the latest template from any agent: `UPDATE.md`, `skills/update.md`, `extras/update/update.py`. Personal files (`core/`, `diary/`, `plans/`, `projects/`) are never touched; your own edits to system files are kept through a three-way merge; real conflicts are shown to you, never written.
- `SETUP.md` Step 6 records the template commit in the `SETUP DONE` line, so later updates know where you started.
- `memory check` warns when that record is missing.
- This `CHANGELOG.md`.
- Antigravity CLI (`agy`): the connector now goes in `~/.gemini/config/AGENTS.md`, its global rules file (tested: wake-up and project work memory). `agy` does not read `~/.gemini/GEMINI.md` or skills in `~/.agents/skills/`. See `connectors/README.md`.
- `SETUP.md` Step 6 points new users to `init project`.
- PiG: companion wake-up tested with the companion block in `~/.pig/agent/AGENTS.md` (`connectors/README.md`).

**After updating**
- The update itself writes the template record into `SETUP.md`.
- If you use the Antigravity CLI (`agy`): add the companion block and the `everkeep:work-global` block from `connectors/CONNECTOR.md` to `~/.gemini/config/AGENTS.md` in the home folder it uses (`SETUP.md` Step 4, "Connect the agents"). Show the diff first.

## 2026-12-14: project work memory (`5c7372d..4a49dec`)

**What's new**
- `.everkeep/` in each project folder: work state, plan, decisions and a handoff log, shared by every coding agent, whether or not the companion is called (`skills/init-project.md`).
- `save`, `work-plan`, `decision`, `brief` and the wake-up read and write `.everkeep/` first; `session.md` only points to it.
- A second connector block, `everkeep:work-global`, so agents follow `.everkeep/` in projects without the `AGENTS.md` block.
- `memory check` looks at the working project's `.everkeep/` too.

**After updating**
- Run `SETUP.md` Step 4 ("Connect the agents") for each agent you use, to add the `everkeep:work-global` block (show the diff first).
- Type `init project` once in each project you work on, to add the `AGENTS.md` block and `.everkeep/`.

## 2026-11-24 to 2026-12-06: first releases (`..5c7372d`)

**What's new**
- The memory layout (`core/`, `diary/`, `projects/`), the setup wizard and the connector blocks for many agents.
- Skills: `save`, `diary`, `recall`, `decision`, `compact`, `git`, `new-skill`, `init-project`, then `learn`, `reflect`, `remind`, `memory-check`, `post-mortem`, `work-plan`, `brief`, `observe`, `auto-load`.
- Claude Code extras: the `everkeep-skills` plugin and the status line.
- English protocol files (the companion still talks in your language), dates from the system clock, a private-remote check before every push, Antigravity support.

**After updating**
- If you came from a setup older than 2026-12-06, check that `core/reminders.md` and `core/post-mortems.md` exist; the update lists them and copies them only after you agree.
