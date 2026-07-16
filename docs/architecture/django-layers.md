# Django Layers

## Views

Responsibilities:

- Receive HTTP requests.
- Return HTTP responses.
- Delegate business logic to Services.

Views must remain thin.

---

## Forms / Serializers

Responsibilities:

- Validate input.
- Transform data.

Business logic is not allowed.

---

## Services

Responsibilities:

- Execute business rules.
- Coordinate repositories.
- Execute analytics.
- Execute imports.
- Coordinate transactions.

All business logic belongs here.

---

## Repositories

Responsibilities:

- Interact with Django ORM.
- Encapsulate database queries.

Repositories must not contain business logic.

---

## Models

Responsibilities:

- Represent domain entities.
- Define relationships.
- Provide entity-specific behavior.

Models should not orchestrate business processes.

---

## Dependency Flow

```
View
    ↓
Form / Serializer
    ↓
Service
    ↓
Repository
    ↓
Model
```

Dependencies always point downward.

Reverse dependencies are not allowed.