# ADR-003 – Application Communication

## Status

Accepted

## Decision

Applications communicate only through their public API modules.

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

## Rationale

This rule minimizes coupling, improves encapsulation and allows internal implementation changes without affecting other applications.