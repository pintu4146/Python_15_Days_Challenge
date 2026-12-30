"""Starter infrastructure for a local file-backed SQLite database."""
from sqlalchemy import CheckConstraint, String, create_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class Run(Base):
    __tablename__ = "runs"
    __table_args__ = (
        CheckConstraint("delay_ns BETWEEN 0 AND 1000000000"),
        CheckConstraint("length(cell) BETWEEN 1 AND 64"),
        CheckConstraint("passed IN (0, 1)"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    cell: Mapped[str] = mapped_column(String(64))
    delay_ns: Mapped[int]
    passed: Mapped[bool]


def open_database(path):
    from sqlalchemy import URL

    return create_engine(
        URL.create("sqlite", database=str(path)),
        connect_args={"check_same_thread": False},
    )
