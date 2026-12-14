# Skill: decision

**Triggered by:** `log decision`, `why did we choose ...`; or when a big choice is made in the conversation (offer to record it)
**Reads/Writes:** `<project>/.everkeep/decisions.md` when the project has `.everkeep/`; otherwise `projects/<name>.md` → "Decisions" section

A **technical** decision goes in `.everkeep/decisions.md`, so every agent working on the project sees it. A **personal** one (money, people, why the user cares) goes in `projects/<name>.md`, never in `.everkeep/`.

## Steps: record
1. Sum up the decision in one sentence and the reason in one sentence. Also mention the rejected alternatives, if any.
2. If the decision is really a **project rule** (e.g. "all UI text in Malay"), offer to write the rule in the project's `AGENTS.md` (ask permission). In Everkeep, record only the date and the **reason**, not the rule itself again.
3. Re-read the target file, then add this line:
   `- YYYY-MM-DD [agent-name] <decision> (reason: <...>; rejected: <...>)`
   In `.everkeep/decisions.md` append it at the **end** (the file is append-only, newest last). In `projects/<name>.md` add it at the **top** of the "Decisions" list.
4. If a new decision overrides an old one: in `.everkeep/decisions.md`, don't touch the old line, end the new one with `(replaces YYYY-MM-DD: <old decision in a few words>)`; in `projects/<name>.md`, mark the old line with `~~...~~ → replaced YYYY-MM-DD`. Never delete it.

## Steps: "why did we choose ...?"
1. Search `.everkeep/decisions.md` (if the project has one), then the project file's "Decisions" section, then the diary.
2. Answer with the date and the reason. If there is no record, tell the user.
