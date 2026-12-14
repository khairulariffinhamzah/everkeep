# Connectors: where to put the `CONNECTOR.md` text for each agent

Each agent has its own global instructions file. Append the blocks in `CONNECTOR.md` to the end of that file. Never overwrite existing content.

`CONNECTOR.md` holds **two** blocks:
- `everkeep:start` … `everkeep:end`: wakes **this** companion by name. One per companion; a file can hold several (for example two companions on one computer).
- `everkeep:work-global:start` … `end`: the project work memory rules (`.everkeep/`) for every agent, called or not. The same for every companion and with no placeholders, so it goes in **once per file**.

> ⚠️ **Paths change.** Agents move these files between versions. Rows marked ✅ were tested in November 2026; check the others against the agent's current docs.

| Agent | Global instructions file | Status |
|---|---|---|
| Claude Code (CLI, VS Code, JetBrains) | `~/.claude/CLAUDE.md` | ✅ tested |
| Claude Desktop: **Code** tab | `~/.claude/CLAUDE.md`, same file as Claude Code | ⏳ should work, to be tested |
| Claude Desktop: **Cowork** tab | Cowork's own memory (see the Claude section below) | ⏳ to be tested |
| Claude Desktop / claude.ai: **Chat** tab | Project instructions or personal preferences + a file system connector | ⚠️ limited, see below |
| OpenCode | `~/.config/opencode/AGENTS.md` | ✅ tested (setup + wake-up, Nov 2026) |
| Antigravity (desktop app) | a **skill** `~/.agents/skills/<ai-name>/SKILL.md` (see "Antigravity" below); `~/.gemini/GEMINI.md` (Global Rules) on versions that still read it | ✅ wake-up tested via the skill (Dec 2026, workspace inside the home folder). `GEMINI.md` worked in Nov 2026 but was **not read** by a later setup |
| Antigravity CLI (`agy`) | `~/.gemini/config/AGENTS.md` (global rules, loaded in every session) | ✅ wake-up and work-global block tested (agy 1.3.3, WSL, Dec 2026) |
| Gemini CLI | `~/.gemini/GEMINI.md`, same file as Antigravity | ⚠️ **being replaced by Antigravity CLI** (free and Google One accounts were moved on 2026-06-18, per its docs); free accounts were also rejected earlier ("IneligibleTierError", Nov 2026): use Antigravity |
| Codex CLI | `~/.codex/AGENTS.md` | ⏳ to be tested |
| PiG (Pi-based) | `~/.pig/agent/AGENTS.md` (PiG never reads `~/.pi`) | ✅ work-global block and project `AGENTS.md` tested (Dec 2026); wake-up not tested |
| Cline | Global Rules folder (in Cline's settings) | ⏳ to be tested |
| Roo Code / Kilo Code | `~/.roo/rules/` / `~/.kilocode/rules/` | ⏳ to be tested |
| Aider | `~/.aider.conf.yml` → `read: [<memory root>/connectors/CONNECTOR.md]` (a filled-in copy) | ⏳ to be tested |
| Other agents | the "Custom Instructions" / "System Prompt" box in settings | paste by hand |

**WSL:** use the same Windows folder through `/mnt/c/...` (e.g. `/mnt/c/Everkeep`). Never make a second copy inside Linux. If the user works in both Windows and WSL, write both paths in the connector block. **An agent that runs inside WSL has its own Linux home (`/home/<user>`), not `C:\Users\<name>`:** files you write in the Windows home are invisible to it. Put its connector in the home it actually uses.

`~` = the user's home folder (Windows: `C:\Users\<name>`). On Windows, most agents use `C:\Users\<name>\.claude`, `C:\Users\<name>\.gemini` and so on.

## Antigravity: if it doesn't know the name

Antigravity may run natively (Windows, macOS, Linux) or inside WSL, and some versions no longer read `~/.gemini/GEMINI.md`. Don't guess where it looks. Find out first:

1. Open a **new** conversation (rules and skills are loaded when a conversation starts).
2. Ask Antigravity: *"Don't do any other work. List every rules / AGENTS.md / GEMINI.md / plugin / skill file you have loaded, with full paths. Tell me your home folder and user name. Can you read `<memory root>/EVERKEEP.md`? Show its first 3 lines."* (In WSL the Windows path `C:/Everkeep` is `/mnt/c/Everkeep`.)
3. If your connector is not in the list, create a **skill** in the home folder it reported: copy `ANTIGRAVITY-SKILL.md` to `<its home>/.agents/skills/<ai-name>/SKILL.md`, with the AI's name, its lowercase form (for the skill `name`) and the memory root filled in. Use the path form Antigravity can read (`/mnt/c/...` in WSL). Skills are listed by name and description at the start of every conversation, so the skill wakes the companion even when no rules file is read.
4. Open another new conversation, type the AI's name and check that it reads `EVERKEEP.md` and greets you.

Don't leave a skill in a home folder Antigravity doesn't use. It does nothing there.

In the Antigravity CLI docs, `.agents/skills/` is a **workspace** folder, searched from the working folder up to the root of the git repo, and not a global path. If the desktop app works the same way (not tested), a skill in `~/.agents/skills/` is found only when the workspace is inside the home folder and not inside a git repo. The CLI does not load it at all (next section).

## Antigravity CLI (`agy`), the successor of Gemini CLI

Tested with agy 1.3.3 in WSL (Dec 2026), plus its built-in `agy-customizations` docs. Check against the current docs if your version is newer.

- **Global root:** `~/.gemini/config/`. Global rules: `~/.gemini/config/AGENTS.md` or `GEMINI.md`, and `~/.gemini/config/rules/*.md`; they are loaded in every session. Global skills: `~/.gemini/config/skills/<name>/SKILL.md`. `~/.gemini/GEMINI.md` and `~/.agents/skills/` are **not** global paths for agy 1.3.3.
- **Connector:** put the `everkeep:work-global` block from `CONNECTOR.md` in `~/.gemini/config/AGENTS.md` (create it if missing). Tested: with it, agy read `.everkeep/state.md`, and on `save` it rewrote `state.md`, ticked `plan.md` and appended a `[antigravity]` log entry, without committing. Without it, agy found `.everkeep/` by itself but had no save rules. The companion block goes in the same file, above it, with the memory root in the path form agy can read (`/mnt/c/...` in WSL). Tested: typing the AI's name woke the companion; it read the memory root outside the workspace and gave the wake-up brief.
- **Instructions:** project `AGENTS.md` / `GEMINI.md` work the same. Limits: 24 KB per rules file, about 20,000 tokens for all rules together.
- **Skills:** workspace skills moved from `.gemini/skills/` to `.agents/skills/` (searched up to the repo root).
- **Folders outside the workspace:** there is no `--include-directories` flag. Access is off by default (`allowNonWorkspaceAccess` in `~/.gemini/antigravity-cli/settings.json`). It is a global setting that opens every folder to every session, so don't turn it on only to reach the memory root: in the test, agy read `EVERKEEP.md` and `core/` outside the workspace with it left off.
- **Install:** Windows `irm https://antigravity.google/cli/install.ps1 | iex`; Linux/macOS `curl -fsSL https://antigravity.google/cli/install.sh | bash`. WSL is not documented.
- If the name is still not known, use the check in the section above (list the loaded files, home folder, and whether it can read `EVERKEEP.md`).

## Project work memory across agents

Calling the companion is not needed for agents to share **project work**. `init project` puts a `.everkeep/` folder (state, plan, decisions, handoff log) in the project and a short `everkeep:work` block in its `AGENTS.md`. Any agent that reads `AGENTS.md` (Codex, OpenCode, Cursor, Antigravity, Pi and others; Claude Code through `CLAUDE.md` → `@AGENTS.md`; Gemini CLI through `GEMINI.md` → `@AGENTS.md`) then:
1. reads `.everkeep/state.md` and `.everkeep/plan.md` when a session starts;
2. on `save`, rewrites `state.md`, ticks `plan.md`, and appends to `decisions.md` and `log.md` tagged with its own name (`[codex]`, `[opencode]`, ...).

So work saved in Claude Code is picked up by OpenCode, Codex or Pi in the same folder, and back. The `everkeep:work-global` block in `CONNECTOR.md` puts the same rules in each agent's global file, as a fallback for projects whose `AGENTS.md` lacks the block. It is self-contained (it doesn't point at any memory's `skills/`), so it works whichever companion is installed, and it is added once per file. Tested in Dec 2026: with only the global block, Claude Code, OpenCode and PiG saved to `.everkeep/` in the right format without committing; without it, an agent that found `.everkeep/` by itself wrote its own log format and tried to commit. Each harness's own memory (Claude Code's auto memory and plan folder, Codex memories, and so on) keeps working but is private to that harness: the block tells agents to keep project state in `.everkeep/` instead.

Whether `.everkeep/` is committed depends on the project repo: private or local → committed (the state travels with the code); public → ignored; team repo → plan and decisions committed, state and log ignored. Details: `skills/init-project.md`.

> Check which file your agent actually reads before relying on this (the list above changes often). Setups made before Dec 2026 don't have the work-global block: run `setup` → "Another computer" (step 4 only) on each computer to add it.

## Claude: which files are read

### Claude Code (CLI, IDE, Code tab in Claude Desktop)
For **project** rules, Claude Code reads:
1. `CLAUDE.md` (the main file; also searched upwards through parent folders)
2. `AGENTS.md`, **only as a fallback** when there is no `CLAUDE.md` (since v2.1.277; can be changed in `/config` → "Project instructions")

That is why `init project` always creates a `CLAUDE.md` containing `@AGENTS.md`:
- Older versions, the first session after an install/upgrade, and some setups (Bedrock, Vertex, gateways) only read `CLAUDE.md`.
- **If `CLAUDE.md` exists but does not reference `@AGENTS.md`, `AGENTS.md` is ignored.**
- The import does not make `AGENTS.md` load twice.

For **Everkeep**, the connector block goes in `~/.claude/CLAUDE.md` (global), so the companion can be called from any folder. The Code tab in Claude Desktop shares the same settings as the CLI.

### Claude Desktop: Cowork tab
Cowork has its own memory folder with a separate `CLAUDE.md`, not `~/.claude/CLAUDE.md`. Suggested (untested): paste the `CONNECTOR.md` block into Cowork's memory/instructions, and give Cowork access to the Everkeep folder.

### Claude Desktop / claude.ai: Chat tab
Chat does not read files on your computer by itself. Everkeep can only work if:
1. A file system connector (MCP) is installed and given access to the Everkeep folder, **and**
2. The `CONNECTOR.md` block is pasted into the Project instructions or personal preferences.

Otherwise, use the Code tab or Claude Code for work that needs Everkeep memory.

## Notes

- **Agents with your own API key** (Cline, Roo, Kilo, Aider, OpenCode and others): Everkeep does not depend on the model. As long as the model can read and write files through the agent, the memory works.
- **Small or cheap models** may skip steps in the protocol. If that happens, say it directly: "{{AI_NAME}}, read EVERKEEP.md".
- The `<!-- everkeep:start -->` / `<!-- everkeep:end -->` markers let setup and update scripts find this block without touching anything else.
