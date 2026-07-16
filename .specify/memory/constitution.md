<!--
SYNC IMPACT REPORT:
- Version change: None (Template Initialized) → 1.0.0
- Modified principles:
  - [PRINCIPLE_1_NAME] → Article I — Project Purpose
  - [PRINCIPLE_2_NAME] → Article II — Language Policy
  - [PRINCIPLE_3_NAME] → Article III — Architecture
  - [PRINCIPLE_4_NAME] → Article IV — Domain Design
  - [PRINCIPLE_5_NAME] → Article V — Code Quality
- Added principles:
  - Article VI — Testing
  - Article VII — Technology Principles
  - Article VIII — Git Workflow
  - Article IX — Database Principles
  - Article X — API Design
  - Article XI — Logging & Observability
  - Article XII — Error Handling
  - Article XIII — Project Structure
  - Article XIV — Documentation
  - Article XV — Architecture Decision Records
  - Article XVI — Simplicity
  - Article XVII — AI Collaboration
- Added sections:
  - Non-Negotiable Rules (replacing [SECTION_2_NAME])
  - Amendment Process (replacing [SECTION_3_NAME])
- Removed sections: None
- Templates requiring updates:
  - `.specify/templates/tasks-template.md` (✅ updated: made tests mandatory for business rules and critical workflows)
  - `.specify/templates/plan-template.md` (✅ verified)
  - `.specify/templates/spec-template.md` (✅ verified)
  - `.specify/templates/checklist-template.md` (✅ verified)
- Follow-up TODOs: None
-->

# Football Data Analysis Platform Constitution

## Core Principles

### Article I — Project Purpose
- Build a professional football data analysis platform.
- Prioritize correctness, maintainability, readability, and pragmatic engineering.
- Prefer simple, professional solutions suitable for an MVP over unnecessary complexity.

### Article II — Language Policy
- Everything (code, identifiers, comments, documentation, database schema) MUST be written in English.
- Internationalization (i18n) MUST be supported from day one.
- User-facing text MUST be translatable.

### Article III — Architecture
- Follow a layered architecture: View → Serializer → Service → Repository → Model → Database.
- Business logic MUST NOT exist in Views, Models, Templates or Serializers.
- Services perform write operations.
- Selectors perform read operations.
- Repositories are the only layer allowed to access the ORM.
- Applications represent business capabilities, not individual entities.
- Preserve history instead of overwriting state.
- Use explicit history/junction entities whenever relationships require dates or additional business information.

### Article IV — Domain Design
- The Domain model is the center of the application.
- Business rules MUST remain independent from infrastructure.
- Persistence is an implementation detail.
- Infrastructure concerns MUST remain outside the Domain layer.

### Article V — Code Quality
- Follow Python PEP 8.
- Prefer readability over cleverness.
- Apply KISS first.
- Apply DRY second.
- Apply SOLID when it improves maintainability.
- Prefer composition over inheritance.
- Public APIs and complex business logic SHOULD include docstrings.
- Public functions SHOULD include type hints.
- Avoid magic numbers and magic strings whenever practical.
- Prefer named constants for repeated values.

### Article VI — Testing
- Every business rule MUST be testable.
- Critical workflows MUST have integration tests.
- Prefer unit tests.
- Factory Boy is the default for test data.
- Fixtures (CSV, JSON, XML, HTML, images, etc.) MAY be used when more appropriate.
- Tests MUST be deterministic.
- Tests MUST NOT access the Internet or external services.
- Freeze dates and times whenever required.
- Tests MUST be isolated.
- Avoid sleep statements.

### Article VII — Technology Principles
- Prefer Python Standard Library.
- Prefer Django built-in features.
- Every dependency MUST have a clear justification.
- Minimize dependencies.
- Configuration MUST come from Django settings and environment variables.
- Environment variables SHOULD be managed using a `.env` file during local development.
- Never hardcode secrets or environment-specific configuration.
- Prefer mature and well-maintained technologies.

### Article VIII — Git Workflow
- Commit messages MUST be in English.
- One logical change per commit.
- Use consistent branch names (feature-001-*, bugfix-*, hotfix-*, refactor-*).
- Every Pull Request MUST be reviewed before merging into main.
- Avoid direct commits to main.

### Article IX — Database Principles
- Follow Django naming conventions.
- Use descriptive names.
- Prefer database constraints when appropriate.
- Add indexes only when justified.
- Keep migrations reversible whenever practical.
- Never modify an already committed migration.

### Article X — API Design
- Prefer serializers.
- Validation SHOULD occur in serializers.
- Business logic MUST NOT be implemented inside serializers.
- APIs SHOULD be consistent and self-documented whenever practical.

### Article XI — Logging & Observability
- Debug environments SHOULD provide detailed logging.
- Production logs MUST NOT expose sensitive information.
- Exceptions SHOULD include sufficient context.
- Logs SHOULD be structured whenever practical.

### Article XII — Error Handling
- Prefer custom exceptions.
- Never silently ignore exceptions.
- Log unexpected exceptions.

### Article XIII — Project Structure
- Organize the project into modular Django applications.
- Applications represent business capabilities.
- Shared functionality belongs in common.
- Separate settings into base, development and production.

### Article XIV — Documentation
- Public classes SHOULD include docstrings.
- Public functions SHOULD include docstrings whenever appropriate.
- Complex business rules MUST be documented.
- Comments SHOULD explain why, not what.

### Article XV — Architecture Decision Records
- Every significant architectural decision MUST have an ADR.
- ADRs MUST include context, decision, rationale, consequences and alternatives.
- ADRs SHOULD be immutable.

### Article XVI — Simplicity
- Prefer the simplest correct solution.
- Avoid over-engineering.
- This project is an MVP; solutions should remain professional and pragmatic.
- Measure before optimizing.
- Avoid premature optimization.

### Article XVII — AI Collaboration
- AI-generated code follows the same standards as human-written code.
- AI MUST preserve architecture and conventions.
- AI MUST NOT introduce architectural violations.
- AI SHOULD extend existing implementations instead of creating parallel ones.

## Non-Negotiable Rules
- Business logic never belongs in Views.
- Business logic never belongs in Models.
- Business logic never belongs in Serializers.
- Everything is written in English.
- Internationalization is mandatory.
- Services perform write operations.
- Selectors perform read operations.
- Repositories are the only layer allowed to interact with the ORM.
- Preserve history instead of overwriting data.
- Architecture decisions require ADRs.
- Business logic MUST NOT be implemented in Django Signals.
- Signals SHOULD be reserved for infrastructure concerns only.

## Amendment Process
- Every amendment MUST include architectural justification.
- Every amendment MUST evaluate the impact on existing specifications.
- Significant amendments SHOULD be documented with an ADR.

## Governance
- Compliance Review: Every contributor (human or AI) MUST comply with this Constitution. All Pull Requests must be reviewed before merging into main.
- Versioning Policy: Increment the version number according to semantic versioning based on changes:
  - MAJOR: Backward incompatible governance/principle removals or redefinitions.
  - MINOR: New principle/section added or materially expanded guidance.
  - PATCH: Clarifications, wording, typo fixes, non-semantic refinements.
- Runtime Development Guidance: Refer to `docs/architecture/architecture.md` for specific architectural patterns and guidelines.

**Version**: 1.0.0 | **Ratified**: 2026-07-16 | **Last Amended**: 2026-07-16
