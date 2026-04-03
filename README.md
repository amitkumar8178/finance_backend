# Finance Tracking System Backend

A robust, logically organized Python backend built with FastAPI and SQLite.

## Architecture & Design Decisions
* **Framework:** FastAPI was chosen for its strict typing, built-in Pydantic validation, and automatic Swagger UI generation.
* **Layered Design:** The project separates routes (`api/`), validation (`schemas/`), business logic (`services/`), and persistence (`models/`) to ensure clean separation of concerns.
* **Database:** SQLite is used via SQLAlchemy for zero-setup evaluation, while keeping the ORM flexible enough to swap to PostgreSQL later.
* **Analytics:** Summary calculations leverage SQL aggregations (`func.sum`, `group_by`) instead of Python in-memory loops for optimal data handling.
* **RBAC:** Role-Based Access Control is simulated seamlessly via a `x-user-role` HTTP header dependency (`admin`, `analyst`, `viewer`).

## Setup Instructions
1. Create a virtual environment: `python -m venv venv`
2. Activate it: `source venv/bin/activate` (Linux/Mac) or `venv\Scripts\activate` (Windows)
3. Install dependencies: `pip install -r requirements.txt`
4. Run the server: `uvicorn app.main:app --reload`

## Testing the API
Open your browser and navigate to **http://127.0.0.1:8000/docs**. 
FastAPI automatically generates an interactive interface where you can test all endpoints, adjust query parameters, and modify the `x-user-role` header to test access control restrictions.