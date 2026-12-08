## Database Session Handling

Database sessions are used to communicate with the MySQL database and perform database operations. SQLModel provides the `Session` class to manage database interactions.

This project uses a context manager and FastAPI dependency injection to manage database sessions efficiently.

### 1. Create Database Session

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

**Explanation:**

- `Session(engine)`: Creates a new database session using the configured database engine.
- `yield session`: Provides the session to the caller while keeping it open.
- `session.rollback()`: Rolls back the current transaction if an exception occurs.
- `raise`: Re-raises the original exception so it can be handled by the application.
- `session.close()`: Closes the session and releases its associated resources, whether the operation succeeds or fails.

### 2. Database Dependency

```python
def get_session():
    with get_session_context() as session:
        yield session

SessionDependency = Annotated[Session, Depends(get_session)]
```

**Explanation:**

- `get_session()` provides a database session using the context manager.
- `Depends(get_session)` tells FastAPI to execute the dependency and provide its session to the endpoint.
- `Annotated[Session, Depends(get_session)]` creates a reusable dependency type.

This avoids manually creating and closing database sessions in every API endpoint.

### 3. Using Session in API Endpoints

```python
@app.post('/api/todos')
async def create_todo(todoReq: TodoRequest, session: SessionDependency):
    todo = Todo.model_validate(todoReq)
    session.add(todo)
    session.commit()
    session.refresh(todo)
    return todo
```

**Explanation:**

- `session.add(todo)`: Adds the new Todo object to the session. It is marked for insertion into the database.
- `session.commit()`: Commits the transaction and saves the changes to the database.
- `session.refresh(todo)`: Reloads the object from the database so that generated or updated database values are available.
- `return todo`: Returns the created Todo record.

### 4. Important Session Methods

| Method | Description |
|---|---|
| `Session(engine)` | Creates a new database session. |
| `session.add()` | Adds an object to the session. |
| `session.get()` | Retrieves a record using its primary key. |
| `session.exec()` | Executes SQLModel queries. |
| `session.commit()` | Commits the current transaction. |
| `session.rollback()` | Rolls back the current transaction. |
| `session.refresh()` | Reloads an object from the database. |
| `session.delete()` | Marks an object for deletion. |
| `session.close()` | Closes the session and releases resources. |

### 5. Session Lifecycle

The database session follows this lifecycle:

1. FastAPI receives an API request.
2. FastAPI executes the `get_session()` dependency.
3. A new database session is created.
4. The session is injected into the API endpoint.
5. The endpoint performs database operations.
6. Changes are committed or rolled back as required.
7. After the dependency finishes, the context manager closes the session.

**Important:** The session is created per dependency execution and is shared within that request wherever the dependency is reused. The context manager ensures that the session is closed even when an exception occurs.

### 6. Commit vs Flush vs Refresh

| Method | Purpose |
|---|---|
| `commit()` | Commits the current transaction to the database. |
| `flush()` | Sends pending changes to the database within the current transaction without committing it. |
| `refresh()` | Reloads an object from the database. |

These methods serve different purposes and are useful when managing database transactions.