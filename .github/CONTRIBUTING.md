# Contributing to Everkeep

Thanks for helping. This repo is the **public template**; your own memory lives in your private copy.

## Conventions
- **English** for docs, skill files, code comments and commit messages. The Malay README is `README.ms.md`; keep it in step with `README.md`.
- **No personal data.** Template files use placeholders (`{{AI_NAME}}`, `{{USER_NAME}}`, `{{SETUP_DATE}}`, `{{MEMORY_ROOT}}`). Never commit real names, paths, dates, diary entries, secrets or tokens.
- **Skills are plain markdown.** A new skill needs `skills/<name>.md`, a row in `skills/README.md`, a keyword in the table in `EVERKEEP.md`, and (optional) a Claude Code wrapper in `plugins/everkeep-skills/skills/<name>/SKILL.md`.
- **Changelog:** a change users must act on (a new connector block, a step to run in each project) gets a line in the top entry of `CHANGELOG.md`, under "After updating". `update everkeep` shows these to users.
- **Paths:** only the connector blocks hold a full memory path. Everything else stays relative to the memory root.

## Before opening a pull request
1. Search your diff for personal strings (your name, your home folder, your memory root).
2. Test in a **clean clone** with a fake setup (a made-up name, for example "Mira") and check that no `{{` is left except the allowed ones listed in `SETUP.md`.
3. Say what you tested, and what you could not test, in the PR description.
