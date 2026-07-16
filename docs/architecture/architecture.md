# Project Architecture

## Overview

This project follows a **Modular Monolith** architecture with **Django as the application core**.

The architecture prioritizes:

- Simplicity
- Low coupling
- High cohesion
- Maintainability
- Testability
- Incremental evolution

The project is designed as an MVP. New architectural patterns should only be introduced when justified by real project needs.

---

# Architectural Principles

- Django is the system core.
- Business logic belongs to Services.
- Repositories are responsible only for ORM access.
- Models represent domain entities and contain only entity-specific behavior.
- Views remain thin.
- Forms and Serializers validate input.
- Applications communicate only through their public API.
- History is preserved whenever business rules require it.

---

# Layers

```
Presentation
    ↓
Application
    ↓
Persistence
```

## Presentation

Responsible for:

- Views
- Templates
- Forms
- Serializers

Contains no business logic.

---

## Application

Responsible for:

- Services
- Business Rules
- Analytics
- Data Import
- Data Processing

Contains all business logic.

---

## Persistence

Responsible for:

- Repositories
- Models
- Django ORM

Contains no business logic.

---

# Request Flow

```
Request
    ↓
View
    ↓
Form / Serializer
    ↓
Service
    ↓
Repository
    ↓
Model
    ↓
Database
    ↓
Response
```

---

# Application Communication

Applications communicate only through their public API.

Allowed:

```python
from apps.players.api import get_player
```

Forbidden:

```python
from apps.players.services import ...
from apps.players.repositories import ...
from apps.players.models import ...
```

---

# Historical Principle

The system preserves history instead of overwriting state whenever historical information is relevant.

Historical relationships should be modeled explicitly.

Example:

Player ← PlayerClubHistory → Club

---

# New Applications

Create a new Django application only when introducing a new business capability.

Do not create one application per entity.

---

# Testing

- Unit tests live inside each application.
- pytest is the default testing framework.
- factory_boy is used for factories.
- Integration tests are created only when interaction between applications must be verified.