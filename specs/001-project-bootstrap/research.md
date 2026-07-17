# Research: Initial Project Bootstrap

This document details the architectural and technical decisions made during the planning of the Initial Project Bootstrap phase for the Football Data Analysis Platform.

## 1. Dependency Management & Build Backend

### Decision
Use **PEP 621** compliant `pyproject.toml` with the `setuptools.build_meta` build system backend for dependency management and project metadata.

### Rationale
- **Standards Compliance**: PEP 621 defines a standard way to specify project metadata in `pyproject.toml`.
- **Minimal Tooling**: Using standard `pip` and `setuptools` avoids adding complex toolchain dependencies like Poetry or Hatch, which is aligned with the Constitution's simplicity rule (Article XVI).
- **Editable Installs**: `setuptools` natively supports editable installs (`pip install -e .`), allowing seamless local development where changes in `src/` are immediately reflected.

### Alternatives Considered
- **requirements.txt**: Replaced because it does not define the project itself as an installable package and is not a modern standard.
- **Poetry**: Rejected because it introduces additional dependencies and complex lockfile behaviors that are unnecessary for the bootstrapping phase of this MVP.

---

## 2. Django Settings Modularization

### Decision
Structure the Django settings using a settings package directory at `src/config/settings/` containing:
- `base.py`: Common configurations (installed apps, middleware, password validators, templates, etc.).
- `development.py`: Development-specific configuration (SQLite, DEBUG=True, console email backend).
- `production.py`: Production-specific configuration (DEBUG=False, strict security settings, external database).

### Rationale
- **Isolation**: Keeps development and production settings completely separate.
- **Security**: Prevents development secrets or configurations (e.g. `DEBUG = True`) from accidentally running in production environments.
- **Organization**: Promotes clean organization of platform setup as required by **FR-003** and the Constitution (**Article XIII**).

### Alternatives Considered
- **Single `settings.py` file with conditional blocks**: Rejected because it leads to messy code, hard-to-maintain files, and a higher risk of deploying dev configs to production.

---

## 3. Environment Variables & Secret Management

### Decision
Use `django-environ` to load environment variables from a `.env` file during local development.

### Rationale
- **Twelve-Factor App**: Externalizing configuration via environment variables is a key practice.
- **Rich Parsing**: `django-environ` supports type casting (e.g. `bool`, `list`) and database URL parsing, making configuration mapping robust and clean.
- **SQLite Fallback**: Allows a fallback default database configuration to keep developer setup simple.

### Alternatives Considered
- **python-dotenv**: Replaced because it only loads environment variables into `os.environ` and lacks built-in typing/casting or DB URL parsing support, meaning we would have to write custom parsing code in Django settings.

---

## 4. Testing Framework

### Decision
Use `pytest` combined with `pytest-django` and configure `factory-boy` as the default test data generation library.

### Rationale
- **Test Discoverability**: Pytest automatically discovers test files, classes, and methods without complex setups.
- **Clean Syntax**: Pytest assertions are standard Python `assert` statements rather than `self.assertEqual(...)` style.
- **Constitution Compliance**: The Constitution explicitly states:
  - "Every business rule MUST be testable" (Article VI).
  - "Factory Boy is the default for test data" (Article VI).
- **Integration**: `pytest-django` provides excellent fixtures for transaction isolation and database configuration.

### Alternatives Considered
- **Django standard TestCase (`unittest` style)**: Rejected due to verbose test writing and lack of the robust pytest fixture ecosystem.

---

## 5. Code Quality & Formatting

### Decision
Use `Ruff` as the unified linter, formatter, and import sorter, configured via `pyproject.toml`.

### Rationale
- **Performance**: Ruff is implemented in Rust and is orders of magnitude faster than Black/Flake8/isort.
- **Unified Configuration**: Consolidates multiple tool configurations (black, flake8, isort, autoflake) under a single tool and a single file (`pyproject.toml`).
- **Pre-commit Integration**: Integrates directly and lightweight with `pre-commit`.

### Alternatives Considered
- **Black + Flake8 + isort**: Rejected because it requires maintaining three separate tools and configurations, and execution time is significantly higher.
