"""resolve_manual_review() records who decided and when (offline, temporary SQLite file)."""

import sqlite3
from datetime import datetime, timezone

import pytest

from app.core.db import get_connection, get_payment_state, init_db, upsert_payment_state
from app.core.events import PaymentState, PaymentStatus
from app.core.state_machine import resolve_manual_review


def _seed_review(db_path, payment_id="p1"):
    conn = get_connection(db_path)
    try:
        init_db(conn)
        upsert_payment_state(
            conn,
            PaymentState(
                payment_id=payment_id,
                status=PaymentStatus.NEEDS_REVIEW,
                source_event_ids=["e1", "e2"],
                last_updated=datetime.now(timezone.utc),
            ),
        )
    finally:
        conn.close()


def _load(db_path, payment_id="p1"):
    conn = get_connection(db_path)
    try:
        return get_payment_state(conn, payment_id)
    finally:
        conn.close()


def test_reviewer_and_time_are_returned_and_persisted(tmp_path):
    db = str(tmp_path / "t.db")
    _seed_review(db)
    before = datetime.now(timezone.utc)
    returned = resolve_manual_review("p1", "approve_success", "alice", db_path=db)
    stored = _load(db)
    for state in (returned, stored):
        assert state.status == PaymentStatus.RECONCILED_SUCCESS
        assert state.resolved_by == "alice"
        assert state.resolved_at is not None
        assert state.resolved_at.tzinfo is not None
        assert state.resolved_at >= before
        assert state.source_event_ids == ["e1", "e2"]
    assert stored.resolved_at == stored.last_updated


def test_approve_failed_records_reviewer(tmp_path):
    db = str(tmp_path / "t.db")
    _seed_review(db)
    resolve_manual_review("p1", "approve_failed", "bob", db_path=db)
    stored = _load(db)
    assert stored.status == PaymentStatus.RECONCILED_FAILED
    assert stored.resolved_by == "bob"


@pytest.mark.parametrize("reviewer", ["", "   "])
def test_blank_reviewer_is_rejected_and_nothing_changes(tmp_path, reviewer):
    db = str(tmp_path / "t.db")
    _seed_review(db)
    with pytest.raises(ValueError):
        resolve_manual_review("p1", "approve_success", reviewer, db_path=db)
    stored = _load(db)
    assert stored.status == PaymentStatus.NEEDS_REVIEW
    assert stored.resolved_by is None


def test_unreviewed_state_has_no_reviewer(tmp_path):
    db = str(tmp_path / "t.db")
    _seed_review(db)
    stored = _load(db)
    assert stored.resolved_by is None
    assert stored.resolved_at is None


def test_init_db_adds_columns_to_an_older_database(tmp_path):
    db = str(tmp_path / "old.db")
    raw = sqlite3.connect(db)
    raw.execute(
        "CREATE TABLE payment_states (payment_id TEXT PRIMARY KEY, status TEXT NOT NULL,"
        " source_event_ids TEXT NOT NULL, last_updated TEXT NOT NULL)"
    )
    raw.execute(
        "INSERT INTO payment_states VALUES ('p1', 'NEEDS_REVIEW', '[\"e1\"]', '2026-01-01T00:00:00+00:00')"
    )
    raw.commit()
    raw.close()
    # No init_db() first: resolving must migrate the older schema itself.
    resolve_manual_review("p1", "approve_success", "carol", db_path=db)
    stored = _load(db)
    assert stored.status == PaymentStatus.RECONCILED_SUCCESS
    assert stored.resolved_by == "carol"


def test_init_db_is_idempotent_on_older_database(tmp_path):
    db = str(tmp_path / "old2.db")
    raw = sqlite3.connect(db)
    raw.execute(
        "CREATE TABLE payment_states (payment_id TEXT PRIMARY KEY, status TEXT NOT NULL,"
        " source_event_ids TEXT NOT NULL, last_updated TEXT NOT NULL)"
    )
    raw.commit()
    raw.close()
    conn = get_connection(db)
    try:
        init_db(conn)
        init_db(conn)
    finally:
        conn.close()
