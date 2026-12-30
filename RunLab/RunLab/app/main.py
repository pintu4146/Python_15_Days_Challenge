"""API wiring provided for the exercise. Start with practice/api.py."""
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy import text
from sqlalchemy.orm import Session
from .service import record_run
from app.service import record_run
from app.storage import Base, Run, open_database
from practice.api import RunInput, router


def create_app(db_path: Path = Path("runlab.db")) -> FastAPI:
    engine = open_database(db_path)

    @asynccontextmanager
    async def lifespan(app: FastAPI):
        Base.metadata.create_all(engine)
        try:
            yield
        finally:
            engine.dispose()

    app = FastAPI(title="RunLab", lifespan=lifespan)
    app.include_router(router)

    def get_session():
        with Session(engine) as session:
            yield session

    @app.get("/health")
    def health(session: Session = Depends(get_session)):
        session.execute(text("SELECT 1"))
        return {"status": "ok", "database": "connected"}

    @app.get("/runs/{run_id}")
    def read_run(run_id: int, session: Session = Depends(get_session)):
        row = session.get(Run, run_id)
        if row is None:
            raise HTTPException(404, "Run not found")
        return {"id": row.id, "cell": row.cell, "delay_ns": row.delay_ns, "passed": row.passed}

    @app.post("/runs", status_code=201)
    def create_run(payload: RunInput, session: Session = Depends(get_session)):
        values = payload.model_dump()
        if not {"delay_ns", "passed"} <= values.keys():
            raise HTTPException(501, "Complete practice/api.py first")
        try:
            with session.begin():
                key = record_run(session, **values)
        except NotImplementedError as exc:
            raise HTTPException(501, str(exc)) from exc
        return {"id": key, **values}

    return app


app = create_app()
