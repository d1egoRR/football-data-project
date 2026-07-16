# Architecture

## Overview

This project follows a layered architecture.

View
↓
Serializer
↓
Service
↓
Repository
↓
Model
↓
Database

Selectors are responsible for read operations.

Business logic MUST NOT exist in Views, Models or Serializers.

## Repository Structure

- docs/
- src/
  - requirements/
  - scripts/
  - config/
  - apps/
    - football/
    - common/
    - statistics/
    - reports/
    - integrations/

## Football Domain

Core entities:
- Country
- Competition
- Season
- Club
- Team
- Player
- Coach
- Referee
- Venue
- Match
- MatchEvent
- Formation
- Lineup

Historical entities:
- PlayerClubHistory
- CoachClubHistory
- PlayerNationalTeamHistory
- PlayerPositionHistory

## Historical Principle

The system preserves history instead of overwriting state.

Player <-- PlayerClubHistory --> Club

PlayerClubHistory:
- player
- club
- start_date
- end_date
- shirt_number
- contract_type
- is_loan

Explicit junction entities SHALL be used for many-to-many relationships whenever historical information or business attributes are required.

Example:

Player <-- PlayerCompetition --> Competition

PlayerCompetition may contain:
- player
- competition
- season
- registration_date
- deregistration_date

## Internal Structure

football/
- models/
- services/player/
  - create_player.py
  - update_player.py
  - transfer_player.py
- repositories/player/
- selectors/player/
- validators/
- exceptions/
- constants/
- choices/
- permissions/
- admin/

## Responsibilities

Views:
- HTTP only

Serializers:
- Validation

Services:
- Business logic

Repositories:
- ORM access

Selectors:
- Read-only queries

Models:
- Persistence

## New Apps

Create a new app only for an independent business capability.
Do not create one app per entity.

## Testing

Mirror production structure whenever practical.
