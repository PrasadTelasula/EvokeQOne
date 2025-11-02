---
description: Debug and fix errors, bugs, or failing tests in the codebase
argument-hint: <target> [options]
allowed-tools: Read, Write, Edit, Bash, Glob, Grep
---

Debug and fix errors, bugs, or failing tests.

**Usage:**
- `/fix errors` - Fix all current errors
- `/fix test login-test` - Fix failing test
- `/fix bug authentication` - Debug and fix bug
- `/fix warnings` - Address linting warnings
- `/fix types` - Fix TypeScript errors

**Arguments:** $ARGUMENTS

Based on the target:

1. **errors** - Fix runtime errors:
   - Check backend logs: `backend/storage/logs/`
   - Check frontend console errors
   - Identify error sources
   - Fix issues one by one
   - Verify fixes work
   - Re-run to confirm

2. **test** - Fix failing test:
   - Run specific test to reproduce
   - Analyze test failure message
   - Check if code changed or test is wrong
   - Fix the issue (code or test)
   - Re-run test to verify
   - Update related tests if needed

3. **bug** - Debug and fix bug:
   - Reproduce the bug
   - Add logging/debugging
   - Identify root cause
   - Implement fix
   - Add test to prevent regression
   - Verify fix works

4. **warnings** - Address linting warnings:
   - Backend: `cd backend && uv run ruff check app/`
   - Frontend: `cd frontend && npm run lint`
   - Fix warnings one by one
   - Run formatter:
     - Backend: `uv run black app/`
     - Frontend: `npm run lint:fix`
   - Verify no warnings remain

5. **types** - Fix type errors:
   - Backend: `cd backend && uv run mypy app/`
   - Frontend: `cd frontend && npm run type-check`
   - Add missing type hints
   - Fix incorrect types
   - Avoid using `any` in TypeScript
   - Re-run to verify

**Debugging strategies:**

Backend:
```python
# Add logging
import logging
logger = logging.getLogger(__name__)
logger.info(f"Debug: {variable}")

# Use debugger
import pdb; pdb.set_trace()

# Add print statements
print(f"DEBUG: {data}")
```

Frontend:
```typescript
// Console logging
console.log('Debug:', variable)
console.table(arrayData)

// Debugger
debugger;

// React DevTools
// Check component props/state
```

Common issues to check:
- Environment variables missing
- Database connection issues
- Import paths incorrect
- Dependencies not installed
- Type mismatches
- Async/await issues
- CORS errors (frontend-backend)

Report:
- What was broken
- Root cause identified
- Fix applied
- Verification results
