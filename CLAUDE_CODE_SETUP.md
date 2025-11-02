# Claude Code Setup - QA Team Portal

This document explains the Claude Code configuration for the QA Team Portal project, including slash commands, sub-agents, skills, and MCP servers.

---

## 📁 Project Structure

```
EvokeQOne/
├── .claude/
│   ├── commands/          # Slash commands
│   │   ├── setup-backend.md
│   │   ├── setup-frontend.md
│   │   ├── create-models.md
│   │   ├── create-api-endpoint.md
│   │   └── build-component.md
│   │
│   ├── agents/            # Sub-agents
│   │   ├── backend-developer.md
│   │   ├── frontend-developer.md
│   │   ├── security-auditor.md
│   │   └── code-reviewer.md
│   │
│   └── skills/            # Reusable skills
│       ├── database-migration/
│       │   └── SKILL.md
│       ├── api-testing/
│       │   └── SKILL.md
│       └── component-testing/
│           └── SKILL.md
│
├── .mcp.json              # MCP servers config
├── PROJECT_PLAN.md        # Complete project plan
├── SECURITY_CHECKLIST.md  # Security requirements
├── FOLDER_STRUCTURE.md    # Directory layout
└── QUICK_START_GUIDE.md   # Setup instructions
```

---

## 🔧 MCP Servers

Configured in `.mcp.json`:

### ShadCN MCP Server
- **Purpose**: Manage ShadCN UI components
- **Usage**: Automatically available when working with React components
- **Commands**: Add/update ShadCN components directly through Claude

### Playwright MCP Server
- **Purpose**: Browser automation and E2E testing
- **Usage**: Available for testing web pages and user flows
- **Commands**: Run Playwright tests and browser automation tasks

**Restart Claude Code** after adding `.mcp.json` to load these servers.

---

## ⚡ Slash Commands

Quick commands for common development tasks. Use with `/command-name`.

### `/setup-backend`
Initialize Python FastAPI backend with uv package manager.

**What it does:**
- Creates directory structure
- Sets up pyproject.toml with dependencies
- Configures FastAPI app with CORS
- Initializes Alembic for migrations
- Creates .env file
- Starts development server

**Usage:**
```
/setup-backend
```

### `/setup-frontend`
Initialize React frontend with ShadCN UI and Vite.

**What it does:**
- Creates Vite + React + TypeScript project
- Installs and configures Tailwind CSS
- Sets up ShadCN UI
- Installs dependencies (react-router-dom, axios, etc.)
- Creates directory structure
- Configures API service

**Usage:**
```
/setup-frontend
```

### `/create-models`
Create SQLAlchemy models and Pydantic schemas.

**What it does:**
- Creates SQLAlchemy model in `app/models/`
- Creates Pydantic schemas (Create, Update, Response)
- Creates CRUD operations in `app/crud/`
- Updates imports in `app/db/base.py`

**Usage:**
```
/create-models user
/create-models team_member
/create-models              # Creates all models
```

### `/create-api-endpoint`
Create complete REST API endpoint with tests.

**What it does:**
- Creates route handler with CRUD operations
- Registers route in API router
- Adds authentication/authorization
- Creates integration tests
- Adds audit logging for admin operations

**Usage:**
```
/create-api-endpoint team-members
/create-api-endpoint auth
```

### `/build-component`
Build React component with ShadCN UI and tests.

**What it does:**
- Creates component with TypeScript
- Sets up API service if needed
- Creates custom hook for data fetching
- Defines TypeScript types
- Writes unit tests
- Ensures responsive design

**Usage:**
```
/build-component TeamMemberCard public
/build-component LoginForm admin
```

---

## 🤖 Sub-Agents

Specialized AI assistants that Claude delegates to for specific tasks.

### backend-developer
**When invoked:** Working in `backend/` directory or on Python code

**Expertise:**
- FastAPI async routes and dependency injection
- SQLAlchemy 2.0 with async + Alembic migrations
- JWT authentication and security
- Pytest testing
- uv package management

**Approach:**
- Follows established patterns
- Uses type hints throughout
- Implements CRUD pattern
- Writes tests alongside code
- Security-first mindset

### frontend-developer
**When invoked:** Working in `frontend/` directory or on React/TypeScript code

**Expertise:**
- React 18+ with hooks and context
- TypeScript strict mode
- ShadCN UI components
- Tailwind CSS styling
- React Hook Form + Zod validation
- Playwright E2E testing

**Approach:**
- Mobile-first responsive design
- Accessibility (WCAG 2.1 AA)
- Component composition
- Custom hooks for reusable logic
- Loading/error states

### security-auditor
**When invoked:** Security review or before deployment

**Expertise:**
- OWASP Top 10 vulnerabilities
- Authentication/authorization testing
- Input validation and sanitization
- API security (rate limiting, CORS)
- File upload security
- Penetration testing

**Approach:**
- Systematic audit using SECURITY_CHECKLIST.md
- Tests with attacker mindset
- Categorizes findings by severity
- Provides specific remediation steps

### code-reviewer
**When invoked:** After completing features or before commits

**Expertise:**
- Code quality and readability
- Best practices (Python/React)
- Architecture and design patterns
- Testing coverage and quality
- Performance optimization

**Approach:**
- Reviews for maintainability
- Checks consistency with project conventions
- Verifies tests exist and are meaningful
- Provides constructive feedback with examples

---

## 🎯 Skills

Reusable capabilities that Claude can invoke when needed.

### database-migration
**Trigger keywords:** "create migration", "update database schema", "alembic"

**Capabilities:**
- Creates Alembic migrations (auto-generated or manual)
- Reviews migration files
- Applies/rolls back migrations
- Handles data migrations
- Troubleshoots migration issues

**Common tasks:**
- Adding new tables
- Adding/removing columns
- Creating indexes
- Migrating existing data

### api-testing
**Trigger keywords:** "test API", "test endpoint", "pytest", "curl"

**Capabilities:**
- Writes pytest unit/integration tests
- Manual testing with curl/HTTPie
- Load testing with Locust
- API documentation testing
- Coverage reporting

**Test patterns:**
- Authentication/authorization
- Input validation
- Pagination
- Error handling
- CRUD operations

### component-testing
**Trigger keywords:** "test component", "test React", "playwright", "accessibility"

**Capabilities:**
- React Testing Library unit tests
- Playwright E2E tests
- Accessibility testing (axe)
- User interaction testing
- Visual regression testing

**Test patterns:**
- Component rendering
- User interactions
- Forms and validation
- API integration
- Context and hooks

---

## 🚀 Workflow Examples

### Starting the Project

```
User: Set up the backend
Claude: /setup-backend
(backend-developer agent creates complete FastAPI setup)

User: Now set up the frontend
Claude: /setup-frontend
(frontend-developer agent creates complete React setup)
```

### Creating a Feature

```
User: Create the team members feature
Claude: /create-models team_member
(Creates SQLAlchemy model, Pydantic schemas, CRUD)

Claude: /create-api-endpoint team-members
(backend-developer creates API routes with tests)

Claude: /build-component TeamMemberCard public
(frontend-developer creates React component with tests)
```

### Testing

```
User: Test the team members API
Claude: (api-testing skill activated)
- Writes pytest integration tests
- Runs tests with coverage report
- Manually tests with curl
- Reports results

User: Test the TeamMemberCard component
Claude: (component-testing skill activated)
- Writes React Testing Library tests
- Creates Playwright E2E test
- Runs accessibility checks
- Reports results
```

### Security Review

```
User: Review security before deployment
Claude: (security-auditor agent activated)
- Audits authentication implementation
- Tests for OWASP Top 10 vulnerabilities
- Checks input validation
- Reviews file upload security
- Provides detailed report with remediation
```

### Code Review

```
User: Review my changes
Claude: (code-reviewer agent activated)
- Reviews code quality
- Checks best practices
- Verifies tests
- Provides categorized feedback (blocking/suggestions/nitpicks)
```

---

## 💡 Tips for Using Claude Code

### 1. Use Slash Commands for Setup Tasks
```
/setup-backend      # Quick backend initialization
/setup-frontend     # Quick frontend initialization
```

### 2. Let Agents Work Automatically
Claude will automatically delegate to the right agent based on context:
- Working in `backend/` → backend-developer
- Working in `frontend/` → frontend-developer
- Mentioning "security" → security-auditor

### 3. Invoke Skills with Keywords
```
"Create an Alembic migration for..."  → database-migration skill
"Test the login API"                  → api-testing skill
"Test the form component"             → component-testing skill
```

### 4. Be Specific with Requirements
```
❌ "Create a component"
✅ "Create a TeamMemberCard component in public/ that displays name, role, and photo"

❌ "Test the API"
✅ "Write pytest integration tests for the team members CRUD endpoints"
```

### 5. Use Reference Documentation
```
"Following PROJECT_PLAN.md, create the authentication API"
"Using SECURITY_CHECKLIST.md, audit the file upload feature"
```

---

## 🔄 Development Workflow

### Phase 1: Setup (Week 1)
```bash
# Let Claude set up both environments
/setup-backend
/setup-frontend

# Verify everything works
cd backend && uv run uvicorn app.main:app --reload
cd frontend && npm run dev
```

### Phase 2: Database (Week 2)
```bash
# Create all models
/create-models

# Review generated code
# Create initial migration
(database-migration skill handles this)
```

### Phase 3: Backend APIs (Week 3-4)
```bash
# Create each endpoint
/create-api-endpoint auth
/create-api-endpoint team-members
/create-api-endpoint updates
/create-api-endpoint tools
/create-api-endpoint resources
/create-api-endpoint research

# Test each endpoint
(api-testing skill validates)
```

### Phase 4: Frontend Components (Week 5-6)
```bash
# Build public page sections
/build-component TeamIntro public
/build-component UpdatesTicker public
/build-component ToolsSection public
/build-component ResourcesSection public
/build-component ResearchSection public

# Test each component
(component-testing skill validates)
```

### Phase 5: Admin Portal (Week 7)
```bash
# Build admin components
/build-component LoginForm admin
/build-component Dashboard admin
/build-component TeamManagement admin
# ... etc

# Security review
(security-auditor reviews everything)
```

### Phase 6: Testing & Review (Week 8-9)
```bash
# Comprehensive testing
(api-testing + component-testing skills)

# Code review
(code-reviewer validates all code)

# Security audit
(security-auditor final check)
```

### Phase 7: Deployment (Week 10)
```bash
# Final checks before deployment
# Documentation review
# Performance testing
# Deploy to production
```

---

## 📚 Additional Resources

- **PROJECT_PLAN.md** - Complete 10-week project plan with timeline
- **SECURITY_CHECKLIST.md** - Comprehensive security requirements
- **FOLDER_STRUCTURE.md** - Detailed directory layout with examples
- **QUICK_START_GUIDE.md** - Step-by-step setup instructions

---

## 🎓 Learning Resources

### Claude Code Documentation
- [Slash Commands](https://docs.claude.com/en/docs/claude-code/slash-commands.md)
- [Sub-agents](https://docs.claude.com/en/docs/claude-code/sub-agents.md)
- [Skills](https://docs.claude.com/en/docs/claude-code/skills.md)
- [MCP Servers](https://docs.claude.com/en/docs/claude-code/mcp.md)

### Technology Stack
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [uv Package Manager](https://github.com/astral-sh/uv)
- [ShadCN UI](https://ui.shadcn.com/)
- [React Testing Library](https://testing-library.com/react)
- [Playwright](https://playwright.dev/)

---

## 🔍 Troubleshooting

### Slash Commands Not Working
1. Check file exists in `.claude/commands/`
2. Verify frontmatter is valid YAML
3. Restart Claude Code

### Sub-agents Not Activating
1. Check file exists in `.claude/agents/`
2. Verify `name` and `description` fields
3. Description should clearly state when to use

### Skills Not Triggering
1. Check `SKILL.md` exists in skill directory
2. Description should include trigger keywords
3. Use specific keywords in your prompts

### MCP Servers Not Loading
1. Verify `.mcp.json` syntax is valid
2. Restart Claude Code
3. Check MCP server is available via npx

---

**Version:** 1.0
**Last Updated:** 2025-11-01
**Maintained By:** QA Team Portal Project
