# Tasks: Initial Project Bootstrap

**Input**: Design documents from `/specs/001-project-bootstrap/`

**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, quickstart.md

**Tests**: Running the testing verification suite and checking linting/formatting are required to verify the bootstrap.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- Paths assume single project layout at repository root (`src/`, `tests/`) as determined in plan.md.

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and configuration files

- [ ] T001 [P] Configure repository ignore rules in [.gitignore](file:///c:/Users/Diego/Desktop/ANALISTA%20DE%20DATOS%20DE%20FUTBOL/football_projects/.gitignore) to exclude virtual environments, IDE files, cache files, env files, and SQLite databases
- [ ] T002 Create dependency structure and metadata settings in [pyproject.toml](file:///c:/Users/Diego/Desktop/ANALISTA%20DE%20DATOS%20DE%20FUTBOL/football_projects/pyproject.toml)
- [ ] T003 [P] Configure Ruff linting and formatting settings in [pyproject.toml](file:///c:/Users/Diego/Desktop/ANALISTA%20DE%20DATOS%20DE%20FUTBOL/football_projects/pyproject.toml)
- [ ] T004 [P] Configure pytest and pytest-django settings in [pyproject.toml](file:///c:/Users/Diego/Desktop/ANALISTA%20DE%20DATOS%20DE%20FUTBOL/football_projects/pyproject.toml)
- [ ] T005 [P] Create git hooks configuration in [.pre-commit-config.yaml](file:///c:/Users/Diego/Desktop/ANALISTA%20DE%20DATOS%20DE%20FUTBOL/football_projects/.pre-commit-config.yaml) to run Ruff checks automatically
- [ ] T006 [P] Create local environment variables template in [.env.example](file:///c:/Users/Diego/Desktop/ANALISTA%20DE%20DATOS%20DE%20FUTBOL/football_projects/.env.example)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core directories and environment file creation

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [ ] T007 Create source [src/](file:///c:/Users/Diego/Desktop/ANALISTA%20DE%20DATOS%20DE%20FUTBOL/football_projects/src) and test [tests/](file:///c:/Users/Diego/Desktop/ANALISTA%20DE%20DATOS%20DE%20FUTBOL/football_projects/tests) base directories
- [ ] T008 Create local configuration file [.env](file:///c:/Users/Diego/Desktop/ANALISTA%20DE%20DATOS%20DE%20FUTBOL/football_projects/.env) copying keys from .env.example

**Checkpoint**: Foundation ready - user story implementation can now begin

---

## Phase 3: User Story 1 - Developer Environment Verification (Priority: P1) 🎯 MVP

**Goal**: Establish runnable Django application with virtual environment, settings, database, and migrations

**Independent Test**: Running the local Django development server and accessing the welcome page.

### Implementation for User Story 1

- [ ] T009 [US1] Install package dependencies in editable mode using `pip install -e .`
- [ ] T010 [US1] Initialize Django project structure under [src/config/](file:///c:/Users/Diego/Desktop/ANALISTA%20DE%20DATOS%20DE%20FUTBOL/football_projects/src/config) and [src/manage.py](file:///c:/Users/Diego/Desktop/ANALISTA%20DE%20DATOS%20DE%20FUTBOL/football_projects/src/manage.py)
- [ ] T011 [US1] Create settings isolation package at [src/config/settings/](file:///c:/Users/Diego/Desktop/ANALISTA%20DE%20DATOS%20DE%20FUTBOL/football_projects/src/config/settings) with `__init__.py`, `base.py`, `development.py`, and `production.py`
- [ ] T012 [US1] Configure settings loading from environment using django-environ in [src/config/settings/development.py](file:///c:/Users/Diego/Desktop/ANALISTA%20DE%20DATOS%20DE%20FUTBOL/football_projects/src/config/settings/development.py) and [src/config/settings/base.py](file:///c:/Users/Diego/Desktop/ANALISTA%20DE%20DATOS%20DE%20FUTBOL/football_projects/src/config/settings/base.py), ensuring a clear error message is raised if SECRET_KEY is missing
- [ ] T013 [US1] Apply default Django database migrations using `python src/manage.py migrate` to generate the SQLite database file
- [ ] T014 [US1] Verify local server runs successfully using `python src/manage.py runserver` and accesses the root welcome page

**Checkpoint**: At this point, the Django local development server is fully operational.

---

## Phase 4: User Story 2 - Automated Testing Verification (Priority: P2)

**Goal**: Configure pytest and verify execution of initial tests

**Independent Test**: Running `pytest` discovers and executes bootstrap tests with zero failures.

### Implementation for User Story 2

- [ ] T015 [US2] Create test configuration fixture file [tests/conftest.py](file:///c:/Users/Diego/Desktop/ANALISTA%20DE%20DATOS%20DE%20FUTBOL/football_projects/tests/conftest.py) setting Django testing variables
- [ ] T016 [P] [US2] Create a basic dummy test in [tests/test_bootstrap.py](file:///c:/Users/Diego/Desktop/ANALISTA%20DE%20DATOS%20DE%20FUTBOL/football_projects/tests/test_bootstrap.py) to assert environment capability and database connectivity
- [ ] T017 [US2] Run testing suite using `pytest` command to ensure correct test discovery and execution

**Checkpoint**: At this point, the testing pipeline is functional and ready for future features.

---

## Phase 5: User Story 3 - Code Quality and Formatting Verification (Priority: P2)

**Goal**: Enforce code styles, lint rules, and git commit quality gates

**Independent Test**: Executing Ruff formatting check and verification of pre-commit execution.

### Implementation for User Story 3

- [ ] T018 [US3] Run Ruff checks (`ruff check src/` and `ruff format --check src/`) on Python files under `src/` to ensure PEP 8 formatting rules are satisfied
- [ ] T019 [US3] Configure git pre-commit hooks locally with `pre-commit install` and verify it runs successfully during commit check

**Checkpoint**: At this point, formatting and code style guidelines are automatically enforced.

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Complete developer documentations and verify end-to-end setups

- [ ] T020 [P] Write comprehensive developer setup instructions in [README.md](file:///c:/Users/Diego/Desktop/ANALISTA%20DE%20DATOS%20DE%20FUTBOL/football_projects/README.md)
- [ ] T021 Run all steps in [quickstart.md](file:///c:/Users/Diego/Desktop/ANALISTA%20DE%20DATOS%20DE%20FUTBOL/football_projects/specs/001-project-bootstrap/quickstart.md) to confirm all acceptance criteria are fully met

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies.
- **Foundational (Phase 2)**: Depends on Setup completion. BLOCKS all subsequent user stories.
- **User Stories (Phase 3+)**: All depend on Foundational completion.
  - User Story 1 (P1) is the MVP and must be completed first.
  - User Story 2 (P2) and User Story 3 (P2) can follow sequentially or in parallel.
- **Polish (Phase 6)**: Depends on all user stories being complete.

### Parallel Opportunities

- Tasks marked with `[P]` (T001, T003, T004, T005, T006, T016, T020) can be executed in parallel since they involve separate files and have no interdependencies.

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup configuration files.
2. Complete Phase 2: Create base directories and local `.env` file.
3. Complete Phase 3: Setup python package and run django server.
4. Validate that User Story 1 works independently.
