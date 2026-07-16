# ADR-001 – Modular Monolith

## Status

Accepted

## Decision

The project adopts a Modular Monolith architecture.

## Rationale

- Simpler development.
- Easier deployment.
- Lower operational complexity.
- Easier testing.
- Future extraction into independent services remains possible.

## Consequences

The application is deployed as a single Django project while maintaining clear module boundaries.