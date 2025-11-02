---
description: Run, generate, or fix tests for backend APIs or frontend components
argument-hint: <target> [type] [options]
allowed-tools: Read, Write, Edit, Bash, Glob, Grep
---

Generate, run, or fix tests for APIs and components.

**Usage:**
- `/test api team-members` - Test API endpoint
- `/test component TeamCard` - Test React component
- `/test e2e login-flow` - Run E2E test
- `/test coverage` - Generate coverage report
- `/test fix` - Fix failing tests
- `/test all` - Run all tests

**Arguments:** $ARGUMENTS

Based on the target:

1. **api** - Backend API testing:
   - Generate pytest integration tests
   - Test CRUD operations
   - Test auth/validation
   - Run: `cd backend && uv run pytest tests/integration/test_api_{name}.py -v`
   - Show results and coverage

2. **component** - React component testing:
   - Generate React Testing Library tests
   - Test rendering and interactions
   - Test props and state
   - Run: `cd frontend && npm run test {name}.test.tsx`
   - Show results

3. **e2e** - End-to-end testing:
   - Generate Playwright test
   - Test user flows
   - Test across browsers
   - Run: `cd frontend && npx playwright test tests/e2e/{name}.spec.ts`
   - Show results with screenshots

4. **coverage** - Coverage reports:
   - Backend: `cd backend && uv run pytest --cov=app --cov-report=html`
   - Frontend: `cd frontend && npm run test:coverage`
   - Open HTML reports
   - Show coverage percentages

5. **fix** - Fix failing tests:
   - Analyze test failures
   - Identify root cause
   - Fix code or update tests
   - Re-run to verify
   - Report what was fixed

6. **all** - Run all tests:
   - Run backend tests
   - Run frontend tests
   - Run E2E tests
   - Show summary of all results

Read existing tests in @backend/tests/ and @frontend/tests/ for patterns.

Report test results with pass/fail counts.
