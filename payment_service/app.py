# payment_service/app.py
from fastapi import Depends, FastAPI, Header, HTTPException, status

from .database import InMemoryDB
from .models import PaymentRequest, Transaction

def get_api_key(x_api_key: str = Header(..., alias="X-API-Key")) -> str:
    if x_api_key != "payment_service_api_key":
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid API key")
    return x_api_key

db = InMemoryDB()
app = FastAPI(title="Payment Transaction Service", version="1.0.0")

@app.post("/payments", response_model=Transaction)
def process_payment(payload: PaymentRequest, api_key: str = Depends(get_api_key)):
    try:
        t = db.process_payment(
            account_id=payload.account_id,
            amount=payload.amount,
            currency=payload.currency,
            merchant_id=payload.merchant_id,
        )
        return {
            "transaction_id": t.transaction_id,
            "account_id": t.account_id,
            "amount": t.amount,
            "currency": t.currency,
            "merchant_id": t.merchant_id,
            "status": t.status,
            "timestamp": t.timestamp,
        }
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc)) from exc


@app.get("/transactions/{account_id}", response_model=list[Transaction])
def get_transactions(account_id: str, api_key: str = Depends(get_api_key)):
    if account_id not in db.accounts:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=f"Account '{account_id}' does not exist")
    results: list[Transaction] = db.get_transactions(account_id)
    # Build list of snake_case dicts explicitly
    return [
        {
            "transaction_id": t.transaction_id,
            "account_id": t.account_id,
            "amount": t.amount,
            "currency": t.currency,
            "merchant_id": t.merchant_id,
            "status": t.status,
            "timestamp": t.timestamp,
        }
        for t in results
    ]
