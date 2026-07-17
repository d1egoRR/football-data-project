# Football Data Analysis Platform

This is a professional football data analysis platform built with Python and Django. This repository houses the codebase, technical specifications, and development workflow setups.

## Tech Stack
* **Language**: Python 3.12+
* **Framework**: Django 6.0+
* **Configuration**: `django-environ` (configured via `.env`)
* **Database**: SQLite 3 (local development)
* **Testing**: `pytest`, `pytest-django`, `factory-boy`
* **Linter & Formatter**: `Ruff`
* **Git Quality Gates**: `pre-commit` (configured with Ruff hooks)

---

## Getting Started

Follow these steps to set up your local development environment:

### 1. Activate the Virtual Environment
Activate the pre-existing virtual environment:
* **Windows (PowerShell)**:
  ```powershell
  .\virtualenv\Scripts\Activate.ps1
  ```
* **Linux/macOS**:
  ```bash
  source virtualenv/bin/activate
  ```

### 2. Install Project Dependencies
Install the package in editable mode along with development and testing dependencies:
```bash
pip install -e .
```

### 3. Setup Local Environment Variables
Create a `.env` file at the repository root by copying the template keys:
```bash
cp .env.example .env
```
Ensure that required variables are filled, particularly `SECRET_KEY` and `DEBUG`. The application will throw a clear `ImproperlyConfigured` exception at startup if `SECRET_KEY` is missing.

### 4. Run Initial Database Migrations
Create the SQLite database and apply default Django migrations:
```bash
python src/manage.py migrate
```

### 5. Launch the Local Development Server
Start the Django development server:
```bash
python src/manage.py runserver
```
Navigate to [http://127.0.0.1:8000/](http://127.0.0.1:8000/) in your browser to verify that the welcome page loads successfully.

---

## Code Quality & Verification Tools

### Running Tests
Execute the automated test suite with pytest:
```bash
pytest
```

### Code Formatting and Linting
We use `Ruff` to enforce style guide compliance (PEP 8) and sort imports:
```bash
# Run linting check
ruff check src/

# Run formatting check
ruff format --check src/

# Auto-fix linting issues and sort imports
ruff check --fix src/

# Auto-format files
ruff format src/
```

### pre-commit Hooks
Register the pre-commit configuration locally to run code styling checks automatically before every commit:
```bash
pre-commit install
```
On subsequent git commits, pre-commit will run Ruff checks and formatters on staged files.
