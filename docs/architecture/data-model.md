# Data Model

**Version:** 0.1 (Draft)

**Status:** Living Document

---

# 1. Purpose

This document defines the initial domain data model for the Football Analytics project.

Its purpose is to establish a shared understanding of the core business entities, their relationships, and the design principles that will guide future implementation.

This document is intentionally technology-agnostic. It describes the domain model rather than any specific database schema or framework implementation.

---

# 2. Scope

This version focuses exclusively on the Minimum Viable Product (MVP).

Only the entities required for the first project milestones are included.

The model is expected to evolve as additional functionality, analytical capabilities, and external data providers are incorporated.

---

# 3. Living Document

This document is not a permanent contract.

It represents the team's current understanding of the football domain and the project's requirements.

The model may evolve based on:

- Better understanding of external datasets
- ETL implementation discoveries
- New analytical requirements
- Architectural improvements
- ADR (Architecture Decision Records)

Changes to this document should be considered a normal part of the project's evolution.

---

# 4. Design Principles

## Domain First

The model represents football concepts, not the structure of any specific data provider.

StatsBomb, Wyscout, Opta, FBRef, Understat, or future providers should be treated as external sources.

The internal domain model should remain as stable as possible.

---

## Single Source of Truth

Imported data should only exist once.

Duplicated information should be avoided whenever possible.

---

## Raw Data First

Raw imported data should be preserved.

Derived metrics should never replace original provider data.

---

## Separation of Concerns

The domain model should remain independent from:

- ETL implementation
- Database technology
- API design
- Visualization layer
- Machine Learning models

---

## Extensibility

The model should support future expansion without requiring major redesign.

Future providers should be integrated through adapters rather than changing the domain model.

---

# 5. External Data Providers

The project will consume data from external football providers.

Examples include:

- StatsBomb
- Wyscout
- Opta
- FBRef
- Understat

At the time of writing, only StatsBomb is planned for the MVP.

However, the complete provider schema has not yet been analyzed.

Consequently, this model should be considered an initial approximation of the expected domain.

The ETL layer will be responsible for translating provider-specific structures into the internal domain model.

---

# 6. Core Entities (MVP)

The MVP includes the following domain entities:

- Competition
- Season
- Team
- Player
- Match
- Lineup
- Event

These entities are sufficient to support:

- Data ingestion
- Exploratory analysis
- Basic football visualizations
- Initial statistics
- Future analytical models

---

# 7. Entity Overview

## Competition

Represents an official football competition.

Examples:

- FIFA World Cup
- UEFA Champions League
- Premier League

---

## Season

Represents one edition of a competition.

Example:

Premier League 2023/2024

---

## Team

Represents a football club or national team.

---

## Player

Represents a football player.

Players should exist independently of any specific match.

---

## Match

Represents one football match.

A match belongs to:

- one competition
- one season

A match contains:

- home team
- away team
- events
- lineups

---

## Lineup

Represents player participation in a specific match.

Stores match-specific information such as:

- starting XI
- substitute
- position
- shirt number

---

## Event

Represents an on-ball or match event.

Initially, all provider events will be represented using a single Event entity.

Examples include:

- Pass
- Shot
- Carry
- Duel
- Dribble
- Interception
- Ball Recovery
- Pressure
- Clearance
- Block
- Goalkeeper Action
- Substitution
- Foul
- Miscontrol

Future versions may specialize certain event types if necessary.

---

# 8. Relationships

Competition

→ Seasons

Season

→ Matches

Match

→ Home Team

Match

→ Away Team

Match

→ Events

Match

→ Lineups

Player

→ Lineups

Player

→ Events

Team

→ Events

---

# 9. Entity Relationship Diagram

```mermaid
erDiagram

Competition ||--o{ Season : contains

Season ||--o{ Match : includes

Team ||--o{ Match : home

Team ||--o{ Match : away

Match ||--o{ Lineup : has

Player ||--o{ Lineup : participates

Match ||--o{ Event : contains

Player ||--o{ Event : performs

Team ||--o{ Event : belongs_to
```

---

# 10. Data Lifecycle

The expected data flow is:

External Provider

↓

ETL Adapter

↓

Internal Domain Model

↓

Database

↓

Analytics

↓

Visualizations

↓

Machine Learning

External provider schemas should never directly define the internal model.

---

# 11. Derived Data

Calculated metrics are outside the scope of the raw domain model.

Examples include:

- Expected Goals (xG)
- Expected Assists (xA)
- Expected Threat (xT)
- Progressive Passes
- Possession Value
- Team Metrics
- Player Ratings

These datasets should be generated by analytical processes rather than imported directly.

---

# 12. Naming Conventions

Entity names should use singular nouns.

Examples:

- Competition
- Match
- Player

Avoid provider-specific terminology whenever possible.

---

# 13. Future Evolution

The following entities are intentionally excluded from the MVP:

- Tracking Data
- StatsBomb 360
- Freeze Frame
- Coach
- Referee
- Stadium
- Injury
- Transfer
- Contract
- Team Metrics
- Player Metrics
- Tactical Models
- Scouting Reports

They may be incorporated in future versions as the project evolves.

---

# 14. Stable Internal Identifiers

Whenever possible, domain entities should maintain their own internal identifiers.

External provider identifiers must be preserved as external references rather than becoming the primary identity of the domain model.

This allows multiple providers to coexist in the future without changing the internal architecture.


# 15. Version History

| Version | Status | Notes |
|----------|--------|-------|
| 0.1 | Draft | Initial MVP domain model |