# Repository Structure

```
football_projects/
│
├── .specify/
├── docs/
│
├── src/
│   ├── apps/
│   ├── config/
│   ├── core/
│   ├── shared/
│   └── manage.py
│
├── data/
├── scripts/
├── requirements/
│
├── pyproject.toml
└── .gitignore
```

## apps

Contains every Django application.

Each application represents an independent business capability.

---

## config

Contains Django configuration.

```
config/
    settings/
        base.py
        development.py
        production.py
```

---

## core

Global project components.

Examples:

- Base models
- Base repositories
- Base services
- Shared exceptions

---

## shared

Reusable utilities.

No business logic.

---

## data

Storage for imported and generated datasets.

Examples:

- Raw data
- Processed data
- Temporary files

---

## scripts

Maintenance and utility scripts.

No business logic should live here.