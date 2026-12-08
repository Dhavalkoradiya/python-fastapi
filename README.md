
# FastAPI Setup Guide

## 1. Create a Virtual Environment

```bash
python -m venv .venv
```

## 2. Activate the Virtual Environment

**Windows (Command Prompt - CMD):**
```bash
.venv\Scripts\activate.bat
```

**Windows (PowerShell):**
```powershell
.venv\Scripts\Activate.ps1
```

**Git Bash / Linux / macOS:**
```bash
source .venv/bin/activate
```

## 3. Verify Python and Pip

```bash
python --version
python -m pip --version
```

## 4. Upgrade Pip (Optional)

```bash
python -m pip install --upgrade pip
```

## 5. Install FastAPI

```bash
pip install "fastapi[standard]"
```

Alternatively:

```bash
python -m pip install "fastapi[standard]"
```

## 6. Run the FastAPI Application

**Development Mode:**
```bash
fastapi dev main.py
```

**Production Mode:**
```bash
fastapi run main.py
```

Replace `main.py` with your Python file name.

## 7. Access API Documentation

Once the application starts, open the following URLs:

| Resource | URL |
|---|---|
| API Base URL | http://127.0.0.1:8000 |
| Swagger UI | http://127.0.0.1:8000/docs |
| ReDoc | http://127.0.0.1:8000/redoc |

## 8. Save Project Dependencies

To save installed packages:

```bash
pip freeze > requirements.txt
```

To install dependencies from an existing requirements file:

```bash
pip install -r requirements.txt
```

## 9. Deactivate Virtual Environment

```bash
deactivate
```

## 10. Recommended .gitignore

If you are using Git, create a `.gitignore` file:

```gitignore
.venv/
__pycache__/
*.py[cod]
.env
```

---

**Note:**
- Activate the virtual environment before installing packages or running the application.
- Use `fastapi dev` during development because it enables automatic reloading.
- Use `fastapi run` for production deployment.
- Keep `requirements.txt` updated when dependencies change.
