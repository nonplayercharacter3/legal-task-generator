# AGENTS.md

For any coding agent that does not read `CLAUDE.md` by itself. Read these, in this order, before doing anything:

1. `docs/overview.md`: the high-level picture.
2. `CLAUDE.md`: the project rules. They apply to every agent, not only Claude. Its "Now" section is history;
   for the current state trust the next file.
3. `docs/autopilot/STATE.md`: where things stand today, what is running, what is next.

Rules that matter most:

- The main checkout is in live use. An unattended loop (`scripts/autopilot.sh`) and its batch jobs write under
  `runs/` and commit to `main`. Do not edit, commit, clean up or switch branches there. Modified files under `runs/`
  are a running job's output: leave them alone.
- Code changes go in your own worktree and branch (`git worktree add ../ltg-wt/<branch> -b <branch> main`), then a
  pull request into `main`. Do not merge it yourself.
- No AI attribution lines in commits or pull requests.
- Never commit secrets, `calls.jsonl`, solver traces, logs, or any text from the LAB benchmark.
- `runs/` (full output), `runs/m6/`, `runs/lab_sample/`, `inbox.md` and `HANDOFF.md` exist only on the owner's
  laptop and are not in git.
