# payment_service

A FastAPI-based payment service.

## Setup & Installation

1. Clone the repository:
    ```sh
    git clone https://github.com/yourusername/payment_service.git
    cd payment_service
    ```
2. Create a virtual environment:
    ```sh
    python3 -m venv venv
    ```
3. Activate the environment:
    - Unix/Mac: `source venv/bin/activate`
    - Windows: `venv\Scripts\activate`
4. Install dependencies:
    ```sh
    pip install -r requirements.txt
    ```

## Usage

Start the FastAPI server:
```sh
uvicorn payment_service.app:app --reload
```

## Running Tests

```sh
pytest
```

## Features

- Process payments (`POST /payments`)
- Retrieve transactions (`GET /transactions/{account_id}`)
