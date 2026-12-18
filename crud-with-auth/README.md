# FastAPI Todo Application with JWT Authentication

A RESTful Todo API built with **FastAPI, SQLModel, and MySQL**, featuring user registration, password hashing, JWT-based authentication, and user-specific Todo management.

## Features

### Authentication & Authorization

- User registration with unique email validation.
- Secure password storage using bcrypt hashing.
- User login using OAuth2 password authentication.
- Generate JWT access tokens upon successful login.
- Verify JWT access tokens using `python-jose`.
- Protect API endpoints using OAuth2 Bearer authentication.
- Extract authenticated user information from JWT payload.
- Change password with current password verification.
- Validate new passwords before updating user credentials.

### Todo Management

- Create Todo items for authenticated users.
- Retrieve all Todos belonging to the logged-in user.
- Retrieve a Todo by ID.
- Filter Todos by priority.
- Update existing Todo items.
- Delete Todo items.
- Associate every Todo with its respective user.
- Prevent users from accessing other users' Todos.

### Database Management

- MySQL database integration.
- SQLModel for database models and ORM operations.
- Automatic database table creation during application startup.
- Dependency injection for database session management.
- Foreign key relationship between Users and Todos.
- Automatic creation timestamps for database records.

## Tech Stack

- Python
- FastAPI
- SQLModel
- MySQL
- MySQL Connector
- Passlib with bcrypt
- python-jose
- Pydantic
- python-dotenv

## Project Structure

    .
    ├── database/
    │   └── db.py
    ├── models/
    │   ├── User.py
    │   ├── UserBase.py
    │   ├── Todo.py
    │   └── TodoBase.py
    ├── request_model/
    │   ├── UserRequest.py
    │   ├── TodoRequest.py
    │   └── PasswordChangeRequest.py
    ├── response_model/
    │   ├── UserResponse.py
    │   └── TodoResponse.py
    ├── routers/
    │   ├── auth.py
    │   ├── user.py
    │   └── todo.py
    ├── dependencies.py
    ├── utility.py
    ├── main.py
    ├── .env
    ├── .gitignore
    └── README.md

## Important Files and Their Responsibilities

### 1. main.py

- Entry point of the FastAPI application.
- Initializes the FastAPI application.
- Defines application metadata such as title and version.
- Uses the lifespan context manager to create database tables during application startup.
- Registers authentication, user, and Todo routers.

### 2. database/db.py

- Establishes the connection between the application and MySQL database.
- Reads database credentials from environment variables.
- Creates the SQLModel database engine.
- Provides database session management.
- Implements `get_session()` as a dependency for database operations.
- Creates database tables using `SQLModel.metadata.create_all()`.

### 3. utility.py

Contains reusable authentication and security-related functions.

- Initializes the Passlib CryptContext for bcrypt password hashing.
- Loads JWT configuration from environment variables.
- Defines OAuth2PasswordBearer for extracting access tokens.
- `hash_password()`: Hashes plain-text passwords.
- `validate_password()`: Verifies a password against its stored hash.
- `check_user_cred()`: Validates user email and password during login.
- `create_jwt_token()`: Generates JWT access tokens with expiration time.
- `decode_token()`: Decodes and verifies JWT access tokens.
- `validate_token()`: Validates the access token and extracts its payload.

### 4. dependencies.py

- Defines reusable dependencies for authenticated routes.
- Imports the `validate_token` function from `utility.py`.
- Creates the `CurrentUser` dependency using FastAPI's `Depends`.
- Allows protected endpoints to access the authenticated user's JWT payload without repeating token validation logic.

Example:

    CurrentUser = Annotated[dict, Depends(validate_token)]

Usage:

    async def get_all(user: CurrentUser, session: SessionDependency):
        pass

### 5. routers/auth.py

Handles user registration and authentication.

- Defines authentication routes using `APIRouter`.
- `POST /api/auth/register`: Registers a new user after checking email uniqueness and hashing the password.
- `POST /api/auth/login`: Authenticates users using OAuth2PasswordRequestForm.
- Generates a JWT access token after successful login.
- Returns the access token and token type.

### 6. routers/user.py

Handles user-related operations.

- Defines user management routes.
- `PUT /api/user/change_password`: Allows authenticated users to change their passwords.
- Verifies the current password before updating.
- Hashes the new password before saving it to the database.

### 7. routers/todo.py

Handles Todo CRUD operations.

- Defines Todo API endpoints using `APIRouter`.
- Protects all routes using JWT authentication.
- Creates Todos associated with the authenticated user.
- Retrieves only Todos belonging to the logged-in user.
- Filters Todos by priority.
- Retrieves, updates, and deletes Todos by ID.
- Ensures users cannot access or modify other users' Todos.

### 8. models/

Contains SQLModel database models.

- `UserBase.py`: Defines common User fields such as email, password, and name.
- `User.py`: Defines the User database table, including ID, account status, and creation timestamp.
- `TodoBase.py`: Defines common Todo fields such as title, description, priority, and completion status.
- `Todo.py`: Defines the Todo database table, including ID, user foreign key, and creation timestamp.

### 9. request_model/

Contains request schemas used to validate incoming API requests.

- `UserRequest.py`: Validates user registration data.
- `TodoRequest.py`: Validates Todo creation and update data.
- `PasswordChangeRequest.py`: Validates current and new password fields.

### 10. response_model/

Contains response schemas that define the structure of API responses.

- `UserResponse.py`: Defines the user response fields, including ID and account status. Does not expose the password.
- `TodoResponse.py`: Defines the Todo response fields, including the Todo ID.

## Installation & Setup

### 1. Clone the Repository

    git clone <repository-url>
    cd <project-folder>

### 2. Create a Virtual Environment

    python -m venv venv

Activate the virtual environment.

**Windows:**

    venv\Scripts\activate

**Linux / macOS:**

    source venv/bin/activate

### 3. Install Dependencies

Install the required packages:

    pip install fastapi sqlmodel mysql-connector-python python-dotenv

Install authentication dependencies:

    pip install "passlib[bcrypt]"
    pip install "python-jose[cryptography]"

Install FastAPI CLI:

    pip install "fastapi[standard]"

## Environment Configuration

Create a `.env` file in the project root directory.

    # MySQL Database Configuration
    DB_USERNAME=your_username
    DB_PASSWORD=your_password
    DB_HOST=localhost
    DB_NAME=your_database

    # JWT Configuration
    JWT_SECRET_KEY=your_secret_key
    JWT_ALGO=HS256

**Note:**

- Replace database credentials with your MySQL configuration.
- Generate a strong, random JWT secret key.
- Never commit your `.env` file to version control.
- Keep the JWT secret key private.

## Database Setup

1. Install and start MySQL.
2. Create a database matching the `DB_NAME` value in your `.env` file.
3. Configure the database credentials.
4. The application automatically creates the required tables when it starts using `SQLModel.metadata.create_all()`.

## Running the Application

Start the FastAPI development server:

    fastapi dev main.py

Alternatively, use Uvicorn:

    uvicorn main:app --reload

The application will be available at:

http://127.0.0.1:8000

## API Documentation

FastAPI automatically generates interactive API documentation.

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

Use Swagger UI to register users, authenticate, authorize requests using Bearer tokens, and test the Todo endpoints.

## API Endpoints

### Authentication Routes

Base URL: `/api/auth`

| Method | Endpoint | Description | Authentication |
|---|---|---|---|
| POST | `/api/auth/register` | Register a new user | Not Required |
| POST | `/api/auth/login` | Login and generate JWT access token | Not Required |

### User Routes

Base URL: `/api/user`

| Method | Endpoint | Description | Authentication |
|---|---|---|---|
| PUT | `/api/user/change_password` | Change the current user's password | Required |

### Todo Routes

Base URL: `/api`

| Method | Endpoint | Description | Authentication |
|---|---|---|---|
| POST | `/api/todos` | Create a Todo | Required |
| GET | `/api/todos` | Retrieve all user's Todos | Required |
| GET | `/api/todos/priority` | Filter Todos by priority | Required |
| GET | `/api/todos/{id}` | Retrieve a Todo by ID | Required |
| PUT | `/api/todos/{id}` | Update a Todo | Required |
| DELETE | `/api/todos/{id}` | Delete a Todo | Required |

## Authentication Flow

### 1. User Registration

- Client sends name, email, and password to `/api/auth/register`.
- API checks whether the email is already registered.
- Password is hashed using bcrypt.
- User information is stored in MySQL.
- API returns registered user details without exposing the password.

### 2. User Login

- Client sends email and password to `/api/auth/login`.
- Login uses OAuth2PasswordRequestForm.
- Email and password are validated against the database.
- If credentials are valid, the API generates a JWT access token.
- The token contains user information such as email, ID, and name.
- Token expiration is configured for 15 minutes.

### 3. JWT Verification

- Client sends the access token in the Authorization header.
- OAuth2PasswordBearer extracts the token.
- The API decodes and verifies the JWT signature and expiration.
- The authenticated user's information is extracted from the token payload.
- Invalid or expired tokens result in an unauthorized response.

### 4. Secure Todo Operations

- Protected endpoints use the `CurrentUser` dependency.
- The authenticated user's ID is extracted from the JWT payload.
- Todo queries are filtered using the authenticated user's ID.
- Users can only create, retrieve, update, and delete their own Todos.

### 5. Change Password

- Authenticated user submits the current password and new password.
- API verifies the current password using bcrypt.
- New password is hashed before saving.
- Updated password is stored in the database.

## JWT Access Token

The application generates a JWT access token containing the following claims:

    {
      "sub": "user@example.com",
      "id": 1,
      "name": "John",
      "exp": "expiration_timestamp"
    }

Example Authorization header:

    Authorization: Bearer <access_token>

## Learning Objectives

Through this project, you will understand:

- FastAPI application structure and router implementation.
- SQLModel database integration with MySQL.
- Request and response model separation.
- Password hashing and password verification.
- OAuth2 password authentication flow.
- JWT access token generation and verification.
- FastAPI dependency injection.
- Protecting API endpoints using authentication.
- Managing user-specific database records.
- Implementing password change functionality.
- Database session management and CRUD operations.

## License

This project is intended for learning and educational purposes.