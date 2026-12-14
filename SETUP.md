# Everkeep setup (a wizard your agent runs)

*User: open this folder in your coding agent and type **`setup`**. The agent runs the steps below.*

---

## Instructions for the agent

Run these steps one by one. Ask the user one question at a time, in the language they used to type `setup` (or the language they pick in question 4).

**Date and time:** whenever a step needs the date or time, get it from the system in the user's time zone (on Windows PowerShell `Get-Date`; avoid `TZ=...` with `date` in Git Bash, it returns UTC). Never guess from model memory: models often get the day wrong.

### Step 1: Questions

1. What is your AI companion's name? (e.g. Mira, Jarvis, Luna). This name is also the **call word**.
2. Your name, or what you'd like to be called?
3. Relationship style? (e.g. coding partner and friendly assistant / mentor / professional assistant / casual friend)
4. Conversation language? (e.g. English / Bahasa Melayu / mixed)
5. Time zone? (e.g. Asia/Kuala_Lumpur). Detect it from the system and just ask the user to confirm.

### Step 2: Fill in the placeholders

Before changing any file, note the template commit if this folder is a git clone of the template: `git rev-parse --short HEAD`. Step 6 records it, so `update everkeep` later knows which version the memory started from. (Downloaded as a ZIP: skip this.)

Replace the placeholders in **all** `.md` and `.json` files, except the `_dev/` folder. **Except `{{MEMORY_ROOT}}`:** leave it in the files in `connectors/` and fill it in only in the copy added to the agent's global instructions file or skill (Step 4). That way the memory folder can move to another computer without broken paths.

| Placeholder | Value |
|---|---|
| `{{AI_NAME}}` | answer 1 |
| `{{USER_NAME}}` | answer 2 |
| `{{RELATIONSHIP_STYLE}}` | answer 3 |
| `{{AI_NAME_LOWER}}` | answer 1 in lowercase, hyphens instead of spaces. Only in `connectors/ANTIGRAVITY-SKILL.md` |
| `{{SETUP_DATE}}` | today's date, `YYYY-MM-DD`, **from the system** |
| `{{MEMORY_ROOT}}` | full path of this folder **on this computer**, with `/` (e.g. `C:/Everkeep` or `/home/ali/everkeep`). Only in the connector block |

Then search for `{{` to make sure no placeholder is left (except `{{MEMORY_ROOT}}`, `{{AI_NAME_LOWER}}` and `{{AI_NAME}}` in the files in `connectors/`, plus `SETUP.md` and `_dev/`).

Also fill in the `<...>` parts of `core/identity.md`, `core/user.md` and `core/digest.md` (language, time zone, field, voice) from the answers. If the user did not answer something, leave the `<...>` as it is. Never make things up.

### Step 3: Record the setup

Create `diary/YYYY-MM-DD.md` with the first entry. Date and time come from the system; `[agent-name]` is the agent running the setup (e.g. `[claude-code]`, `[opencode]`), not the companion's name. Write the entry text in the conversation language (answer 4); the template below is in English only as an example:

```markdown
# Diary YYYY-MM-DD

### HH:MM [agent-name] Setup
**What happened:** <AI name> was born. User: <name>. Style: <style>. Memory root: <path>.
**Next:** connect the agents and test the call.
```

### Step 4: Connect the agents

1. Show the table in `connectors/README.md` and ask which agents the user uses.
2. For each chosen agent:
   - If its global instructions file exists, **make a backup** (`<file>.bak-everkeep`).
   - Show the text that will be added, and wait for the user to agree.
   - **Append** the block from `connectors/CONNECTOR.md` to the end of the file, with `{{MEMORY_ROOT}}` replaced by this folder's path on this computer. Never overwrite existing content.
   - If a `<!-- everkeep:start -->` block for **this** memory root is already there, update only that block. A block for another memory root belongs to another companion: leave it alone and add this one after it.
   - `CONNECTOR.md` has a second block, `<!-- everkeep:work-global:start -->` (project work memory, the same for every companion, no placeholders). Add it **once per file**: if the file already has that marker (for example from another companion), replace only what is between its markers, and only if it differs. It never goes inside the companion block.
3. For agents that only have a "Custom Instructions" box, give the user the text to paste themselves.
   - **Antigravity:** ask whether it runs natively or inside WSL, and which home folder it uses.
     - **Antigravity CLI (`agy`):** add both blocks to `~/.gemini/config/AGENTS.md` in that home folder (create it if missing; it is loaded in every session). See "Antigravity CLI" in `connectors/README.md`.
     - **Desktop app:** follow "Antigravity: if it doesn't know the name" in `connectors/README.md`. It may not read `~/.gemini/GEMINI.md`; if so, install the skill from `connectors/ANTIGRAVITY-SKILL.md` in the home folder it actually uses, with the path form it can read. Projects still get the work rules from their own `AGENTS.md` block (`init project`).
4. **Claude Code (optional):** offer to install the `everkeep-skills` plugin, the auto-trigger wrappers for the skills (see `plugins/everkeep-skills/README.md`).
5. **Claude Code (optional):** offer the status line that shows the last `save`, session size and today's diary (see `extras/statusline/README.md`). Install with `python extras/statusline/install.py`. If the user already has another status line, ask before using `--force`.

### Step 5: Git (optional, recommended)

Ask: "Do you want to keep your memory's history with git? It lets you undo if a file gets damaged."
If yes, run `git init` and make the first commit. **If this folder was cloned from the public Everkeep template repo**, remove or change `origin` (`git remote remove origin`) before any push, so personal memory is never sent to the public repo. The GitHub repo **must be private** if the user wants a cloud backup. If the user works on more than one computer, explain the options in `skills/git.md` → "Multiple devices" and record their choice.

### Step 6: Test

Ask the user to open a new session in a connected agent, from a different folder, and type the AI's name.
The test passes if the AI greets the user by name.
Then tell the user the next step for each project they work on: open the project folder and type `init project`. It adds the project's `AGENTS.md` and a shared work memory (`.everkeep/`), so every agent resumes the same work there, with or without the companion.

Finally, add the line `SETUP DONE: YYYY-MM-DD (template <sha>)` at the top of this file, with the commit noted in Step 2, so setup never runs twice. Without a commit, write `SETUP DONE: YYYY-MM-DD`.

---

## Another computer (existing memory)

The user already has Everkeep memory and wants to use it on another computer:

1. Get the memory folder onto the new computer: `git clone <the user's private repo>` (recommended), or copy the folder. **Only one copy per computer.**
2. Open that folder in the agent and type `setup`. The agent sees `SETUP DONE` at the top of this file (older setups may say `SETUP SELESAI`), so:
   - **Don't** ask the Step 1 questions or rewrite `core/`.
   - Run **Step 4 only** (connect the agents), with `{{MEMORY_ROOT}}` = the folder's path on this computer.
   - Optional: the Claude Code status line and plugin.
3. Follow `skills/git.md` → "Multiple devices": `git pull --rebase` before you start working, commit + push after `save`.
4. Test: open a new session from another folder and call the AI's name.

To bring an existing memory up to the latest template, type `update everkeep` (`UPDATE.md`). It never touches personal files.

## After setup

The list of skills is in `skills/README.md`. To add your own skill, type `new skill`.
