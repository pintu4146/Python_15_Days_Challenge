"""A shared entry point for HTTP input or a batch job."""
from sqlalchemy.orm import Session

from practice.core import check_measurement
from practice.repository import add_run


def record_run(session: Session, cell: str, delay_ns: int, passed: bool) -> int:
    # HTTP clients have already passed schema checks. A Python caller can bypass them.
    if check_measurement(delay_ns, passed) is not None:
        raise ValueError("some validation failed see stack trace")


    return add_run(session, cell, delay_ns, passed)
