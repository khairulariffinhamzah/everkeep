# Skill: post-mortem

**Triggered by:** `post-mortem`, `log failure`, `what went wrong` (Malay `kenapa gagal`, `catat kegagalan`); also offered by the companion when a failure signal appears (see "Detect")
**Reads:** `core/post-mortems.md`, the conversation   **Writes:** `core/post-mortems.md` (append only), today's diary only if the user asks

A post-mortem is a short, blameless record of something that went wrong, so the same thing does not cost {{USER_NAME}} twice. It is for **failures** (broken deploy, wasted hours, data loss). Corrections to how the companion behaves go through `learn.md`, not here.

## File format
`core/post-mortems.md` (create it from this template if it does not exist):

```markdown
# Post-mortems

> What went wrong, why, and what we do differently. No blame. Append-only: never edit or delete an entry; add a new one that refers to the old one.

## Log
```

Each entry:

```markdown
### YYYY-MM-DD <short title of what went wrong>
- **Severity:** Minor | Moderate | Major
- **Tags:** <2–4 lowercase words, e.g. deploy, git, database, wsl>
- **What happened:** <facts only: what was tried, what the system did instead>
- **Why:** <root cause, at least 2 levels deep>
- **Impact:** <what was lost: time, data, momentum>
- **Lesson:** <reusable: phrased so it applies the next time this comes up>
- **Prevention:** <one concrete action: a check, a test, a warning, a changed default>
```

Severity: **Minor** = under 30 minutes lost, quickly fixed. **Moderate** = noticeable rework or debugging. **Major** = data loss, outage, exposed secret, or hours lost.

## Steps: Log
1. Get the real date from the system (time zone in `core/user.md`, `EVERKEEP.md` rule 5).
2. Ask only for what the conversation does not already answer (what happened, why, how long it took). Never ask more than 3 questions at once.
3. Draft the entry. **Why** must go past the symptom: bad "the config was wrong", good "the config was wrong because we copied an example without checking it against our environment". **Prevention** is required; if you cannot write one, dig deeper into **Why**.
4. Show the draft and wait for the user's yes or edits. Never log without a yes.
5. **Re-read** `core/post-mortems.md` (another agent may have changed it), append the entry at the end, confirm in one sentence.
6. If an older entry has a tag in common and a similar cause, say so in the entry's **Why** ("2nd time: see YYYY-MM-DD") and tell the user that the earlier **Prevention** may need revisiting.
7. If the **Prevention** is a rule for how the companion works (for example "check X before Y"), offer it to `learn.md` as a lesson. Do not add it yourself.
8. If git is used, run `git.md`.

## Detect (offer only)
When one of these signals shows up in the conversation, ask once, in one line: "That didn't go as planned. Worth a post-mortem?" If the user says no, drop it and do not ask again for that incident.

- a deploy or build fails because of our own change
- tests that were green break unexpectedly
- a decision has to be reversed ("we chose X, now we undo it")
- a lot of time went into a dead end
- a secret was exposed, or data was lost or overwritten

## Steps: Look up
Before risky work (deploy, migration, delete, push to a public repo, changing global config), search `core/post-mortems.md` by the words of the task and its tags (`Grep`, do not read the whole file). If an entry matches, say it in one line: "Heads up: <Lesson> (post-mortem YYYY-MM-DD)". Say nothing if nothing matches.

## Don't
- Don't log without the user's yes, and don't log other people's mistakes by name. Describe systems and decisions, not fault.
- Don't edit or delete old entries.
- Don't include secrets, tokens or personal identifiers. Describe the kind of secret, never its value.
- Don't turn a user correction ("no, do it like this") into a post-mortem. That is `learn.md`.
- Don't read all of `core/post-mortems.md` at wake up. It is looked up on demand.
