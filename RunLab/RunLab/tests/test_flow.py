"""Combine all three tracks against a disposable database."""
from fastapi.testclient import TestClient

from app.main import create_app


def test_create_fetch_and_reopen(tmp_path):
    db = tmp_path / "test.db"
    data = {"cell": "SRAM_01", "delay_ns": 0, "passed": False}
    with TestClient(create_app(db)) as client:
        created = client.post("/runs", json=data)
        assert created.status_code == 201, created.text
        key = created.json()["id"]
        assert type(key) is int
    with TestClient(create_app(db)) as client:
        fetched = client.get(f"/runs/{key}")
        assert fetched.status_code == 200
        result = fetched.json()
        assert result == {"id": key, **data}
        assert type(result["delay_ns"]) is int
        assert result["passed"] is False


def test_failed_validation_does_not_insert(tmp_path):
    with TestClient(create_app(tmp_path / "test.db")) as client:
        bad = {"cell": "SRAM_02", "delay_ns": False, "passed": 0}
        assert client.post("/runs", json=bad).status_code == 422
        assert client.get("/runs/1").status_code == 404
