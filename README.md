## Setup
1. Clone the repository or download the source.
2. Create a virtual environment: `python3 -m venv venv`.
3. Activate it: `source venv/bin/activate` (Unix/Mac) or `venv\Scripts\activate` (Windows).
4. Install dependencies: `pip install -r requirements.txt`.
5. Run the server: `uvicorn payment_service.app:app --reload`.

payment_service/         ← project root
├── payment_service/     ← the Python package containing your application code
│   ├── __init__.py      
│   ├── models.py        ← defines the Pydantic data models: PaymentRequest and Transaction
│   ├── database.py      ← implements the in-memory database (accounts, transactions) and validation logic
│   └── app.py           ← sets up the FastAPI application, dependency for API key auth, and API endpoints
├── tests/               ← contains your automated tests
│   └── test_app.py      ← uses pytest and FastAPI’s TestClient to test success and failure scenarios
├── venv/                ← virtual environment, holding installed Python packages

