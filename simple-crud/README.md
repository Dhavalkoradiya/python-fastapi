
# FastAPI Simple CRUD – Todo API

## Project Overview

A simple RESTful CRUD API built using **FastAPI** and Python dictionaries. This project demonstrates basic API operations such as creating, reading, updating, deleting, and filtering Todo tasks.

## Project Structure

```text
FastAPI-Simple-CRUD/
├── main.py
└── README.md
```

## Technologies Used

- Python
- FastAPI
- Uvicorn

## Data Structure

Todo records are stored in an in-memory Python list of dictionaries.

```python
TODOS = [
    {"id": 1, "title": "Buy groceries", "is_done": False, "priority": "High"},
    {"id": 2, "title": "Complete assignment", "is_done": True, "priority": "Medium"},
    {"id": 3, "title": "Call the doctor", "is_done": False, "priority": "Low"},
]
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/todos` | Retrieve all Todo tasks |
| GET | `/api/todos/{id}` | Retrieve a Todo by ID |
| POST | `/api/todos` | Create a new Todo |
| PUT | `/api/todos/{id}` | Update an existing Todo |
| DELETE | `/api/todos/{id}` | Delete a Todo |
| GET | `/api/todos_status?is_done=true` | Filter Todos by completion status |

## How to Run

**1. Install dependencies**

```bash
pip install fastapi uvicorn
```

**2. Start the application**

```bash
uvicorn main:app --reload
```

**3. Open API documentation**

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## Key Concepts Covered

- FastAPI application setup.
- RESTful CRUD operations.
- Python lists and dictionaries.
- HTTP methods (GET, POST, PUT, DELETE).
- Request body using `Body()`.
- Path and query parameters.
- Exception handling using `HTTPException`.
- JSON responses and status codes.

## Note

This application uses in-memory storage. All Todo data will be lost when the server restarts.

**Purpose:** Learning the fundamentals of REST API development using FastAPI and Python.
