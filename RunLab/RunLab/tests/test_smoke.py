from fastapi.testclient import TestClient
import sys
import os

print("Current working directory:", os.getcwd())
print("Python executable:", sys.executable)
print("Module name:", __name__)
print("Package name:", __package__)

print("Module search paths:")

for path in sys.path:
    print(path)
from app.main import create_app


def test_health_checks_database(tmp_path):
    with TestClient(create_app(tmp_path / "local.db")) as client:
        assert client.get("/health").json() == {"status": "ok", "database": "connected"}


def test_docs(tmp_path):
    with TestClient(create_app(tmp_path / "docs.db")) as client:
        assert client.get("/docs").status_code == 200
        assert "/runs" in client.get("/openapi.json").json()["paths"]


def test_missing_run(tmp_path):
    with TestClient(create_app(tmp_path / "empty.db")) as client:
        assert client.get("/runs/999").status_code == 404
