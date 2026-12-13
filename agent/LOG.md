# Agent log

Newest entry last. Each entry: date · item · outcome · what was learned · suggested next step.

## 2026-11-18 · setup

- Added `AGENTS.md`, `agent/BACKLOG.md`, this log and a tests workflow for pull requests.
- `main` is protected: changes go through pull requests, the `tests` check must pass, force-push and
  deletion are blocked, and nobody can bypass.
- Baseline: 46 tests pass (`python -m pytest -q`, Python 3.12).
- Next: the first weekly run takes backlog item 1.

## 2026-11-29 · Record the reviewer in `resolve_manual_review()`

- Outcome: draft pull request opened. `PaymentState` gains optional `resolved_by` and `resolved_at`;
  `resolve_manual_review()` sets them; `payment_states` gets two nullable columns, and `init_db()`
  adds them to databases created earlier. Tests: 46 -> 51, all pass. Codex review found that resolving on an older database failed before migration; `resolve_manual_review()` now calls `init_db()` itself.
- Learned: `resolved_by` was accepted but dropped, so the record could not say who decided. The
  pipeline writes a fresh `PaymentState` on every event, so a later event for the same payment
  clears the reviewer fields (and status); I left that behaviour alone.
- Next: backlog item 2, tests for `resolve_manual_review()` (the ValueError cases and the FC011
  UTC regression test are not covered yet).

## 2026-12-13 · README: tighten per the public-boundary checklist (not a backlog item)

- Documentation only, no code or test change. Both READMEs were cut in step under the owner's
  public-boundary checklist: implementation and deployment details were removed, and the three
  lessons keep the problem but not the fix.
- No backlog item matched, so nothing was ticked.
- Learned: a docs-only change still needs this log entry in the same pull request (`AGENTS.md`).
- Next: backlog item 1 is unchanged (now in draft pull request #3).
