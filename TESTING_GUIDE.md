# Testing Guide - QA Team Portal

This guide provides comprehensive information on running, writing, and maintaining tests for the QA Team Portal project.

## Table of Contents

1. [Test Structure](#test-structure)
2. [Backend Tests](#backend-tests)
3. [Frontend Tests](#frontend-tests)
4. [Running Tests](#running-tests)
5. [Test Coverage](#test-coverage)
6. [Writing Tests](#writing-tests)
7. [Continuous Integration](#continuous-integration)

---

## Test Structure

```
backend/
├── tests/
│   ├── conftest.py              # Pytest fixtures and configuration
│   ├── unit/                    # Unit tests for CRUD operations
│   │   ├── test_team_crud.py
│   │   ├── test_updates_crud.py
│   │   ├── test_tools_crud.py
│   │   ├── test_resources_crud.py
│   │   ├── test_research_crud.py
│   │   ├── test_audit_logging.py
│   │   └── test_file_validation.py
│   └── integration/             # Integration tests for API endpoints
│       ├── test_api_auth.py
│       ├── test_api_team.py
│       ├── test_api_updates.py
│       ├── test_api_tools.py
│       ├── test_api_resources.py
│       ├── test_api_research.py
│       └── test_api_audit.py

frontend/
├── src/
│   └── __tests__/               # Component tests with React Testing Library
│       ├── Header.test.tsx
│       ├── LoginPage.test.tsx
│       ├── Dashboard.test.tsx
│       ├── DataTable.test.tsx
│       └── FileUploader.test.tsx
└── tests/
    └── e2e/                     # End-to-end tests with Playwright
        ├── auth.spec.ts
        ├── team-management.spec.ts
        ├── updates-management.spec.ts
        ├── file-upload.spec.ts
        └── accessibility.spec.ts
```

---

## Backend Tests

### Prerequisites

```bash
cd backend

# Install dependencies
uv pip install -e ".[dev]"

# Set up test database
# Create a PostgreSQL database named 'test_qa_portal'
createdb test_qa_portal

# Update .env or conftest.py with test database URL:
# TEST_DATABASE_URL="postgresql+asyncpg://test_user:test_pass@localhost:5432/test_qa_portal"
```

### Running Backend Tests

```bash
cd backend

# Run all tests
uv run pytest

# Run with verbose output
uv run pytest -v

# Run specific test file
uv run pytest tests/unit/test_team_crud.py

# Run specific test class
uv run pytest tests/unit/test_team_crud.py::TestTeamMemberCRUD

# Run specific test
uv run pytest tests/unit/test_team_crud.py::TestTeamMemberCRUD::test_create_team_member

# Run only unit tests
uv run pytest tests/unit/

# Run only integration tests
uv run pytest tests/integration/

# Run with coverage
uv run pytest --cov=app --cov-report=html

# Open coverage report
open htmlcov/index.html
```

### Backend Test Types

#### Unit Tests
- **Purpose:** Test individual CRUD operations in isolation
- **Location:** `tests/unit/`
- **Coverage Target:** 80%+

**Example:**
```python
async def test_create_team_member(db_session, admin_user):
    """Test creating a team member."""
    team_member_in = TeamMemberCreate(
        full_name="John Doe",
        role="QA Engineer",
    )

    team_member = await crud_team_member.create_team_member(
        db_session, team_member_in, admin_user.id
    )

    assert team_member.full_name == "John Doe"
```

#### Integration Tests
- **Purpose:** Test API endpoints with full request/response cycle
- **Location:** `tests/integration/`
- **Coverage Target:** All API endpoints

**Example:**
```python
async def test_create_team_member_as_admin(client, admin_headers):
    """Admin can create a team member."""
    response = await client.post(
        "/api/v1/admin/team-members",
        json={"full_name": "John Doe", "role": "QA Engineer"},
        headers=admin_headers,
    )

    assert response.status_code == 201
    assert response.json()["full_name"] == "John Doe"
```

---

## Frontend Tests

### Prerequisites

```bash
cd frontend

# Install dependencies
npm install

# Install axe-core for accessibility tests
npm install --save-dev @axe-core/playwright
```

### Running Frontend Tests

#### Component Tests (Vitest + React Testing Library)

```bash
cd frontend

# Run all component tests
npm run test

# Run tests in watch mode
npm run test -- --watch

# Run tests with UI
npm run test:ui

# Run tests with coverage
npm run test:coverage

# Open coverage report
open coverage/index.html

# Run specific test file
npm run test -- Header.test.tsx

# Run tests matching pattern
npm run test -- --grep "Header"
```

#### E2E Tests (Playwright)

```bash
cd frontend

# Run E2E tests (headless)
npm run e2e

# Run E2E tests with UI
npm run e2e:ui

# Run specific test file
npx playwright test auth.spec.ts

# Run tests in headed mode (see browser)
npx playwright test --headed

# Run tests in specific browser
npx playwright test --project=chromium
npx playwright test --project=firefox
npx playwright test --project=webkit

# Debug tests
npx playwright test --debug

# Generate test report
npx playwright show-report
```

### Frontend Test Types

#### Component Tests
- **Purpose:** Test React components in isolation
- **Location:** `src/__tests__/`
- **Coverage Target:** 70%+

**Example:**
```typescript
it('renders header with QA Team Portal title', () => {
  renderHeader()
  expect(screen.getByText(/QA Team Portal/i)).toBeInTheDocument()
})
```

#### E2E Tests
- **Purpose:** Test complete user workflows across the application
- **Location:** `tests/e2e/`
- **Coverage:** Critical user journeys

**Example:**
```typescript
test('should successfully login with valid credentials', async ({ page }) => {
  await page.getByLabel(/email/i).fill('admin@evoketech.com')
  await page.getByLabel(/password/i).fill('AdminPassword123!')
  await page.getByRole('button', { name: /sign in/i }).click()

  await expect(page).toHaveURL(/\/admin\/dashboard/)
})
```

#### Accessibility Tests
- **Purpose:** Ensure WCAG 2.1 AA compliance
- **Location:** `tests/e2e/accessibility.spec.ts`

**Example:**
```typescript
test('homepage should not have accessibility violations', async ({ page }) => {
  await page.goto('/')
  const results = await new AxeBuilder({ page }).analyze()
  expect(results.violations).toEqual([])
})
```

---

## Running Tests

### Run All Tests

```bash
# Backend tests
cd backend && uv run pytest --cov=app

# Frontend component tests
cd frontend && npm run test:coverage

# Frontend E2E tests
cd frontend && npm run e2e
```

### Run Tests Before Commit

```bash
# From project root
./run-all-tests.sh
```

Create this script:

```bash
#!/bin/bash
# run-all-tests.sh

echo "=== Running Backend Tests ==="
cd backend
uv run pytest --cov=app --cov-report=term
BACKEND_EXIT=$?

echo ""
echo "=== Running Frontend Component Tests ==="
cd ../frontend
npm run test -- --run
FRONTEND_UNIT_EXIT=$?

echo ""
echo "=== Running Frontend E2E Tests ==="
npm run e2e
E2E_EXIT=$?

echo ""
echo "=== Test Summary ==="
echo "Backend Tests: $([[ $BACKEND_EXIT -eq 0 ]] && echo 'PASSED' || echo 'FAILED')"
echo "Frontend Component Tests: $([[ $FRONTEND_UNIT_EXIT -eq 0 ]] && echo 'PASSED' || echo 'FAILED')"
echo "Frontend E2E Tests: $([[ $E2E_EXIT -eq 0 ]] && echo 'PASSED' || echo 'FAILED')"

exit $(($BACKEND_EXIT + $FRONTEND_UNIT_EXIT + $E2E_EXIT))
```

Make it executable:
```bash
chmod +x run-all-tests.sh
```

---

## Test Coverage

### Coverage Targets

- **Backend:** 80%+ code coverage
- **Frontend:** 70%+ code coverage

### Generate Coverage Reports

**Backend:**
```bash
cd backend
uv run pytest --cov=app --cov-report=html --cov-report=term
open htmlcov/index.html
```

**Frontend:**
```bash
cd frontend
npm run test:coverage
open coverage/index.html
```

### Coverage Reports

After running tests with coverage:

- **Backend:** `backend/htmlcov/index.html`
- **Frontend:** `frontend/coverage/index.html`

Coverage reports show:
- Line coverage percentage
- Branch coverage
- Uncovered lines highlighted in red
- Covered lines highlighted in green

---

## Writing Tests

### Backend Test Guidelines

1. **Use Fixtures:** Leverage pytest fixtures in `conftest.py`
   ```python
   async def test_example(db_session, admin_user, admin_headers):
       # db_session, admin_user, admin_headers provided by fixtures
       pass
   ```

2. **Test All CRUD Operations:** Create, Read, Update, Delete
3. **Test Edge Cases:** Invalid data, non-existent IDs, authorization failures
4. **Use Descriptive Names:** `test_create_team_member_as_admin`
5. **Follow AAA Pattern:** Arrange, Act, Assert

**Example:**
```python
async def test_create_team_member(db_session, admin_user):
    # Arrange
    team_member_in = TeamMemberCreate(
        full_name="John Doe",
        role="QA Engineer",
    )

    # Act
    team_member = await crud_team_member.create_team_member(
        db_session, team_member_in, admin_user.id
    )

    # Assert
    assert team_member.full_name == "John Doe"
    assert team_member.role == "QA Engineer"
```

### Frontend Test Guidelines

1. **Test User Behavior, Not Implementation**
   ```typescript
   // Good
   expect(screen.getByRole('button', { name: /submit/i })).toBeInTheDocument()

   // Bad
   expect(wrapper.find('.submit-button')).toExist()
   ```

2. **Use Semantic Queries**
   - Prefer `getByRole`, `getByLabelText`, `getByText`
   - Avoid `getByTestId` unless necessary

3. **Test Accessibility**
   ```typescript
   expect(screen.getByLabelText(/email/i)).toBeVisible()
   ```

4. **Mock External Dependencies**
   ```typescript
   vi.mock('@/services/api', () => ({
     default: { post: vi.fn() },
   }))
   ```

---

## Continuous Integration

### GitHub Actions Workflow

Create `.github/workflows/test.yml`:

```yaml
name: Tests

on:
  push:
    branches: [main, develop]
  pull_request:
    branches: [main, develop]

jobs:
  backend-tests:
    runs-on: ubuntu-latest

    services:
      postgres:
        image: postgres:14
        env:
          POSTGRES_USER: test_user
          POSTGRES_PASSWORD: test_pass
          POSTGRES_DB: test_qa_portal
        ports:
          - 5432:5432

    steps:
      - uses: actions/checkout@v3

      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'

      - name: Install uv
        run: pip install uv

      - name: Install dependencies
        working-directory: ./backend
        run: uv pip install -e ".[dev]"

      - name: Run tests
        working-directory: ./backend
        run: uv run pytest --cov=app --cov-report=xml

      - name: Upload coverage
        uses: codecov/codecov-action@v3
        with:
          file: ./backend/coverage.xml

  frontend-tests:
    runs-on: ubuntu-latest

    steps:
      - uses: actions/checkout@v3

      - name: Set up Node.js
        uses: actions/setup-node@v3
        with:
          node-version: '20'

      - name: Install dependencies
        working-directory: ./frontend
        run: npm ci

      - name: Run component tests
        working-directory: ./frontend
        run: npm run test:coverage

      - name: Install Playwright browsers
        working-directory: ./frontend
        run: npx playwright install --with-deps

      - name: Run E2E tests
        working-directory: ./frontend
        run: npm run e2e

      - name: Upload test results
        if: always()
        uses: actions/upload-artifact@v3
        with:
          name: playwright-report
          path: frontend/playwright-report/
```

---

## Test Best Practices

### General

1. **Write tests first (TDD)** when possible
2. **Keep tests independent** - each test should set up and tear down its own data
3. **Test one thing at a time** - one assertion per test when practical
4. **Use descriptive test names** - `test_admin_can_delete_team_member_but_member_cannot`
5. **Don't test implementation details** - test behavior, not internals
6. **Keep tests fast** - mock external dependencies, use in-memory databases when possible

### Security Testing

1. **Test authorization** - ensure users can only access what they should
2. **Test input validation** - SQL injection, XSS, path traversal
3. **Test file upload security** - file type, size, malicious content
4. **Test authentication flows** - login, logout, session expiry

### Performance Testing

1. **Test API response times** - < 200ms for 95th percentile
2. **Test database queries** - check for N+1 queries
3. **Test load handling** - simulate concurrent users

---

## Troubleshooting

### Backend Tests Failing

**Database connection errors:**
```bash
# Ensure PostgreSQL is running
pg_isready

# Check test database exists
psql -l | grep test_qa_portal

# Create test database if missing
createdb test_qa_portal
```

**Async issues:**
```python
# Ensure all test functions are async
async def test_example(db_session):
    result = await some_async_function()
```

### Frontend Tests Failing

**Import errors:**
```bash
# Clear node_modules and reinstall
rm -rf node_modules package-lock.json
npm install
```

**Component not rendering:**
```typescript
// Ensure component is wrapped in necessary providers
render(
  <BrowserRouter>
    <AuthProvider>
      <Component />
    </AuthProvider>
  </BrowserRouter>
)
```

### E2E Tests Failing

**Timeout errors:**
```typescript
// Increase timeout
await expect(element).toBeVisible({ timeout: 10000 })
```

**Element not found:**
```typescript
// Wait for element
await page.waitForSelector('button[name="submit"]')
```

---

## Resources

- [Pytest Documentation](https://docs.pytest.org/)
- [React Testing Library](https://testing-library.com/react)
- [Playwright Documentation](https://playwright.dev/)
- [Vitest Documentation](https://vitest.dev/)
- [Axe Accessibility Testing](https://www.deque.com/axe/)

---

## Contact

For questions about testing:
- Review test examples in this codebase
- Consult the QA team lead
- Check project documentation in `/docs`
