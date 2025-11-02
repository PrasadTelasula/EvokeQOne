# Quick Test Reference - QA Team Portal

**One-page reference for running tests quickly**

---

## Setup (One-time)

```bash
# Backend: Create test database
createdb test_qa_portal

# Frontend: Install Playwright browsers
cd frontend
npm install --save-dev @axe-core/playwright
npx playwright install
```

---

## Run All Tests

```bash
# From project root
./run-all-tests.sh
```

---

## Backend Tests

```bash
cd backend

# All tests with coverage
uv run pytest --cov=app --cov-report=html

# Unit tests only
uv run pytest tests/unit/ -v

# Integration tests only
uv run pytest tests/integration/ -v

# Specific test file
uv run pytest tests/unit/test_team_crud.py -v

# View coverage
open htmlcov/index.html
```

---

## Frontend Component Tests

```bash
cd frontend

# All tests with coverage
npm run test:coverage

# Watch mode (auto-rerun on changes)
npm run test -- --watch

# UI mode
npm run test:ui

# View coverage
open coverage/index.html
```

---

## Frontend E2E Tests

```bash
cd frontend

# All E2E tests
npm run e2e

# With UI (interactive mode)
npm run e2e:ui

# Headed mode (see browser)
npx playwright test --headed

# Debug specific test
npx playwright test auth.spec.ts --debug

# Specific browser
npx playwright test --project=chromium
npx playwright test --project=firefox
npx playwright test --project=webkit

# View report
npx playwright show-report
```

---

## Quick Test Commands

```bash
# Backend: Test specific CRUD
uv run pytest tests/unit/test_team_crud.py::TestTeamMemberCRUD::test_create_team_member -v

# Frontend: Test specific component
npm run test -- Header.test.tsx

# E2E: Test specific workflow
npx playwright test team-management.spec.ts
```

---

## Coverage Targets

- Backend: 80%+
- Frontend: 70%+

---

## Files Created

**Backend Tests:** 14 files
- `/Users/prasad/Documents/projects/EvokeQOne/backend/tests/unit/` (7 files)
- `/Users/prasad/Documents/projects/EvokeQOne/backend/tests/integration/` (7 files)

**Frontend Tests:** 9 files
- `/Users/prasad/Documents/projects/EvokeQOne/frontend/src/__tests__/` (5 files)
- `/Users/prasad/Documents/projects/EvokeQOne/frontend/tests/e2e/` (5 files)

**Documentation:**
- `/Users/prasad/Documents/projects/EvokeQOne/TESTING_GUIDE.md` (Full guide)
- `/Users/prasad/Documents/projects/EvokeQOne/TEST_SUITE_SUMMARY.md` (Detailed summary)
- `/Users/prasad/Documents/projects/EvokeQOne/run-all-tests.sh` (Test runner script)

---

## Troubleshooting

**Backend tests fail with database error:**
```bash
# Ensure PostgreSQL is running
pg_isready

# Recreate test database
dropdb test_qa_portal
createdb test_qa_portal
```

**Frontend E2E tests fail:**
```bash
# Reinstall browsers
npx playwright install
```

**Import errors:**
```bash
# Backend
cd backend && uv sync

# Frontend
cd frontend && rm -rf node_modules && npm install
```

---

## Full Documentation

For detailed information, see:
- `/Users/prasad/Documents/projects/EvokeQOne/TESTING_GUIDE.md`
- `/Users/prasad/Documents/projects/EvokeQOne/TEST_SUITE_SUMMARY.md`
