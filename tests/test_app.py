# tests/test_app.py
import pytest
from fastapi.testclient import TestClient

from payment_service.app import app, db

client = TestClient(app)

def _auth_headers(api_key: str = 'payment_service_api_key') -> dict[str, str]:
    return {"X-API-Key": api_key}

def test_invalid_api_key():
    payload = {
        "account_id": "Account1",
        "amount": 5,
        "currency": "USD",
        "merchant_id": "m123",
    }
    response = client.post("/payments", json=payload, headers=_auth_headers("my_test_wrong-key"))
    assert response.status_code == 401

def test_process_payment_success():
    starting_balance = db.accounts["Account1"]
    payload = {
        "account_id": "Account1",
        "amount": 50.0,
        "currency": "USD",
        "merchant_id": "m123",
    }
    response = client.post("/payments", json=payload, headers=_auth_headers())
    assert response.status_code == 200
    data = response.json()
    assert data["account_id"] == "Account1"
    assert data["amount"] == 50.0
    assert data["currency"] == "USD"
    assert "transaction_id" in data
    assert db.accounts["Account1"] == pytest.approx(starting_balance - 50.0)

def test_insufficient_funds():
    current_balance = db.accounts["Account2"]
    payload = {
        "account_id": "Account2",
        "amount": current_balance * 2,
        "currency": "USD",
        "merchant_id": "merchant_test",
    }
    response = client.post("/payments", json=payload, headers=_auth_headers())
    assert response.status_code == 400
    assert "Insufficient funds" in response.json()["detail"]

def test_sufficient_funds():
    current_balance = db.accounts["Account5"]
    payload = {
        "account_id": "Account5",
        "amount": current_balance / 2,
        "currency": "EUR",
        "merchant_id": "merchant_test",
    }
    response = client.post("/payments", json=payload, headers=_auth_headers())
    assert response.status_code == 200
    data = response.json()
    assert data["account_id"] == "Account5"
    assert data["amount"] == current_balance / 2
    assert data["currency"] == "EUR"
    assert data["status"] == "success"

def test_unsupported_currency():
    payload = {
        "account_id": "Account1",
        "amount": 10,
        "currency": "TRY", 
        "merchant_id": "m123",
    }
    response = client.post("/payments", json=payload, headers=_auth_headers())
    assert response.status_code == 400
    assert "Unsupported currency"

def test_supported_currency():
    payload = {
        "account_id": "Account1",
        "amount": 20,
        "currency": "CAD",  
        "merchant_id": "m123",
    }
    response = client.post("/payments", json=payload, headers=_auth_headers())
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "success"

def test_get_transaction():
    # ensure at least one transaction exists for acc3
    if not db.get_transactions("Account3"):
        payload = {
            "account_id": "Account3",
            "amount": 10,
            "currency": "USD",
            "merchant_id": "m321",
        }
        resp = client.post("/payments", json=payload, headers=_auth_headers())
        assert resp.status_code == 200
    response = client.get("/transactions/Account3", headers=_auth_headers())
    assert response.status_code == 200
    transactions = response.json()
    assert isinstance(transactions, list)
    assert len(transactions) >= 1
    for transaction in transactions:
        assert transaction["account_id"] == "Account3"

def test_get_transactions():
    beginning_balance = db.accounts["Account2"]

    payload1= {"account_id": "Account2", "amount": beginning_balance / 4, "currency": "USD", "merchant_id": "merchat1"}
    payload2= {"account_id": "Account2", "amount": beginning_balance / 4, "currency": "USD", "merchant_id": "merchat2"}
    payload3= {"account_id": "Account2", "amount": beginning_balance , "currency": "USD", "merchant_id": "merchat3"}
    
    # 50 - 10 = 40 left
    response1 = client.post("/payments", json=payload1, headers=_auth_headers())
    assert response1.status_code == 200, response1.json()

    # 40 - 20 = 20 left
    response2 = client.post("/payments", json=payload2, headers=_auth_headers())
    assert response2.status_code == 200, response2.json()

    # 20 - 30 = Insufficient funds
    response3 = client.post("/payments", json=payload3, headers=_auth_headers())
    assert response3.status_code == 400
    assert "Insufficient funds" in response3.json()["detail"]
    

def test_get_transactions_unknown_account():
    response = client.get("/transactions/unknown", headers=_auth_headers())
    assert response.status_code == 400
    assert "does not exist" in response.json()["detail"]
