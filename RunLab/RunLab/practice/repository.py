"""Exercise 3. Run python -m pytest -q tests/test_repository.py -x"""
from sqlalchemy.orm import Session

from app.storage import Run


def add_run(session: Session, cell: str, delay_ns: int, passed: bool) -> int:
    """Insert one Run and return the assigned integer primary key.

    Use the provided session. The caller owns commit, rollback and close.
    Think about how to receive a generated key before committing.
    """
    # this will create more rows adding individual
    session.add(cell)
    session.add(delay_ns)
    session.add(passed)
    session.commit()
    #raise NotImplementedError("Implement add_run in practice/repository.py")
