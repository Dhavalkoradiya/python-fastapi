# Advanced CRUD

- Class and Object Creation
- Request Body Validation
- Complete API Implementation
- Exceptions, Responses, and Status Codes
- Swagger Configuration

-------------------------------------------------------------------------

# FastAPI Advanced CRUD – Todo API

## Project Overview

This project is a RESTful Todo API built using **FastAPI** and **Pydantic**. It provides CRUD (Create, Read, Update, Delete) operations to manage Todo tasks.

The application uses an in-memory Python list to store Todo records and Pydantic models to validate incoming requests and define API response structures.

## Project Structure

```text
Todo-API/
│
├── TodoModel.py
├── TodoRequest.py
├── TodoResponse.py
├── todos.py
└── README.md
```

## File Descriptions

### 1. TodoModel.py – Todo Data Model

**Purpose:** Defines the Todo class to maintain the properties and structure of a Todo task.

**Responsibilities:**
- Defines the properties of a Todo object.
- Initializes Todo objects using a constructor.
- Automatically generates the `created_at` timestamp when a Todo object is created.

**Properties:**

| Property | Data Type | Description |
|---|---|---|
| id | int | Unique identifier of the Todo |
| title | str | Title of the Todo |
| description | str | Detailed description of the Todo |
| isDone | bool | Indicates whether the task is completed |
| priority | int | Priority level of the Todo (1–5) |
| created_at | datetime | Date and time when the Todo was created |

**Key Concepts:** Python classes, objects, constructors, and datetime handling.

### 2. TodoRequest.py – Request Schema and Validation

**Purpose:** Defines the request schema using Pydantic's `BaseModel` to validate incoming API request data.

**Responsibilities:**
- Validates request properties before processing API operations.
- Defines required and optional fields.
- Applies field-level validation using Pydantic's `Field`.
- Provides example request data for Swagger UI documentation.

**Validation Rules:**

| Property | Validation |
|---|---|
| id | Optional, minimum value 1 |
| title | Required, minimum 2 and maximum 10 characters |
| description | Required, minimum 2 and maximum 50 characters |
| isDone | Optional, defaults to False |
| priority | Required, minimum 1 and maximum 5 |

**Key Concepts:** Pydantic models, data validation, optional fields, and JSON schema customization.

### 3. TodoResponse.py – Response Schema

**Purpose:** Defines the structure of the response returned by the API.

**Responsibilities:**
- Specifies which properties should be included in API responses.
- Ensures consistent response data structures.
- Uses Pydantic's `BaseModel` for response validation.
- Works with FastAPI's `response_model` parameter to filter and validate returned data.

**Response Properties:**

| Property | Data Type | Description |
|---|---|---|
| id | int | Todo identifier |
| title | str | Todo title |
| description | str | Todo description |
| isDone | bool | Completion status |
| priority | int | Todo priority |

**Note:** The `created_at` property exists in the Todo model but is not included in the current API response schema.

**Key Concepts:** Pydantic response models and FastAPI response serialization.

### 4. todos.py – Main FastAPI Application

**Purpose:** Contains the main FastAPI application and implements all CRUD operations for managing Todo tasks.

**Responsibilities:**
- Initializes the FastAPI application.
- Maintains Todo records using an in-memory list.
- Implements API endpoints for creating, reading, updating, and deleting Todo tasks.
- Validates path and query parameters.
- Handles errors using HTTPException.
- Defines HTTP response status codes and response models.

**Initial Data:**

The application starts with four predefined Todo records stored in the `TODOS` list.

**API Endpoints:**

| HTTP Method | Endpoint | Description |
|---|---|---|
| GET | `/api/todos` | Retrieve all Todo tasks |
| GET | `/api/todo/priority?priority=1` | Retrieve Todo tasks by priority |
| POST | `/api/todos` | Create a new Todo task |
| PUT | `/api/todos/{id}` | Update an existing Todo task |
| DELETE | `/api/todos/{id}` | Delete a Todo task |

**Important Functions:**

- `get_all()` – Returns all available Todo records.
- `get_by_priority()` – Filters Todo records based on priority.
- `create_new_todo()` – Creates and adds a new Todo record.
- `get_todo_id()` – Generates an incremental ID for new Todo records.
- `update_todo()` – Updates an existing Todo record using its ID.
- `delete_todo()` – Deletes a Todo record using its ID.

**Key Concepts:**
- FastAPI application initialization.
- GET, POST, PUT, and DELETE HTTP methods.
- Path parameter validation using `Path`.
- Query parameter validation using `Query`.
- Request and response models.
- HTTPException and HTTP status codes.
- Python list operations and object manipulation.
- Automatic API documentation using Swagger UI.

## Technologies Used

- **Python** – Programming language.
- **FastAPI** – Web framework for building REST APIs.
- **Pydantic** – Request data validation and response schema definition.
- **Uvicorn** – ASGI server for running the FastAPI application.

## How to Run the Project

### 1. Install Dependencies

```bash
pip install fastapi["standard"]
```

### 2. Run the Application

```bash
fastapi dev todos.py
```

### 3. Access the API

Once the application starts, access the following URLs:

- **API Base URL:** http://127.0.0.1:8000
- **Swagger UI:** http://127.0.0.1:8000/docs
- **ReDoc:** http://127.0.0.1:8000/redoc

## Data Storage

Currently, the application uses an in-memory Python list (`TODOS`) to store Todo records.

**Note:** Data is not permanently stored. All newly created, updated, or deleted records will be lost when the application restarts.

## Learning Objectives

This project demonstrates the following FastAPI concepts:

1. Creating RESTful APIs using FastAPI.
2. Separating application logic, data models, request schemas, and response schemas.
3. Implementing CRUD operations.
4. Validating request bodies using Pydantic.
5. Validating path and query parameters.
6. Defining response models.
7. Handling HTTP exceptions and status codes.
8. Generating automatic Swagger API documentation.
9. Converting Pydantic request objects into Python model objects.