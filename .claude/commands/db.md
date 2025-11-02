---
description: Database operations - create models, migrations, seed data, or reset database
argument-hint: <action> [model-name] [options]
allowed-tools: Read, Write, Edit, Bash, Glob
---

Manage database models, migrations, and data.

**Actions:** model | migrate | seed | reset | status

**Usage:**
- `/db model team_member` - Create model + schema + CRUD
- `/db model` - Create all missing models
- `/db migrate "add linkedin url"` - Create and apply migration
- `/db seed` - Seed database with sample data
- `/db reset` - Reset database (dev only!)
- `/db status` - Show current migration status

**Arguments:** $ARGUMENTS

Based on the action:

1. **model** - Create:
   - SQLAlchemy model in `backend/app/models/{name}.py`
   - Pydantic schemas in `backend/app/schemas/{name}.py`
   - CRUD operations in `backend/app/crud/{name}.py`
   - Update imports in `backend/app/db/base.py`
   - Follow DATABASE_SCHEMA in PROJECT_PLAN.md

2. **migrate** - Create and apply migration:
   - Run `uv run alembic revision --autogenerate -m "$message"`
   - Review generated migration
   - Apply with `uv run alembic upgrade head`
   - Show current database version

3. **seed** - Populate database:
   - Create/update `backend/scripts/seed_data.py`
   - Add sample data for all models
   - Run seed script
   - Report what was created

4. **reset** - Reset database (development only):
   - Confirm this is development environment
   - Run `uv run alembic downgrade base`
   - Run `uv run alembic upgrade head`
   - Run seed script

5. **status** - Show migration info:
   - Run `uv run alembic current`
   - Run `uv run alembic history`
   - Show pending migrations

Check FOLDER_STRUCTURE.md for file organization patterns.

Report completion and any issues.
