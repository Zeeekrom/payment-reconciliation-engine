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

## 2026-12-13 · README: shorter (not a backlog item)

- Documentation only, no code or test change. Both READMEs were shortened in step.
- No backlog item matched, so nothing was ticked.
- Learned: a docs-only change still needs this log entry in the same pull request (`AGENTS.md`).
- Next: backlog item 1 is unchanged.

## 2026-12-31 · README: shorter and more exact (not a backlog item)

- Documentation only, no code or test change. Both READMEs were shortened in step, and claims were
  checked against the project's records: who wrote which part of the core, what the code check has
  actually stopped, how the weekly agent works, and that this snapshot does not yet carry the fixes
  for the two defects found by independent testing.
- The 2026-12-13 entry above was shortened.
- Next: backlog item 1 is unchanged; its pull request is waiting for the owner.

## 2026-12-31 · Follow-up on the reviewer record (same pull request, item 1)

- Outcome: `resolve_manual_review()` now rejects an empty or blank `resolved_by`, with tests. Before
  this, a review could still be settled with nobody named.
- Checked by running it: the reviewer and the time are stored, but a notice that arrives after the
  review still puts the payment back to review and clears both. That was already so before this pull
  request; it is now the first open item in the backlog.
- Next: keep a person's decision when a later notice arrives.

## 2026-12-31 · README: one-page poster (not a backlog item)

- Documentation only, no code or test change. A one-page poster in English and Chinese was added to
  `docs/`, and both READMEs link to it. Its text repeats what the READMEs already say.
- Next: unchanged, the first open backlog item.

## 2027-01-01 · README wording (not a backlog item)

- Documentation only, no code or test change. Both READMEs name the channel adapters and the decision
  rules under "What I built".
- Next: unchanged, the first open backlog item.
