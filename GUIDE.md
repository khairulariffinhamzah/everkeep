# Everkeep user guide

**English** · [Bahasa Melayu](GUIDE.ms.md)

This guide walks you through Everkeep from the first setup to everyday use. The [README](README.md) is the short version; the full command list is in `skills/README.md`.

The examples use a companion called **Mira** and a user called **Ali**. Use your own names.

---

## 1. What you need

- A coding agent that can read and write files: Claude Code, OpenCode, Antigravity, Codex, Pi and others.
- **Git** (recommended): keeps your memory's history and lets you use it on more than one computer.
- **Python 3** (optional): used by `update everkeep` and the Claude Code status line. Without it, the update has a manual path.

## 2. Setup (once, about 5 minutes)

1. Put the folder in a permanent place and keep only one copy:
   ```
   git clone https://github.com/khairulariffinhamzah/everkeep ~/everkeep
   ```
   Any folder name works (`C:\Everkeep`, `~/mira`, ...). Choose it before setup: setup writes this path into each agent's settings.
2. Open the folder in your coding agent and type **`setup`**.
3. Answer five questions: your AI's name (this is also the word that wakes it), your name, the relationship style, the language, and your time zone.
4. The agent then:
   - fills in your answers across the memory files;
   - adds two short blocks to the global instructions file of each agent you use (for example `~/.claude/CLAUDE.md`). It shows the text and backs up the file before writing. One block wakes your companion; the other tells every agent how to use project work memory;
   - offers to make the memory a **private** git repo. Never push your memory to a public repo;
   - asks you to test.
5. **Test:** open a new session in any connected agent, from a different folder, and type `Mira`. The test passes if Mira greets you by name.

## 3. A typical day

```
> Mira
Hi Ali, Mira here.
- Last session: yesterday in OpenCode, kedai-kek. Order form done.
- Next: the WhatsApp button.
- Reminder: send the invoice to Siti (due tomorrow).
Carry on with the WhatsApp button?

> yes, let's do it
  ... you work as usual ...

> save
Saved. kedai-kek/.everkeep/state.md: Next = test the button on mobile.
Session and log updated.
```

- **Waking up** reads who Mira is, who you are, where you stopped, your reminders, and the current project — from one small cache (`core/digest.md`), so it is fast and cheap. You get a short brief (at most 8 lines). Type `skip brief` if you only want one line.
- **Saving** writes project progress into the project's `.everkeep/` folder and personal context into the memory. Mira also offers to save when you say goodbye, switch projects or finish a big task.
- Commands in your own language work too (for example Malay `simpan`, `tolong ingat`).

## 4. Projects

### Set up each project once: `init project`

Open the project folder in your agent and type **`init project`**. The agent shows a draft and waits for your yes. It creates:

| File | What it is |
|---|---|
| `AGENTS.md` | Project rules every agent reads (stack, build and test commands, code style), plus a short work-memory block |
| `CLAUDE.md` | One line, `@AGENTS.md`, so Claude Code reads the same rules |
| `.everkeep/state.md` | Where the work stands: now, next, blockers, don't forget |
| `.everkeep/plan.md` | The task checklist |
| `.everkeep/decisions.md` | Technical choices and why |
| `.everkeep/log.md` | A handoff log, one entry per save, tagged with the agent's name |

Whether `.everkeep/` goes into the project's git depends on the repo:

| Project repo | `.everkeep/` |
|---|---|
| Private, or no remote | Committed: the work state travels with the code |
| Public | Ignored: notes stay on your computer |
| Team repo | Plan and decisions committed; state and log stay local |

### Switching agents

Save in Claude Code, open the same folder in OpenCode, Antigravity, Codex or Pi, and the new agent carries on from `.everkeep/state.md`. You don't have to call Mira for this: the project's `AGENTS.md` (and the global block setup installed) tells every agent to read and save there. Calling Mira adds the personal layer: who you are, reminders, diary.

Saving never commits the project. Commit when you choose to.

### Using an agent that isn't listed

Everkeep is plain markdown, so most coding agents can use it, including ones not listed in the README.

**Project work** usually needs nothing extra. If the agent reads `AGENTS.md` in the project folder (most do), it follows the work-memory block that `init project` added: it reads `.everkeep/state.md` and saves there.

**Calling your companion** needs the agent connected once:

1. **Find its global instructions file.** Look in the agent's docs for "global rules", "global instructions" or a "Custom Instructions" / "System Prompt" box. If you're not sure, ask the agent: "list the instruction files you loaded, and your home folder". Don't guess: some agents ignore files that look right.
2. **Add the two blocks** from `connectors/CONNECTOR.md`: the companion block and the `everkeep:work-global` block, with your AI's name and the memory path filled in. The easiest way: in an agent that is already connected, call Mira and say "connect Everkeep to <agent>; its global file is <path>". Mira fills in the blocks, shows the diff and backs up the file before writing. For an agent with only a settings box, paste the filled-in text yourself.
3. **If the agent can only read its working folder**, allow the memory folder in its settings or with its flag (for example Gemini CLI's `--include-directories`).
4. **If the agent runs inside WSL**, put the blocks in the Linux home folder (`/home/<user>`), and write the memory path as `/mnt/c/...`.
5. **Test** in a new session, from an empty folder: type `Mira`. It passes if the agent reads `EVERKEEP.md`, greets you with a short brief, and the memory has no new changes (`git status` in the memory folder).

## 5. Remembering things

| Type | What happens |
|---|---|
| `remember I prefer short answers` | Stores one lasting fact about you |
| `do you remember the payment bug?` | Searches the diary and project notes |
| `remind me to renew the domain on 3 March` | Kept in `core/reminders.md`, mentioned when you wake Mira near the date |
| `log decision` | Records a choice between options, and why |
| `save diary` | Writes today's diary entry (append-only) |
| `reflect` | Looks back over the diary: weekly review, stale facts, monthly summary. Offered every 7 days |
| `what did you learn` / `forget that` | Shows or removes what Mira learned from your corrections |

When Mira learns something from your corrections on its own, it asks before keeping anything big, and never keeps a guess without checking with you. Passwords, keys and other secrets are never stored.

## 6. Plans

When you and your agent agree on a plan, type **`copy plan`**. It becomes a checklist in `.everkeep/plan.md`. After a context reset or in another agent, type **`resume plan`** to carry on from the first unticked task.

## 7. Keeping the memory healthy

- `memory check`: a read-only health check (leftover placeholders, file sizes, secrets, git remote, broken paths, connector blocks).
- `compact memory`: trims files that grew too long by moving old parts to the diary. It shows a summary and waits for your yes before writing. (It also runs by itself when `core/session.md` passes 150 lines.)
- `commit memory` / `push memory`: saves history in git. Push goes only to a private repo.

## 8. More than one computer

1. On the new computer, clone your **private** memory repo (one copy per computer).
2. Open it in your agent and type `setup`. The agent sees setup is already done and only connects the agents on this computer.
3. Pull before you start working, push after you save.

## 9. Updating Everkeep

Type **`update everkeep`**. The agent:
1. downloads the latest template into a temp folder;
2. shows what would change, with a diff for each file, and what's new from `CHANGELOG.md`;
3. waits for your yes, then writes the changes.

Your personal files (`core/`, `diary/`, `plans/`, `projects/`) are never touched, and your own edits to skills are kept. If you and the template changed the same lines, the agent shows both versions and you choose. Afterwards, do what the "After updating" list says (for example, refresh a connector block).

Memory set up before 2026-12-14 doesn't know `update everkeep` yet: paste the sentence from the README's "Updating Everkeep" section once.

## 10. When something goes wrong

| Problem | What to do |
|---|---|
| The agent doesn't know Mira's name | Open a **new** session (instructions load at the start). Still unknown? Ask: *"List every instructions file you have loaded, with paths, and tell me your home folder."* Then add the block to the file it really reads: `connectors/README.md` lists the locations per agent |
| A small or cheap model skips steps | Say: *"Mira, read EVERKEEP.md"* |
| The agent runs inside WSL | It has its own Linux home (`/home/<user>`): connect it there, using the `/mnt/c/...` path to the memory |
| Antigravity | The CLI (`agy`) reads `~/.gemini/config/AGENTS.md`; the desktop app may need a skill. See `connectors/README.md` |
| Another agent doesn't continue your work | Check the project has `.everkeep/` (type `init project`), and that you saved before switching |
| You moved or renamed the memory folder | Open the new folder and type `setup` to reconnect the agents with the new path |
| The update shows a conflict | Nothing is written for that file until you choose. Pick your version, the template's, or a mix |
| The memory feels slow or long | `compact memory` |

## 11. Privacy

- Your memory is private: keep it in a private repo or only on your computer.
- Personal facts stay in the memory folder. Project files (`AGENTS.md`, `.everkeep/`) hold work only.
- No secrets anywhere: API keys and passwords stay in your password manager or `.env`.
