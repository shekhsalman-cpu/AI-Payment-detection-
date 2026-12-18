import pytest
from fastapi.testclient import TestClient
from src import api
from src.database import connect

c = TestClient(api.app)
safe = dict(transaction_id="T1", amount=500, hour=14, is_new_device=0, transactions_last_hour=1, location_changed=0, previous_failed_attempts=0)
risky = dict(safe, transaction_id="T2", amount=48000, hour=2, is_new_device=1, transactions_last_hour=15, location_changed=1, previous_failed_attempts=3)

@pytest.fixture(autouse=True)
def db(tmp_path, monkeypatch):
    monkeypatch.setenv("FRAUD_DB", str(tmp_path / "t.db"))

def count(table):
    return connect().execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]

def test_low_and_high():
    assert c.post("/predict", json=safe).json()["risk_level"] == "LOW"
    assert c.post("/predict", json=risky).json()["risk_level"] == "HIGH"
    assert (count("transactions"), count("alerts")) == (2, 1)

@pytest.mark.parametrize("change", [{"amount": -5}, {"hour": 25}, {"is_new_device": 4}])
def test_invalid(change):
    assert c.post("/predict", json=safe | change).status_code == 422

def test_duplicate():
    c.post("/predict", json=safe); assert c.post("/predict", json=safe).status_code == 200
    assert count("transactions") == 1
    assert c.post("/predict", json=safe | {"amount": 9}).status_code == 409

def test_model_missing(monkeypatch):
    monkeypatch.setattr(api, "MODEL_PATH", "none")
    assert c.post("/predict", json=safe).status_code == 503
