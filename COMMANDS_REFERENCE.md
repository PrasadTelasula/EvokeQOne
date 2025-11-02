# Commands Reference - QA Team Portal

Quick reference for reusable Claude Code slash commands, agents, and skills.

---

## ⚡ Reusable Slash Commands

All commands follow the pattern: `/command <action> [arguments]`

### `/api` - API Development

**Syntax:** `/api <action> <endpoint-name> [options]`

**Actions:**
- `create` - Create new REST API endpoint with CRUD
- `test` - Generate and run integration tests
- `doc` - Generate API documentation
- `all` - Create endpoint + tests + documentation

**Examples:**
```bash
/api create team-members
/api test team-members
/api doc team-members
/api all updates
```

**What it does:**
- Creates route handlers with authentication
- Generates pytest integration tests
- Adds to API router
- Creates API documentation
- Tests with real database

---

### `/db` - Database Management

**Syntax:** `/db <action> [model-name] [options]`

**Actions:**
- `model` - Create SQLAlchemy model + schema + CRUD
- `migrate` - Create and apply Alembic migration
- `seed` - Populate database with sample data
- `reset` - Reset database (dev only)
- `status` - Show current migration status

**Examples:**
```bash
/db model team_member
/db model                          # Create all missing models
/db migrate "add linkedin url"
/db seed
/db status
/db reset                          # Careful! Dev only
```

**What it does:**
- Creates complete model with relationships
- Generates Pydantic schemas for validation
- Creates CRUD operations
- Manages Alembic migrations
- Seeds test data

---

### `/ui` - UI Development

**Syntax:** `/ui <action> <component-name> [type] [options]`

**Actions:**
- `component` - Create React component
- `page` - Create page with routing
- `form` - Create form with validation
- `test` - Generate component tests
- `style` - Add/update responsive styling

**Types:** `public`, `admin`, `shared`

**Examples:**
```bash
/ui component TeamCard public
/ui page Dashboard admin
/ui form LoginForm admin
/ui test TeamCard
/ui style TeamCard
```

**What it does:**
- Creates TypeScript component
- Uses ShadCN UI components
- Adds Tailwind responsive styling
- Generates React Testing Library tests
- Sets up routing if page

---

### `/test` - Testing

**Syntax:** `/test <target> [type] [options]`

**Targets:**
- `api <name>` - Test API endpoint
- `component <name>` - Test React component
- `e2e <name>` - Run E2E test with Playwright
- `coverage` - Generate coverage reports
- `fix` - Fix failing tests
- `all` - Run all tests

**Examples:**
```bash
/test api team-members
/test component TeamCard
/test e2e login-flow
/test coverage
/test fix
/test all
```

**What it does:**
- Generates appropriate tests
- Runs tests with proper framework
- Shows pass/fail results
- Generates coverage reports
- Helps debug failing tests

---

### `/security` - Security Operations

**Syntax:** `/security <action> [target] [options]`

**Actions:**
- `audit` - Full security audit (OWASP Top 10)
- `scan <feature>` - Scan specific feature
- `fix` - Fix identified vulnerabilities
- `checklist` - Review SECURITY_CHECKLIST.md
- `deps` - Check dependency vulnerabilities

**Examples:**
```bash
/security audit
/security scan auth
/security fix
/security checklist
/security deps
```

**What it does:**
- Tests for OWASP Top 10 vulnerabilities
- Checks authentication/authorization
- Validates input sanitization
- Reviews file upload security
- Scans dependencies for CVEs
- Provides remediation steps

---

### `/deploy` - Deployment

**Syntax:** `/deploy <action> [environment] [options]`

**Actions:**
- `build <env>` - Build for environment
- `check` - Run pre-deployment checklist
- `env <env>` - Setup environment config
- `deploy <env>` - Deploy to environment
- `rollback <env>` - Rollback last deployment

**Environments:** `development`, `staging`, `production`

**Examples:**
```bash
/deploy build production
/deploy check
/deploy env staging
/deploy deploy staging
/deploy rollback production
```

**What it does:**
- Builds optimized bundles
- Verifies pre-deployment checklist
- Configures environment variables
- Deploys with zero-downtime
- Creates backups before deployment
- Supports rollback

---

### `/docs` - Documentation

**Syntax:** `/docs <action> [target] [options]`

**Actions:**
- `api` - Generate API documentation
- `component <name>` - Document component
- `architecture` - Update architecture docs
- `readme <target>` - Update README
- `all` - Generate all documentation

**Examples:**
```bash
/docs api
/docs component TeamCard
/docs architecture
/docs readme backend
/docs all
```

**What it does:**
- Exports OpenAPI spec
- Creates markdown documentation
- Adds usage examples
- Updates architecture diagrams
- Generates component documentation

---

### `/fix` - Debug & Fix

**Syntax:** `/fix <target> [options]`

**Targets:**
- `errors` - Fix runtime errors
- `test <name>` - Fix failing test
- `bug <name>` - Debug and fix bug
- `warnings` - Address linting warnings
- `types` - Fix TypeScript/type errors

**Examples:**
```bash
/fix errors
/fix test login-test
/fix bug authentication
/fix warnings
/fix types
```

**What it does:**
- Analyzes error logs
- Debugs failing tests
- Identifies root causes
- Implements fixes
- Runs linters/formatters
- Verifies fixes work

---

## 🤖 Sub-Agents

Auto-invoked based on context. No commands needed - just work in the right directory or mention keywords.

### backend-developer
**Auto-invokes when:**
- Working in `backend/` directory
- Keywords: "API", "FastAPI", "database", "SQLAlchemy", "pytest"

**Expertise:**
- Python/FastAPI development
- SQLAlchemy models and migrations
- JWT authentication
- Pydantic schemas
- Pytest testing
- uv package management

---

### frontend-developer
**Auto-invokes when:**
- Working in `frontend/` directory
- Keywords: "component", "React", "UI", "form", "page"

**Expertise:**
- React/TypeScript development
- ShadCN UI components
- Tailwind CSS styling
- React Hook Form + Zod
- React Testing Library
- Responsive design

---

### security-auditor
**Invoke by mentioning:**
- "security", "audit", "vulnerability", "OWASP", "penetration test"

**Expertise:**
- OWASP Top 10 testing
- Authentication/authorization review
- Input validation checks
- API security testing
- Dependency scanning
- Provides severity ratings and fixes

---

### code-reviewer
**Invoke by mentioning:**
- "review", "code quality", "best practices", "refactor"

**Expertise:**
- Code quality review
- Best practices verification
- Architecture assessment
- Test coverage analysis
- Performance optimization
- Provides categorized feedback

---

## 🎯 Skills

Auto-trigger when specific keywords are mentioned. No commands needed.

### database-migration
**Trigger keywords:** "migration", "alembic", "alter table", "add column"

**Capabilities:**
- Create/review/apply Alembic migrations
- Handle data migrations
- Rollback migrations
- Troubleshoot migration issues

**Example prompts:**
```
"Create a migration to add linkedin_url to team_members"
"Apply all pending migrations"
"Rollback the last migration"
```

---

### api-testing
**Trigger keywords:** "test API", "pytest", "integration test", "endpoint test"

**Capabilities:**
- Write pytest integration tests
- Test CRUD operations
- Test authentication/validation
- Generate coverage reports
- Load testing

**Example prompts:**
```
"Test the team-members API endpoint"
"Write integration tests for authentication"
"Generate API test coverage report"
```

---

### component-testing
**Trigger keywords:** "test component", "React test", "E2E", "Playwright", "accessibility"

**Capabilities:**
- React Testing Library tests
- Playwright E2E tests
- Accessibility testing
- User interaction tests
- Visual regression tests

**Example prompts:**
```
"Test the TeamCard component"
"Write E2E test for login flow"
"Run accessibility tests"
```

---

## 🔄 Common Workflows

### 1. Create New Feature (Full Stack)

```bash
# Step 1: Create database model
/db model feature_name

# Step 2: Create migration
/db migrate "add feature_name table"

# Step 3: Create API
/api all feature-name

# Step 4: Create UI
/ui component FeatureCard public
/ui page FeaturePage public

# Step 5: Test everything
/test api feature-name
/test component FeatureCard
/test e2e feature-flow

# Step 6: Review security
/security scan feature-name
```

---

### 2. Add New Field to Existing Model

```bash
# Step 1: Update model (manually or ask backend-developer)
"Add linkedin_url field to TeamMember model"

# Step 2: Create migration
/db migrate "add linkedin_url to team_members"

# Step 3: Update API schema (auto-handled by backend-developer)

# Step 4: Update UI component
/ui component TeamCard public  # Updates existing

# Step 5: Test changes
/test api team-members
/test component TeamCard
```

---

### 3. Debug Issue

```bash
# Step 1: Identify issue type
/fix errors              # For runtime errors
/fix test test-name      # For failing tests
/fix bug feature-name    # For bugs
/fix warnings           # For linting
/fix types              # For TypeScript

# Step 2: Verify fix
/test all

# Step 3: Review code
"Review my changes"  # code-reviewer agent
```

---

### 4. Prepare for Deployment

```bash
# Step 1: Run all tests
/test all

# Step 2: Security audit
/security audit

# Step 3: Check dependencies
/security deps

# Step 4: Fix any issues
/fix errors
/fix warnings

# Step 5: Pre-deployment check
/deploy check

# Step 6: Build
/deploy build production

# Step 7: Deploy
/deploy deploy production
```

---

### 5. Document Feature

```bash
# Document API
/docs api

# Document components
/docs component TeamCard

# Update README
/docs readme backend
/docs readme frontend

# Generate all docs
/docs all
```

---

## 💡 Pro Tips

### 1. Chain Commands Naturally

Instead of running multiple commands, describe what you want:
```
"Create the team-members API with tests and documentation"
```
Claude will automatically:
1. Run `/api all team-members`
2. Invoke relevant agents
3. Run tests

### 2. Use Flexible Arguments

Commands understand variations:
```bash
/api create team-members
/api create team_members
/api create team members
# All work the same!
```

### 3. Combine with Agent Expertise

```
"Using the backend-developer agent, create the authentication API and test it"
```

### 4. Reference Project Docs

```
"Following PROJECT_PLAN.md, create all database models"
/db model
```

### 5. Quick Iterations

```bash
# Create
/ui component Button shared

# Test
/test component Button

# Fix
/fix test button-test

# Style
/ui style Button

# Done!
```

---

## 🎨 Command Patterns

### Pattern 1: Create → Test → Fix Loop
```bash
/api create feature-name
/test api feature-name
/fix test api-test        # If tests fail
```

### Pattern 2: Build → Audit → Deploy
```bash
/deploy build staging
/security audit
/deploy deploy staging
```

### Pattern 3: Model → Migrate → Seed
```bash
/db model feature
/db migrate "add feature"
/db seed
```

### Pattern 4: Component → Test → Style
```bash
/ui component Card public
/test component Card
/ui style Card
```

---

## 📚 Quick Reference Card

```
┌─────────────────────────────────────────────────────┐
│         QA TEAM PORTAL - COMMAND CHEAT SHEET        │
├─────────────────────────────────────────────────────┤
│ DATABASE                                            │
│  /db model <name>     Create model + schema + CRUD  │
│  /db migrate <msg>    Create & apply migration      │
│  /db seed             Populate test data            │
│                                                     │
│ API                                                 │
│  /api create <name>   Create REST endpoint          │
│  /api test <name>     Test endpoint                 │
│  /api all <name>      Create + test + docs          │
│                                                     │
│ UI                                                  │
│  /ui component <name> Create React component        │
│  /ui page <name>      Create page + routing         │
│  /ui form <name>      Create form + validation      │
│  /ui test <name>      Test component                │
│                                                     │
│ TESTING                                             │
│  /test api <name>     Test API                      │
│  /test component      Test React component          │
│  /test e2e <name>     E2E test                      │
│  /test all            Run all tests                 │
│                                                     │
│ SECURITY                                            │
│  /security audit      Full security scan            │
│  /security deps       Check vulnerabilities         │
│                                                     │
│ DEBUG & FIX                                         │
│  /fix errors          Fix runtime errors            │
│  /fix test <name>     Fix failing test              │
│  /fix warnings        Fix linting issues            │
│                                                     │
│ DEPLOYMENT                                          │
│  /deploy check        Pre-deploy checklist          │
│  /deploy build <env>  Build for environment         │
│  /deploy deploy <env> Deploy                        │
│                                                     │
│ DOCS                                                │
│  /docs api            Generate API docs             │
│  /docs all            Generate all docs             │
└─────────────────────────────────────────────────────┘
```

---

**Version:** 2.0 (Reusable Commands)
**Last Updated:** 2025-11-01

For detailed setup, see [`CLAUDE_CODE_SETUP.md`](./CLAUDE_CODE_SETUP.md)
