## Setup
1. Clone the repository or download the source.
2. Create a virtual environment: `python3 -m venv venv`.
3. Activate it: `source venv/bin/activate` (Unix/Mac) or `venv\Scripts\activate` (Windows).
4. Install dependencies: `pip install -r requirements.txt`.
5. Run the server: `uvicorn payment_service.app:app --reload`.

# payment_service

A FastAPI-based payment service.

## Installation

```sh
git clone https://github.com/yourusername/payment_service.git
cd payment_service
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Usage

```sh
uvicorn payment_service.app:app --reload
```

## Running Tests

```sh
pytest
```
