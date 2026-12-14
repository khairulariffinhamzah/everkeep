# Skill: update

**Triggered by:** `update everkeep` (Malay `kemas kini everkeep`)
**Reads:** the latest template (a temp clone), every system file of the memory   **Writes:** system files only (never `core/`, `diary/`, `plans/`, `projects/`), the first line of `SETUP.md`

Brings this memory up to the latest Everkeep template without losing anything personal or local.

## Steps
1. Follow `UPDATE.md` in the memory root step by step.
2. If this memory has no `UPDATE.md` yet, clone the template into a temp folder outside the memory (`git clone https://github.com/khairulariffinhamzah/everkeep.git <temp>`) and follow `UPDATE.md` from that clone.
3. With Python, the work is done by the template's `extras/update/update.py` (dry run first, then `--apply`). Without Python, use the manual fallback in `UPDATE.md`.

## Don't
- Don't apply without showing the dry run and getting a yes.
- Don't touch personal files, and don't leave conflict markers.
- Don't push. The commit goes through `git.md`.
