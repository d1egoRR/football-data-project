# ADR-002 – Django as the System Core

## Status

Accepted

## Decision

Django is the central application framework.

It is responsible for:

- Web interface
- REST API
- Business logic
- Analytics
- Data processing
- Persistence

No external backend services will be introduced during the MVP.

## Rationale

Keeping all functionality inside Django reduces complexity and accelerates development while preserving the option to extract services in the future.