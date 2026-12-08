# FastAPI CRUD with Relational Database (MySQL)

A simple CRUD REST API built using FastAPI, SQLModel, and MySQL.

## Features

- MySQL database integration
- SQLModel ORM
- Separate database, request, and response models
- Automatic table creation using application lifespan
- Create, Read, Update, and Delete Todo APIs
- Database session management using FastAPI dependencies
- Environment variable configuration

## Tech Stack

- Python
- FastAPI
- SQLModel
- MySQL
- MySQL Connector
- python-dotenv

## Project Structure

```text
crud-with-rdbms/
│
├── database/
│   └── db.py
│
├── models/
│   ├── Todo.py
│   └── TodoBase.py
│
├── request_model/
│   └── TodoRequest.py
│
├── response_model/
│   └── TodoResponse.py
│
├── .env.example
└── main.py
```

## Installation

Create a virtual environment:

```bash
python -m venv venv
```

Activate it:

```bash
# Windows
venv\\Scripts\\activate

# Linux / macOS
source venv/bin/activate
```

Install dependencies:

```bash
pip install fastapi uvicorn sqlmodel python-dotenv mysql-connector-python
```

## MySQL Database Configuration

Create the database:

```sql
CREATE DATABASE my_todo_app;
```

### MySQL Connection String

```text
mysql+<driver>://<username>:<password>@<host>:<port>/<database>
```

Example:

```text
mysql+mysqlconnector://username:password@localhost:3306/my_todo_app
```

### Environment Variables

Copy `.env.example` to `.env` and update your database credentials.

```env
DB_USERNAME=your_mysql_username
DB_PASSWORD=your_mysql_password
```

The host and database name are currently configured in `database/db.py`.

## Understanding SQLModel Models

### TodoBase.py

Contains the common Todo fields:

```python
from sqlmodel import SQLModel, Field

class TodoBase(SQLModel):
    title: str = Field(min_length=2, max_length=10, nullable=False)
    description: str = Field(min_length=5, max_length=50, nullable=True)
    priority: int = Field(ge=1, le=5, default=1)
    isDone: bool = Field(default=False)
```

### Todo.py

Defines the database table:

```python
from datetime import datetime, timezone
from sqlmodel import SQLModel, Field
from models.TodoBase import TodoBase

class Todo(TodoBase, table=True):
    id: int | None = Field(primary_key=True, default=None)
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        nullable=False
    )
```

### TodoRequest.py

Defines the request schema:

```python
from models.TodoBase import TodoBase

class TodoRequest(TodoBase):
    pass
```

### TodoResponse.py

Defines the response schema:

```python
from models.TodoBase import TodoBase

class TodoResponse(TodoBase):
    id: int
```

## Database Connection and Session Management

The `database/db.py` file manages database connectivity and sessions.

### Create Engine

```python
engine = create_engine(DB_URL, echo=True)
```

### Create Database Tables

```python
def create_table():
    SQLModel.metadata.create_all(engine)
```

### Database Session

```python
@contextmanager
def get_session_context():
    session = Session(engine)
    try:
        yield session
    except:
        session.rollback()
        raise
    finally:
        session.close()
```

FastAPI dependency:

```python
def get_session():
    with get_session_context() as session:
        yield session

SessionDependency = Annotated[Session, Depends(get_session)]
```

## Understanding FastAPI Lifespan

```python
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup event
    create_table()

    yield

    # Shutdown event
    pass
```

- Before `yield`: Code executes when the application starts.
- `yield`: Indicates that the application is running.
- After `yield`: Code executes when the application shuts down.

## API Endpoints

Base URL: `http://127.0.0.1:8000`

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/todos` | Create a Todo |
| GET | `/api/todos` | Retrieve all Todos |
| GET | `/api/todos/priority?priority=1` | Retrieve Todos by priority |
| GET | `/api/todos/{id}` | Retrieve a Todo by ID |
| PUT | `/api/todos/{id}` | Update a Todo |
| DELETE | `/api/todos/{id}` | Delete a Todo |

### Create Todo

**POST** `/api/todos`

```json
{
    "title": "Learn API",
    "description": "Learn FastAPI CRUD",
    "priority": 1,
    "isDone": false
}
```

### Get All Todos

**GET** `/api/todos`

Returns all Todo records.

### Get Todos by Priority

**GET** `/api/todos/priority?priority=1`

Returns Todos matching the specified priority (1 to 5).

### Get Todo by ID

**GET** `/api/todos/1`

Returns a Todo matching the specified ID.

### Update Todo

**PUT** `/api/todos/1`

```json
{
    "title": "Learn API",
    "description": "Learn FastAPI and SQLModel",
    "priority": 2,
    "isDone": true
}
```

### Delete Todo

**DELETE** `/api/todos/1`

Deletes the Todo and returns the deleted record.

## Run the Application

```bash
uvicorn main:app --reload
```

Database tables are created automatically when the application starts.

## API Documentation

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## Concepts Covered

- FastAPI application setup
- SQLModel ORM
- MySQL database connectivity
- SQLAlchemy engine
- Database session management
- FastAPI dependency injection
- Request and response models
- CRUD operations
- SQLModel queries using `select()`
- Application lifespan
- Environment variable management

## Future Improvements

- Add pagination and sorting
- Use HTTP 404 responses for missing records
- Add database migrations using Alembic
- Move database host and name into environment variables
- Add automated tests using Pytest
- Add partial updates using PATCH