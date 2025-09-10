# payment_service/database.py
from __future__ import annotations

import uuid
from datetime import datetime
from typing import Dict, List

from .models import Transaction

class InMemoryDB:
    def __init__(self) -> None:
        # Predefined account balances for demonstration.
        # In a real application, accounts and balances would be persisted.
        self.accounts: Dict[str, float] = {
            "Account1": 1000.00,
            "Account2": 500.00,
            "Account3": 200.00,
            "Account4":  100.00,
            "Account5": 50.00
        }
        self._transactions: Dict[str, List[Transaction]] = {}
        self.supported_currencies = {"USD", "EUR", "GBP", "AUD", "CAD"}

    def process_payment(self, account_id: str, amount: float, currency: str, merchant_id: str) -> Transaction:
        # Validate account
        if account_id not in self.accounts:
            raise ValueError(f"Account: '{account_id}' is not found")
        # Supported currency 
        currency = currency.upper()
        if currency not in self.supported_currencies:
            raise ValueError(f"Currency '{currency}' does not exist.")
        # Sufficient funds
        if amount <= 0:
            raise ValueError("Amount cannot be negative or zero")
        # Sufficient funds
        balance = self.accounts[account_id]
        if amount > balance:
            raise ValueError(f"Insufficient funds: balance={balance}, requested={amount}")
        # Validate merchant
        if not merchant_id:
            raise ValueError("Please provide a merchant ID")
        # Deduct and record transaction
        self.accounts[account_id] = balance - amount
        transaction_id = str(uuid.uuid4())
        transaction_result= Transaction(
            transaction_id=transaction_id,
            account_id=account_id,
            amount=amount,
            currency=currency,
            merchant_id=merchant_id,
            status="success",
            timestamp=datetime.utcnow(),
        )
        # Store transaction
        self._transactions.setdefault(account_id, []).append(transaction_result)
        # Publish event (bonus) – in a real system this might send a message to a queue
        print(f"Processed transaction {transaction_id} for account {account_id} amount {amount} {currency}")
        return transaction_result

    def get_transactions(self, account_id: str) -> List[Transaction]:
        transactions = self._transactions.get(account_id, [])
        return list(transactions)
