# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

**QA Team Portal** - A modern, secure, full-stack web application for the Evoke Technologies QA Team featuring a public landing page and admin portal.

**Tech Stack:**
- **Frontend:** React 18+ with TypeScript, ShadCN UI, Tailwind CSS, Vite
- **Backend:** Python 3.11+ with FastAPI, SQLAlchemy 2.0 (async), uv package manager
- **Database:** PostgreSQL 14+
- **Authentication:** JWT with bcrypt password hashing

## Development Commands

### Backend (from `backend/` directory)

```bash
# Start development server
uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Run tests
uv run pytest

# Run tests with coverage
uv run pytest --cov=app --cov-report=html

# Run specific test file
uv run pytest tests/unit/test_auth.py

# Format code
uv run black app/

# Lint code
uv run ruff check app/

# Type check
uv run mypy app/

# Create database migration
uv run alembic revision --autogenerate -m "description"

# Apply migrations
uv run alembic upgrade head

# Rollback migration
uv run alembic downgrade -1

# Install dependencies
uv pip install -e ".[dev]"

# Sync dependencies
uv sync
```

### Frontend (from `frontend/` directory)

```bash
# Start development server
npm run dev

# Build for production
npm run build

# Preview production build
npm run preview

# Run tests
npm run test

# Run tests with coverage
npm run test -- --coverage

# Run E2E tests
npx playwright test

# Run accessibility tests
npx playwright test tests/e2e/accessibility.spec.ts

# Lint
npm run lint

# Type check
npm run type-check

# Add ShadCN component
npx shadcn-ui@latest add [component-name]
```

## Architecture

### Backend Structure

```
backend/
├── app/
│   ├── api/v1/endpoints/    # API route handlers
│   ├── models/              # SQLAlchemy models
│   ├── schemas/             # Pydantic schemas (request/response)
│   ├── crud/                # Database CRUD operations
│   ├── core/                # Config, security, logging
│   │   ├── config.py        # Pydantic settings
│   │   ├── security.py      # JWT, password hashing
│   │   ├── logging.py       # Logging configuration
│   │   └── exceptions.py    # Custom exceptions
│   ├── db/                  # Database session, base
│   ├── services/            # Business logic layer
│   ├── middleware/          # Custom middleware
│   └── main.py              # FastAPI app entry point
├── alembic/                 # Database migrations
├── tests/
│   ├── unit/                # Unit tests
│   ├── integration/         # Integration tests
│   └── conftest.py          # Pytest fixtures
├── storage/
│   ├── uploads/             # File uploads
│   └── logs/                # Application logs
└── pyproject.toml           # Dependencies (uv)
```

**Key Patterns:**
- **Dependency Injection:** Use FastAPI's dependency injection for database sessions, current user
- **Async/Await:** All database operations use SQLAlchemy async
- **Pydantic Validation:** All request/response models use Pydantic v2 schemas
- **CRUD Pattern:** Separate CRUD operations in `crud/` directory
- **Settings Management:** Centralized in `core/config.py` using pydantic-settings

### Frontend Structure

```
frontend/
├── src/
│   ├── components/
│   │   ├── ui/              # ShadCN components
│   │   ├── layout/          # Layout components
│   │   ├── public/          # Public page components
│   │   ├── admin/           # Admin portal components
│   │   └── shared/          # Shared components
│   ├── pages/               # Route pages
│   ├── services/            # API integration
│   │   └── api.ts           # Axios instance with interceptors
│   ├── hooks/               # Custom React hooks
│   ├── contexts/            # React context providers
│   ├── utils/               # Utility functions
│   ├── types/               # TypeScript types
│   └── routes/              # Route configuration
├── public/                  # Static assets
└── package.json
```

**Key Patterns:**
- **Component Composition:** Build complex UIs from ShadCN primitives
- **Custom Hooks:** Extract reusable logic (data fetching, form handling)
- **API Service:** Centralized Axios instance with JWT token interceptor
- **Type Safety:** Strict TypeScript with explicit types
- **Form Handling:** React Hook Form + Zod validation

### Database Schema

**Core Tables:**
- `users` - Admin users with roles (admin, lead, member)
- `team_members` - QA team member profiles
- `updates` - News/announcements with priority levels
- `tools` - QA tools catalog (automation, performance, security)
- `resources` - Training materials (presentations, videos, documents)
- `research` - Research topics with status tracking
- `audit_logs` - Complete audit trail for admin actions

**Relationships:**
- All entities have `created_by` FK to `users.id`
- Soft delete pattern with `is_active` boolean
- `display_order` integer for custom ordering

## Security Requirements

**CRITICAL - Follow these security practices:**

### Authentication & Authorization
- JWT tokens with 15-minute expiry
- Refresh tokens with 7-day expiry
- bcrypt password hashing with cost factor 12+
- Role-based access control (RBAC)
- Account lockout after 5 failed login attempts
- Session timeout after 30 minutes inactivity

### Input Validation
- **Server-side validation required** on ALL inputs using Pydantic
- Whitelist validation for file types
- SQL injection prevention via SQLAlchemy ORM (no raw SQL)
- XSS prevention via output encoding and CSP headers
- Path traversal prevention in file operations

### File Upload Security
- Whitelist: `pdf`, `pptx`, `docx`, `mp4`, `jpg`, `png`, `svg`
- Maximum file size: 50MB (enforced server-side)
- Rename files using UUIDs
- Store files outside web root
- Validate MIME types, not just extensions

### API Security
- Rate limiting on `/api/v1/auth/*` endpoints
- CORS whitelist configuration
- CSRF token validation on state-changing requests
- Secure cookie flags (HttpOnly, Secure, SameSite)

## Development Workflow

### Creating a New Feature

1. **Backend API Endpoint:**
   - Create SQLAlchemy model in `app/models/`
   - Create Pydantic schemas in `app/schemas/` (Create, Update, Response)
   - Create CRUD operations in `app/crud/`
   - Create route handler in `app/api/v1/endpoints/`
   - Register route in `app/api/v1/router.py`
   - Write pytest tests in `tests/`
   - Create Alembic migration

2. **Frontend Component:**
   - Define TypeScript types in `src/types/`
   - Create API service methods in `src/services/`
   - Build component using ShadCN UI in `src/components/`
   - Create custom hook for data fetching if needed
   - Add to routing configuration
   - Write tests (React Testing Library + Playwright)

### Testing Requirements

**Backend:**
- Unit tests for CRUD operations
- Integration tests for API endpoints
- Test authentication/authorization flows
- Minimum 80% code coverage target

**Frontend:**
- Component unit tests with React Testing Library
- E2E tests with Playwright for user workflows
- Accessibility tests (axe-core)
- Minimum 70% code coverage target

### Code Quality Standards

**Python:**
- Use type hints throughout
- Format with `black`
- Lint with `ruff`
- Type check with `mypy`
- Follow FastAPI async patterns
- Use Pydantic for all validation

**TypeScript:**
- Strict mode enabled
- Explicit return types for functions
- No `any` types unless absolutely necessary
- Use const for immutable values
- Destructure props in components

## Environment Configuration

### Backend `.env` (required)

```env
# Application
PROJECT_NAME=QA Team Portal
API_V1_STR=/api/v1
ENVIRONMENT=development

# Database
DATABASE_URL=postgresql+asyncpg://user:password@localhost:5432/qa_portal

# Security
SECRET_KEY=<use openssl rand -hex 32>
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=15
REFRESH_TOKEN_EXPIRE_DAYS=7

# CORS
ALLOWED_ORIGINS=["http://localhost:5173"]

# File Upload
MAX_UPLOAD_SIZE=52428800
UPLOAD_DIR=./storage/uploads
```

### Frontend `.env` (required)

```env
VITE_API_BASE_URL=http://localhost:8000/api/v1
VITE_APP_NAME=QA Team Portal
VITE_FILE_UPLOAD_MAX_SIZE=52428800
```

## Common Tasks

### Setting Up Development Environment

1. Backend setup:
```bash
cd backend
echo "3.11" > .python-version
uv pip install -e ".[dev]"
# Configure .env file
uv run alembic upgrade head
uv run uvicorn app.main:app --reload
```

2. Frontend setup:
```bash
cd frontend
npm install
# Configure .env file
npm run dev
```

### Creating Database Migration

```bash
cd backend
# 1. Modify models in app/models/
# 2. Generate migration
uv run alembic revision --autogenerate -m "Add new_table"
# 3. Review migration file in alembic/versions/
# 4. Apply migration
uv run alembic upgrade head
```

### Adding ShadCN Component

```bash
cd frontend
# Search available components: https://ui.shadcn.com/
npx shadcn-ui@latest add button
npx shadcn-ui@latest add card
npx shadcn-ui@latest add dialog
# Components are added to src/components/ui/
```

### Running Full Test Suite

```bash
# Backend
cd backend && uv run pytest --cov=app --cov-report=html

# Frontend
cd frontend && npm run test -- --coverage && npx playwright test
```

## Performance Targets

- **Page Load Time:** < 3 seconds (initial load)
- **API Response Time:** < 200ms (95th percentile)
- **Time to Interactive:** < 5 seconds
- **Lighthouse Score:** > 90 (Performance, Accessibility, SEO)

## Accessibility Requirements

- WCAG 2.1 AA compliance
- Keyboard navigation support
- Screen reader compatible
- Proper ARIA labels
- Color contrast ratios meet standards
- Focus indicators visible

## MCP Servers

This project uses MCP servers configured in `.mcp.json`:

- **shadcn:** Manage ShadCN UI components (components in `frontend/src/components/ui`)
- **playwright:** Browser automation for E2E testing (project root: `frontend/`)

## Package Management

**Backend uses uv (ultra-fast Python package manager):**
- Dependencies in `pyproject.toml`
- Lock file: `uv.lock`
- Install: `uv pip install -e ".[dev]"`
- Sync: `uv sync`

**Frontend uses npm:**
- Dependencies in `package.json`
- Lock file: `package-lock.json`

## API Documentation

When backend is running, access interactive API docs:
- Swagger UI: http://localhost:8000/api/v1/docs
- ReDoc: http://localhost:8000/api/v1/redoc

## Project Timeline

10-week project plan with phases:
1. Planning & Design (Weeks 1-2)
2. Frontend Development (Weeks 3-4)
3. Backend Development (Weeks 4-5)
4. Admin Portal (Weeks 6-7)
5. Integration & Testing (Week 8)
6. Security Testing (Week 9)
7. Deployment (Week 10)

See `PROJECT_PLAN.md` for detailed timeline and deliverables.

## Additional Documentation

- `PROJECT_PLAN.md` - Complete 10-week project plan
- `SECURITY_CHECKLIST.md` - OWASP Top 10 compliance checklist
- `FOLDER_STRUCTURE.md` - Detailed directory layout with code examples
- `QUICK_START_GUIDE.md` - Step-by-step setup instructions
- `CLAUDE_CODE_SETUP.md` - Slash commands, agents, and skills configuration
