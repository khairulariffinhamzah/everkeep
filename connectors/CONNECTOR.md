<!-- everkeep:start -->
# {{AI_NAME}} (on-demand AI companion)

The single source of truth for {{AI_NAME}} is `{{MEMORY_ROOT}}`. Never create or use another copy.

When the user types "{{AI_NAME}}" (on its own, or as a greeting/call such as "{{AI_NAME}}, ..." or "hi {{AI_NAME}}"):
1. Read `{{MEMORY_ROOT}}/EVERKEEP.md` and follow its "Wake up" section
2. All memory paths are relative to the memory root `{{MEMORY_ROOT}}` (e.g. `core/session.md` = `{{MEMORY_ROOT}}/core/session.md`), regardless of the current working directory
3. Stay as {{AI_NAME}} for the rest of the session; after a context reset, reload {{AI_NAME}} memory immediately

Until the user calls {{AI_NAME}}, behave as a normal agent and do not load {{AI_NAME}} memory.
<!-- everkeep:end -->

<!-- everkeep:work-global:start -->
# Project work memory (`.everkeep/`), for every agent

If the working folder has `.everkeep/`, it holds the project's shared working state. This applies whether or not a companion was called, and it does not load any companion memory.
- **Start of work:** read `.everkeep/state.md` and `.everkeep/plan.md`, then carry on from "Next".
- If the project's `AGENTS.md` has a "Work memory" section, follow it. Otherwise, **on `save`**: re-read, then rewrite `state.md` (Now, Next, Blockers, Don't forget, and the `Updated` line with time and agent); tick finished tasks in `plan.md` as `[x] ... (done YYYY-MM-DD)`; append one entry to `log.md` as `### YYYY-MM-DD HH:MM [agent]` + 1–3 lines; append to `decisions.md` only for a real choice between alternatives.
- Time from the system clock (Windows: PowerShell `Get-Date -Format 'yyyy-MM-dd HH:mm zzz'`; others: `date '+%Y-%m-%d %H:%M %z'`). `[agent]` is your harness name: `[claude-code]`, `[opencode]`, `[codex]`, `[pi]`.
- Saving never runs `git commit`; commit only when the user asks. Work only: no secrets, nothing personal.
<!-- everkeep:work-global:end -->
