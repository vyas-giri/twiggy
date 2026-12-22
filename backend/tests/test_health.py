import os

import pytest
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_is_ok_without_database():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


@pytest.mark.skipif(not os.getenv("DATABASE_URL"), reason="DATABASE_URL not set")
def test_database_is_reachable():
    r = client.get("/api/health/db")
    assert r.status_code == 200, r.json()
    assert r.json()["database"] == "reachable"
