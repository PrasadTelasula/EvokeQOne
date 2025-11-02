---
description: Create, test, or document REST API endpoints with full CRUD operations
argument-hint: <action> <endpoint-name> [options]
allowed-tools: Read, Write, Edit, Bash, Glob, Grep
---

Create, test, or document REST API endpoints.

**Actions:** create | test | doc | all

**Usage:**
- `/api create team-members` - Create new endpoint with CRUD
- `/api test team-members` - Generate and run tests
- `/api doc team-members` - Generate API documentation
- `/api all team-members` - Create endpoint + tests + docs

**Arguments:** $ARGUMENTS

Based on the action and endpoint name:

1. **create** - Generate:
   - Route handler in `backend/app/api/v1/endpoints/{name}.py`
   - Register in router
   - Add authentication/authorization as needed
   - Follow patterns from existing endpoints in @backend/app/api/v1/endpoints/

2. **test** - Generate:
   - Integration tests in `tests/integration/test_api_{name}.py`
   - Test all CRUD operations
   - Test auth/validation
   - Run tests with `uv run pytest`

3. **doc** - Generate:
   - API documentation examples
   - Request/response schemas
   - Usage examples with curl

4. **all** - Do all of the above

Check PROJECT_PLAN.md for requirements and FOLDER_STRUCTURE.md for file organization.

Report what was created and next steps.
