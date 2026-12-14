# Skills

Each skill is **one markdown file of steps**. Any agent can read and follow it without a plugin system. Claude Code can also install the auto-trigger wrappers in `plugins/everkeep-skills/`.

| File | Triggered by | Result |
|---|---|---|
| `save.md` | `save`, `remember ...` | Updates the project's work memory (`.everkeep/`), `core/session.md`, the personal project notes and the user |
| `diary.md` | `save diary` | Today's diary entry |
| `recall.md` | `do you remember ...`, `when did we ...` | Searches the diary/projects and tells the story back |
| `decision.md` | `log decision`, `why did we choose ...` | Logs the decision in `.everkeep/decisions.md` (technical) or the project file (personal) |
| `learn.md` | step of every `save`; `what did you learn`, `forget that` | Learns from the user's corrections, dates every fact, proposes skill fixes |
| `reflect.md` | `reflect`, `weekly review`; offered at wake up every 7 days | Looks back over the diary: weekly review, promotes facts, flags stale ones, proposes new skills, writes monthly summaries |
| `remind.md` | `remind me ...`, `reminders`, `done reminder ...`; read at every wake up | Keeps promises and reminders in `core/reminders.md` and mentions the due ones when the user wakes the companion |
| `post-mortem.md` | `post-mortem`, `log failure`, `what went wrong`; offered when something fails | Blameless failure log in `core/post-mortems.md` (what, why, lesson, prevention); looked up before risky work |
| `work-plan.md` | `copy plan`, `append plan`, `resume plan`; offered after a plan is approved; read at wake up | Turns an approved plan into a checklist in the project's `.everkeep/plan.md` (or `plans/<project>.md` without one), works through it task by task, and resumes it after a context reset, in any agent |
| `brief.md` | `brief`, `skip brief`; the greeting at every wake up | Short "where are we" (at most 8 lines): last session, active project, plan progress, due reminders, idle projects. Read-only |
| `observe.md` | `survey`, `survey all`, `investigate <target>`, `audit` | Read-only inspection of the project in the working folder at three depths (overview, one area or bug, full audit). Never edits or runs code without a yes |
| `auto-load.md` | `auto-load`, `uninstall auto-load`, `auto-load status` | Claude Code only: installs a `SessionStart` hook so the companion wakes by itself, in the memory folder only or in every session. Shows the exact settings change and waits for a yes; reversible |
| `memory-check.md` | `memory check` | Read-only health check: placeholders, sizes, secrets, git remote, broken paths, wiring, connector blocks, template record |
| `compact.md` | `compact memory`, or `session.md` over 150 lines | Summarises and moves old details out |
| `git.md` | after every save (if git is used), `commit memory`, `push memory` | Commits the memory |
| `new-skill.md` | `new skill` | Creates a new skill file |
| `update.md` | `update everkeep` | Updates the memory to the latest template (`UPDATE.md`): dry run first, three-way merge that keeps local edits, personal files never touched |
| `init-project.md` | `init project` | Creates `AGENTS.md` + `CLAUDE.md` (`@AGENTS.md`) and the work memory `.everkeep/` in the project (committed or ignored by the repo's visibility), and the Everkeep project file |

Commands in the user's own language are understood too (e.g. Malay `simpan`, `simpan diari`, `kau ingat tak`).

## Skill file format

```markdown
# Skill: <name>
**Triggered by:** <standard English phrase> (phrases with the same meaning in other languages are accepted too)
**Reads:** <files>   **Writes:** <files>

## Steps
1. ...

## Don't
- ...

## Level History
- YYYY-MM-DD v2: <what changed and why> [agent]
```

`## Level History` is optional. `learn.md` adds it the first time a skill is improved (the original file is v1).
