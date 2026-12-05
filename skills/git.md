# Skill: git

**Triggered by:** finishing `save`, `save diary`, `compact memory`, `log decision`; or the user types `commit memory` / `push memory`
**Scope:** **the memory root repo only** (the folder that contains `EVERKEEP.md`), never any other project's repo

## Steps
1. Check that the memory root is a git repo. If it isn't, stop without any message.
2. Run every command as `git -C <memory root> ...`, whatever the current working directory is.
3. Check `status`. If there is a conflict or anything odd, tell the user and don't commit.
4. `add` the changed files by name. Never run `add -A` blindly.
5. Commit with the message `memory: <short summary> [agent-name]`.
6. **Push only if the user asks** (`push memory`) or has given standing permission.
7. **Before every push, check that the remote is private.** Run this check on every push, even with standing permission, because a repo's visibility can change. Get the URL with `git -C <memory root> remote get-url <remote>`.
   - If it points at the Everkeep template (`github.com/khairulariffinhamzah/everkeep`), stop. Don't push. Tell the user to remove that remote (see `SETUP.md` → Step 5).
   - **GitHub remote:** run `gh repo view <owner>/<repo> --json visibility -q .visibility`. If `gh` gives any error (not installed, not signed in, or signed in to a different account that can't see the repo), ask GitHub without signing in: `curl -s -o /dev/null -w "%{http_code}" https://api.github.com/repos/<owner>/<repo>` (in PowerShell type `curl.exe`, not `curl`).
     - `PUBLIC`, or `200` from curl, means anyone can read the repo: **stop, don't push.** Tell the user, and offer two fixes: make the repo private on GitHub (Settings → Danger Zone → Change visibility), or switch to a different private repo. Push only after a new check says it's private.
     - `PRIVATE` or `INTERNAL`, or `404` from curl (private, or doesn't exist): continue. If the repo doesn't exist, the push fails and step 8 applies.
     - Anything else (e.g. `403` or `429` when GitHub's rate limit for signed-out requests is reached, or no network): the check didn't run. Don't push yet. Tell the user, and push only if they confirm the repo is private or a later check passes.
   - **Other hosts** (GitLab, Bitbucket, your own server), or the check can't run: ask the user once to confirm that the repo is private. Record the answer in `core/user.md` → "Accounts & tools" (e.g. "memory repo `gitlab.com/ali/memory` is private, confirmed YYYY-MM-DD"). Don't ask again for the same remote.
8. **If the push fails** (e.g. "Repository not found", 403, wrong account): don't retry over and over. Report the error, check the account in `core/user.md` → "Accounts & tools", and suggest pinning the account on the remote (e.g. `https://<account>@github.com/<account>/<repo>.git`). The local commit stays safe.

## Multiple devices
- **Option A, one memory across devices:** one private repo. Before waking up, `git pull --rebase`; after saving, commit + push. Don't use two devices at the same time without pulling first.
- **Option B, a separate memory per device:** each device has its own repo. **Never pull/merge from another device's repo**, or the memories get mixed. Share `skills/` only, one file at a time.
- Ask the user which option during git setup, and record it in `core/user.md` → "Accounts & tools".

## Don't
- Don't commit `.env` files or files that contain secrets.
- Don't use `--force`, `reset --hard` or rewrite history without the user's clear permission.
- Don't push to a public repo. This memory is private. Never skip the check in step 7.
