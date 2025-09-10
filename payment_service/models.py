from datetime import datetime
from typing import Literal
from pydantic import BaseModel, ConfigDict, confloat, constr

class PaymentRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    account_id: str
    amount: confloat(gt=0)
    currency: constr(min_length=3, max_length=3)
    merchant_id: str

class Transaction(BaseModel):
    transaction_id: str
    account_id: str
    amount: float
    currency: str
    merchant_id: str
    status: Literal["success", "failed"]
    timestamp: datetime
