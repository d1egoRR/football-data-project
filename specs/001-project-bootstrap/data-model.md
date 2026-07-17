# Data Model: Initial Project Bootstrap

This document details the data models configured during the bootstrap phase of the Football Data Analysis Platform.

## Domain Models
No custom business domain models are defined in this bootstrapping phase, as it is strictly focused on technical infrastructure configuration. Custom models for football data analysis (teams, players, matches, statistics, etc.) will be designed and implemented in subsequent features.

## Django Built-in System Models
The initial database schema only contains the standard, built-in Django application models used for authentication, content types, administration, and session tracking:

### User & Group (from `django.contrib.auth`)
- **User**: Represents developer or administrative users.
  - Fields: `id`, `username`, `password`, `email`, `first_name`, `last_name`, `is_staff`, `is_active`, `is_superuser`, `last_login`, `date_joined`.
- **Group**: Represents groups of users for permissions management.
  - Fields: `id`, `name`.

### Permission (from `django.contrib.auth`)
- Represents permissions mapped to user groups or individual users.
  - Fields: `id`, `name`, `content_type_id`, `codename`.

### ContentType (from `django.contrib.contenttypes`)
- Tracks all models installed in the application.
  - Fields: `id`, `app_label`, `model`.

### Session (from `django.contrib.sessions`)
- Stores temporary user session data.
  - Fields: `session_key`, `session_data`, `expire_date`.

### Migration (from `django.db.migrations`)
- Tracks applied database schema changes.
  - Fields: `id`, `app`, `name`, `applied`.

## Database Schema Configuration
- **Database Engine**: SQLite 3 (stored locally in `src/db.sqlite3` during development).
- **Environment Key**: `DATABASE_URL` (loaded via `django-environ`).
  - *Default configuration*: `sqlite:///db.sqlite3` (relative to the Django project base directory).
