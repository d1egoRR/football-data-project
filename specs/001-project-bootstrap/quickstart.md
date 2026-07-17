# Quickstart: Local Environment Verification

This guide outlines the step-by-step instructions to set up, run, and verify the local development environment for the Football Data Analysis Platform.

## Prerequisites

1. **Python 3.12**: Ensure you have Python 3.12 installed on your system.
2. **Virtual Environment**: The workspace includes a virtual environment located in `virtualenv/`. Activate it before running commands:
   - **Windows (PowerShell)**:
     ```powershell
     .\virtualenv\Scripts\Activate.ps1
     ```
   - **Linux/macOS**:
     ```bash
     source virtualenv/bin/activate
     ```

---

## Step 1: Install Dependencies

To install the project in editable mode along with all development and testing packages, execute the following command from the repository root:

```bash
pip install -e .
```

This command parses `pyproject.toml` and installs Django, pytest, Ruff, pre-commit, and other required dependencies.

---

## Step 2: Environment Variables Setup

Create a `.env` file in the root of the project (or copy from `.env.example` once created):

```text
DEBUG=True
SECRET_KEY=dev-secret-key-1234567890
ALLOWED_HOSTS=localhost,127.0.0.1
DATABASE_URL=sqlite:///db.sqlite3
```

---

## Step 3: Run Database Migrations

Apply the standard Django initial migrations to set up the SQLite database:

```bash
python src/manage.py migrate
```

- **Expected Output**: A `db.sqlite3` file will be created in the `src/` directory, and console output will list all applied migrations with `[OK]`.

---

## Step 4: Verify the Development Server

Start the Django local development server:

```bash
python src/manage.py runserver
```

- **Expected Output**: The server starts successfully.
- **Verification**: Open [http://127.0.0.1:8000/](http://127.0.0.1:8000/) in your web browser. You should see Django's default welcome page.

---

## Step 5: Execute the Test Suite

Run the automated tests to verify that the testing setup is working correctly:

```bash
pytest
```

- **Expected Output**: pytest discovers and executes all tests in the project (showing `0 failures` or success).

---

## Step 6: Code Quality Checks

Run the Ruff linter and formatter to check the codebase for styling compliance:

```bash
ruff check src/
ruff format --check src/
```

- **Expected Output**: Ruff scans the Python files and reports no issues.

---

## Step 7: Configure Pre-Commit Hooks

Install the pre-commit hooks so that checks run automatically before every git commit:

```bash
pre-commit install
```

- **Expected Output**: `pre-commit installed at .git/hooks/pre-commit`.
