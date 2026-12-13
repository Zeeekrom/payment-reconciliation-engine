# Agent log

Newest entry last. Each entry: date · item · outcome · what was learned · suggested next step.

## 2026-11-18 · setup

- Added `AGENTS.md`, `agent/BACKLOG.md`, this log and a tests workflow for pull requests.
- `main` is protected: changes go through pull requests, the `tests` check must pass, force-push and
  deletion are blocked, and nobody can bypass.
- Baseline: 46 tests pass (`python -m pytest -q`, Python 3.12).
- Next: the first weekly run takes backlog item 1.

## 2026-12-13 · README: tighten per the public-boundary checklist (not a backlog item)

- Documentation only, no code or test change. Both READMEs were cut in step under the owner's
  public-boundary checklist: retry limits, the outcome list, the confirm-twice rule, deployment
  credentials and secret scanning were removed, and the three lessons keep the problem but not the fix.
- No backlog item matched, so nothing was ticked.
- Learned: a docs-only change still needs this log entry in the same pull request (`AGENTS.md`).
- Next: backlog item 1 is unchanged.
