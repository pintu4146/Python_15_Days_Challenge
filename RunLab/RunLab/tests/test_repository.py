import pytest
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.storage import Base, Run, open_database
from practice.repository import add_run


@pytest.fixture
def engine(tmp_path):
    db = open_database(tmp_path / "drill.db")
    Base.metadata.create_all(db)
    try:
        yield db
    finally:
        db.dispose()


def test_id_and_data_before_commit(engine):
    with Session(engine) as session:
        key = add_run(session, "SRAM_A", 0, False)
        assert type(key) is int
        row = session.get(Run, key)
        assert (row.cell, row.delay_ns) == ("SRAM_A", 0)
        assert row.passed is False


def test_caller_can_rollback(engine):
    with Session(engine) as session:
        add_run(session, "SRAM_B", 12, True)
        session.rollback()
    with Session(engine) as session:
        assert session.scalar(select(func.count()).select_from(Run)) == 0


def test_separate_rows_survive_commit(engine):
    with Session(engine) as session, session.begin():
        first = add_run(session, "SRAM_C", 0, False)
        second = add_run(session, "SRAM_C", 8, True)
        assert first != second
    with Session(engine) as session:
        assert session.get(Run, first).passed is False
        assert session.get(Run, second).passed is True
