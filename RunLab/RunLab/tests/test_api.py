"""Only the preview router is mounted. No SQLAlchemy connection required."""
import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

from practice.api import router


@pytest.fixture
def client():
    api = FastAPI()
    api.include_router(router)
    with TestClient(api) as test_client:
        yield test_client


@pytest.mark.parametrize("delay,passed", [(0, False), (1, True), (1_000_000_000, False)])
def test_preview_preserves_values_and_types(client, delay, passed):
    data = {"cell": "SRAM_01", "delay_ns": delay, "passed": passed}
    response = client.post("/preview", json=data)
    assert response.status_code == 200, response.text
    result = response.json()
    assert result == data
    # A plain dictionary equality assertion can miss a swapped False and 0.
    assert type(result["delay_ns"]) is int
    assert result["passed"] is passed


@pytest.mark.parametrize("change", [
    {"delay_ns": False}, {"passed": 0}, {"delay_ns": 1.0},
    {"delay_ns": "12"}, {"passed": "false"}, {"delay_ns": -1},
    {"delay_ns": 1_000_000_001}, {"delay_ns": None}, {"passed": None},
    {"cell": ""}, {"cell": "x" * 65}, {"additional": 1},
])
def test_invalid_input(client, change):
    data = {"cell": "SRAM_01", "delay_ns": 0, "passed": False}
    response = client.post("/preview", json={**data, **change})
    assert response.status_code == 422, response.text


@pytest.mark.parametrize("key", ["delay_ns", "passed", "cell"])
def test_missing_fields(client, key):
    data = {"cell": "SRAM_01", "delay_ns": 0, "passed": False}
    del data[key]
    assert client.post("/preview", json=data).status_code == 422
