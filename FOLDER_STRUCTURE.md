# Project Folder Structure

## 🗂 QA Team Portal - Recommended Directory Layout (Python + React)

---

## Complete Project Structure

```
qa-team-portal/
│
├── frontend/                          # React + ShadCN UI Frontend
│   ├── public/
│   │   ├── favicon.ico
│   │   ├── logo.svg
│   │   ├── robots.txt
│   │   └── manifest.json
│   │
│   ├── src/
│   │   ├── assets/                    # Static assets
│   │   │   ├── images/
│   │   │   │   ├── placeholders/
│   │   │   │   │   └── avatar-default.svg
│   │   │   │   └── logo/
│   │   │   │       └── evoke-qa-logo.svg
│   │   │   └── icons/
│   │   │       └── tool-icons/
│   │   │
│   │   ├── components/                # React components
│   │   │   ├── ui/                    # ShadCN UI components
│   │   │   │   ├── button.tsx
│   │   │   │   ├── card.tsx
│   │   │   │   ├── dialog.tsx
│   │   │   │   ├── form.tsx
│   │   │   │   ├── input.tsx
│   │   │   │   ├── label.tsx
│   │   │   │   ├── select.tsx
│   │   │   │   ├── table.tsx
│   │   │   │   ├── tabs.tsx
│   │   │   │   ├── toast.tsx
│   │   │   │   └── ...
│   │   │   │
│   │   │   ├── layout/                # Layout components
│   │   │   │   ├── Header.tsx
│   │   │   │   ├── Footer.tsx
│   │   │   │   ├── Navigation.tsx
│   │   │   │   └── AdminLayout.tsx
│   │   │   │
│   │   │   ├── public/                # Public page components
│   │   │   │   ├── TeamIntro/
│   │   │   │   │   ├── TeamIntro.tsx
│   │   │   │   │   ├── TeamMemberCard.tsx
│   │   │   │   │   └── TeamGrid.tsx
│   │   │   │   ├── Updates/
│   │   │   │   │   ├── UpdatesTicker.tsx
│   │   │   │   │   ├── UpdatesMarquee.tsx
│   │   │   │   │   └── UpdateModal.tsx
│   │   │   │   ├── Tools/
│   │   │   │   │   ├── ToolsSection.tsx
│   │   │   │   │   ├── ToolsGrid.tsx
│   │   │   │   │   ├── ToolCard.tsx
│   │   │   │   │   └── ToolCategoryTabs.tsx
│   │   │   │   ├── Resources/
│   │   │   │   │   ├── ResourcesSection.tsx
│   │   │   │   │   ├── ResourceGrid.tsx
│   │   │   │   │   ├── ResourceCard.tsx
│   │   │   │   │   └── ResourceFilters.tsx
│   │   │   │   └── Research/
│   │   │   │       ├── ResearchSection.tsx
│   │   │   │       ├── ResearchList.tsx
│   │   │   │       └── ResearchCard.tsx
│   │   │   │
│   │   │   ├── admin/                 # Admin portal components
│   │   │   │   ├── auth/
│   │   │   │   │   ├── LoginForm.tsx
│   │   │   │   │   ├── ForgotPassword.tsx
│   │   │   │   │   └── ResetPassword.tsx
│   │   │   │   ├── dashboard/
│   │   │   │   │   ├── Dashboard.tsx
│   │   │   │   │   ├── StatsCard.tsx
│   │   │   │   │   └── RecentActivity.tsx
│   │   │   │   ├── team/
│   │   │   │   │   ├── TeamManagement.tsx
│   │   │   │   │   ├── TeamForm.tsx
│   │   │   │   │   ├── TeamList.tsx
│   │   │   │   │   └── TeamPhotoUpload.tsx
│   │   │   │   ├── updates/
│   │   │   │   │   ├── UpdatesManagement.tsx
│   │   │   │   │   ├── UpdatesForm.tsx
│   │   │   │   │   └── UpdatesList.tsx
│   │   │   │   ├── tools/
│   │   │   │   │   ├── ToolsManagement.tsx
│   │   │   │   │   ├── ToolsForm.tsx
│   │   │   │   │   └── ToolsList.tsx
│   │   │   │   ├── resources/
│   │   │   │   │   ├── ResourcesManagement.tsx
│   │   │   │   │   ├── ResourcesForm.tsx
│   │   │   │   │   ├── ResourcesList.tsx
│   │   │   │   │   └── FileUploader.tsx
│   │   │   │   ├── research/
│   │   │   │   │   ├── ResearchManagement.tsx
│   │   │   │   │   ├── ResearchForm.tsx
│   │   │   │   │   └── ResearchList.tsx
│   │   │   │   ├── users/
│   │   │   │   │   ├── UserManagement.tsx
│   │   │   │   │   ├── UserForm.tsx
│   │   │   │   │   └── UserList.tsx
│   │   │   │   └── audit/
│   │   │   │       ├── AuditLogs.tsx
│   │   │   │       ├── AuditTable.tsx
│   │   │   │       └── AuditFilters.tsx
│   │   │   │
│   │   │   └── shared/                # Shared/common components
│   │   │       ├── LoadingSpinner.tsx
│   │   │       ├── ErrorBoundary.tsx
│   │   │       ├── ConfirmDialog.tsx
│   │   │       ├── ImageUpload.tsx
│   │   │       └── RichTextEditor.tsx
│   │   │
│   │   ├── hooks/                     # Custom React hooks
│   │   │   ├── useAuth.ts
│   │   │   ├── useApi.ts
│   │   │   ├── useToast.ts
│   │   │   ├── useDebounce.ts
│   │   │   └── useLocalStorage.ts
│   │   │
│   │   ├── contexts/                  # React contexts
│   │   │   ├── AuthContext.tsx
│   │   │   ├── ThemeContext.tsx
│   │   │   └── ToastContext.tsx
│   │   │
│   │   ├── services/                  # API services
│   │   │   ├── api.ts                 # Axios instance config
│   │   │   ├── authService.ts
│   │   │   ├── teamService.ts
│   │   │   ├── updatesService.ts
│   │   │   ├── toolsService.ts
│   │   │   ├── resourcesService.ts
│   │   │   └── researchService.ts
│   │   │
│   │   ├── utils/                     # Utility functions
│   │   │   ├── formatters.ts
│   │   │   ├── validators.ts
│   │   │   ├── constants.ts
│   │   │   ├── helpers.ts
│   │   │   └── apiHelpers.ts
│   │   │
│   │   ├── types/                     # TypeScript types/interfaces
│   │   │   ├── auth.types.ts
│   │   │   ├── team.types.ts
│   │   │   ├── updates.types.ts
│   │   │   ├── tools.types.ts
│   │   │   ├── resources.types.ts
│   │   │   └── api.types.ts
│   │   │
│   │   ├── pages/                     # Page components (React Router)
│   │   │   ├── HomePage.tsx
│   │   │   ├── AdminLoginPage.tsx
│   │   │   ├── AdminDashboard.tsx
│   │   │   ├── NotFoundPage.tsx
│   │   │   └── UnauthorizedPage.tsx
│   │   │
│   │   ├── routes/                    # Route configuration
│   │   │   ├── PublicRoutes.tsx
│   │   │   ├── AdminRoutes.tsx
│   │   │   └── ProtectedRoute.tsx
│   │   │
│   │   ├── styles/                    # Global styles
│   │   │   ├── globals.css
│   │   │   └── tailwind.css
│   │   │
│   │   ├── lib/                       # Library configurations
│   │   │   └── utils.ts               # cn() function for ShadCN
│   │   │
│   │   ├── App.tsx                    # Main App component
│   │   ├── main.tsx                   # Entry point
│   │   └── vite-env.d.ts
│   │
│   ├── tests/                         # Frontend tests
│   │   ├── unit/
│   │   │   ├── components/
│   │   │   └── services/
│   │   ├── integration/
│   │   └── e2e/
│   │
│   ├── .env.example                   # Environment variables template
│   ├── .env.development
│   ├── .env.production
│   ├── .gitignore
│   ├── .eslintrc.json
│   ├── .prettierrc
│   ├── components.json                # ShadCN config
│   ├── tailwind.config.js
│   ├── postcss.config.js
│   ├── tsconfig.json
│   ├── tsconfig.node.json
│   ├── vite.config.ts
│   ├── package.json
│   └── README.md
│
├── backend/                           # Python FastAPI Backend
│   ├── app/
│   │   ├── __init__.py
│   │   │
│   │   ├── main.py                    # FastAPI application entry
│   │   │
│   │   ├── api/                       # API routes
│   │   │   ├── __init__.py
│   │   │   ├── deps.py                # Dependencies (auth, db session)
│   │   │   └── v1/
│   │   │       ├── __init__.py
│   │   │       ├── endpoints/
│   │   │       │   ├── __init__.py
│   │   │       │   ├── auth.py
│   │   │       │   ├── team_members.py
│   │   │       │   ├── updates.py
│   │   │       │   ├── tools.py
│   │   │       │   ├── resources.py
│   │   │       │   ├── research.py
│   │   │       │   ├── upload.py
│   │   │       │   ├── users.py
│   │   │       │   └── audit_logs.py
│   │   │       └── router.py          # Aggregate all routes
│   │   │
│   │   ├── core/                      # Core functionality
│   │   │   ├── __init__.py
│   │   │   ├── config.py              # Settings (Pydantic BaseSettings)
│   │   │   ├── security.py            # Password hashing, JWT functions
│   │   │   ├── logging.py             # Logging configuration
│   │   │   └── exceptions.py          # Custom exceptions
│   │   │
│   │   ├── db/                        # Database
│   │   │   ├── __init__.py
│   │   │   ├── base.py                # Import all models for Alembic
│   │   │   ├── session.py             # Database session management
│   │   │   └── init_db.py             # Initial data seeding
│   │   │
│   │   ├── models/                    # SQLAlchemy models
│   │   │   ├── __init__.py
│   │   │   ├── user.py
│   │   │   ├── team_member.py
│   │   │   ├── update.py
│   │   │   ├── tool.py
│   │   │   ├── resource.py
│   │   │   ├── research.py
│   │   │   └── audit_log.py
│   │   │
│   │   ├── schemas/                   # Pydantic schemas (request/response)
│   │   │   ├── __init__.py
│   │   │   ├── user.py
│   │   │   ├── team_member.py
│   │   │   ├── update.py
│   │   │   ├── tool.py
│   │   │   ├── resource.py
│   │   │   ├── research.py
│   │   │   ├── auth.py
│   │   │   └── audit_log.py
│   │   │
│   │   ├── crud/                      # CRUD operations
│   │   │   ├── __init__.py
│   │   │   ├── base.py                # Base CRUD class
│   │   │   ├── user.py
│   │   │   ├── team_member.py
│   │   │   ├── update.py
│   │   │   ├── tool.py
│   │   │   ├── resource.py
│   │   │   ├── research.py
│   │   │   └── audit_log.py
│   │   │
│   │   ├── services/                  # Business logic services
│   │   │   ├── __init__.py
│   │   │   ├── auth_service.py
│   │   │   ├── file_service.py
│   │   │   ├── email_service.py
│   │   │   └── audit_service.py
│   │   │
│   │   ├── middleware/                # Custom middleware
│   │   │   ├── __init__.py
│   │   │   ├── rate_limit.py
│   │   │   ├── logging_middleware.py
│   │   │   └── cors.py
│   │   │
│   │   └── utils/                     # Utility functions
│   │       ├── __init__.py
│   │       ├── validators.py
│   │       ├── file_validators.py
│   │       └── helpers.py
│   │
│   ├── alembic/                       # Database migrations (Alembic)
│   │   ├── versions/
│   │   │   ├── 001_initial_schema.py
│   │   │   ├── 002_add_audit_logs.py
│   │   │   └── ...
│   │   ├── env.py
│   │   ├── script.py.mako
│   │   └── README
│   │
│   ├── tests/                         # Backend tests
│   │   ├── __init__.py
│   │   ├── conftest.py                # Pytest fixtures
│   │   ├── unit/
│   │   │   ├── test_auth.py
│   │   │   ├── test_team_members.py
│   │   │   └── test_file_service.py
│   │   ├── integration/
│   │   │   ├── test_api_auth.py
│   │   │   ├── test_api_team.py
│   │   │   └── test_api_upload.py
│   │   └── fixtures/
│   │       └── sample_data.py
│   │
│   ├── storage/                       # File storage
│   │   ├── uploads/
│   │   │   ├── profiles/
│   │   │   ├── tools/
│   │   │   └── resources/
│   │   ├── logs/
│   │   │   ├── app.log
│   │   │   ├── security.log
│   │   │   └── api.log
│   │   └── backups/
│   │
│   ├── scripts/                       # Utility scripts
│   │   ├── create_admin.py            # Create admin user
│   │   ├── seed_data.py               # Seed sample data
│   │   └── backup_db.py               # Database backup script
│   │
│   ├── .env.example                   # Environment variables template
│   ├── .env
│   ├── .gitignore
│   ├── .python-version                # Python version for uv
│   ├── pyproject.toml                 # uv project configuration
│   ├── uv.lock                        # uv lock file
│   ├── alembic.ini                    # Alembic configuration
│   ├── pytest.ini                     # Pytest configuration
│   ├── .coveragerc                    # Coverage configuration
│   └── README.md
│
├── docs/                              # Documentation
│   ├── api/
│   │   ├── API_DOCUMENTATION.md
│   │   └── openapi.json              # Auto-generated by FastAPI
│   ├── user-guides/
│   │   ├── ADMIN_USER_MANUAL.md
│   │   ├── END_USER_GUIDE.md
│   │   └── screenshots/
│   ├── technical/
│   │   ├── ARCHITECTURE.md
│   │   ├── DATABASE_SCHEMA.md
│   │   └── DEPLOYMENT_GUIDE.md
│   └── security/
│       ├── SECURITY_ASSESSMENT.md
│       └── PENTEST_REPORT.md
│
├── scripts/                           # Deployment and utility scripts
│   ├── deploy.sh
│   ├── backup.sh
│   ├── restore.sh
│   ├── setup-dev.sh
│   └── run-tests.sh
│
├── .github/                           # GitHub Actions CI/CD
│   └── workflows/
│       ├── frontend-ci.yml
│       ├── backend-ci.yml
│       └── deploy.yml
│
├── docker/                            # Docker configurations (optional)
│   ├── Dockerfile.frontend
│   ├── Dockerfile.backend
│   └── docker-compose.yml
│
├── .gitignore
├── PROJECT_PLAN.md                    # Comprehensive project plan
├── SECURITY_CHECKLIST.md              # Security requirements
└── README.md                          # Main project README
```

---

## Key Directories Explained

### Frontend (`/frontend`)
- **`src/components/ui/`**: ShadCN UI primitive components (button, card, form, etc.)
- **`src/components/public/`**: Landing page specific components organized by section
- **`src/components/admin/`**: Admin portal components organized by feature
- **`src/services/`**: API integration layer (Axios)
- **`src/hooks/`**: Reusable React hooks for auth, API calls, etc.
- **`src/types/`**: TypeScript type definitions
- **`src/pages/`**: Top-level route components

### Backend (`/backend`)
- **`app/main.py`**: FastAPI application factory and startup
- **`app/api/v1/endpoints/`**: API route handlers (controllers)
- **`app/models/`**: SQLAlchemy ORM models (database tables)
- **`app/schemas/`**: Pydantic models for request/response validation
- **`app/crud/`**: Database CRUD operations (separated from routes)
- **`app/services/`**: Business logic services
- **`app/core/`**: Core functionality (config, security, logging)
- **`alembic/`**: Database migration files
- **`tests/`**: Pytest test suite
- **`storage/`**: File uploads and logs (outside package)

### Documentation (`/docs`)
- **`api/`**: API documentation (auto-generated by FastAPI)
- **`user-guides/`**: Admin and end-user manuals with screenshots
- **`technical/`**: Architecture, database, deployment guides
- **`security/`**: Security assessment and penetration test reports

---

## Python Backend File Details

### `app/main.py` - Application Entry Point
```python
"""
FastAPI application initialization
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.v1.router import api_router
from app.core.config import settings

app = FastAPI(
    title=settings.PROJECT_NAME,
    openapi_url=f"{settings.API_V1_STR}/openapi.json"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routes
app.include_router(api_router, prefix=settings.API_V1_STR)
```

### `app/core/config.py` - Configuration Management
```python
"""
Application configuration using Pydantic settings
"""
from pydantic_settings import BaseSettings
from typing import List

class Settings(BaseSettings):
    PROJECT_NAME: str = "QA Team Portal"
    API_V1_STR: str = "/api/v1"

    # Database
    DATABASE_URL: str

    # Security
    SECRET_KEY: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 15
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7

    # CORS
    ALLOWED_ORIGINS: List[str] = ["http://localhost:5173"]

    # File Upload
    MAX_UPLOAD_SIZE: int = 52428800  # 50MB
    UPLOAD_DIR: str = "./storage/uploads"

    class Config:
        env_file = ".env"

settings = Settings()
```

### `pyproject.toml` - uv Project Configuration
```toml
[project]
name = "qa-team-portal-backend"
version = "1.0.0"
description = "QA Team Portal Backend API"
requires-python = ">=3.11"

dependencies = [
    "fastapi>=0.110.0",
    "uvicorn[standard]>=0.27.0",
    "sqlalchemy>=2.0.25",
    "alembic>=1.13.1",
    "pydantic>=2.6.0",
    "pydantic-settings>=2.1.0",
    "pyjwt>=2.8.0",
    "passlib[bcrypt]>=1.7.4",
    "python-multipart>=0.0.9",
    "python-jose[cryptography]>=3.3.0",
    "psycopg2-binary>=2.9.9",
    "asyncpg>=0.29.0",
    "python-dotenv>=1.0.1",
    "aiofiles>=23.2.1",
    "fastapi-mail>=1.4.1",
    "slowapi>=0.1.9",
]

[project.optional-dependencies]
dev = [
    "pytest>=8.0.0",
    "pytest-asyncio>=0.23.0",
    "pytest-cov>=4.1.0",
    "httpx>=0.26.0",
    "black>=24.1.0",
    "ruff>=0.2.0",
    "mypy>=1.8.0",
]

[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[tool.black]
line-length = 100
target-version = ['py311']

[tool.ruff]
line-length = 100
target-version = "py311"

[tool.pytest.ini_options]
asyncio_mode = "auto"
testpaths = ["tests"]
python_files = ["test_*.py"]
```

---

## File Naming Conventions

### Frontend (React)
- **Components:** PascalCase (e.g., `TeamMemberCard.tsx`)
- **Services:** camelCase (e.g., `authService.ts`)
- **Hooks:** camelCase with `use` prefix (e.g., `useAuth.ts`)
- **Types:** camelCase with `.types.ts` suffix
- **Utils:** camelCase (e.g., `formatters.ts`)

### Backend (Python)
- **Modules:** snake_case (e.g., `team_member.py`, `auth_service.py`)
- **Classes:** PascalCase (e.g., `TeamMember`, `AuthService`)
- **Functions:** snake_case (e.g., `get_current_user`, `create_team_member`)
- **Constants:** UPPER_SNAKE_CASE (e.g., `MAX_UPLOAD_SIZE`)
- **Pydantic Models:** PascalCase (e.g., `TeamMemberCreate`, `TeamMemberResponse`)

---

## Setting Up Backend with uv

### Installing uv
```bash
# macOS/Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"

# Or with pip
pip install uv
```

### Initialize Python Project
```bash
cd backend

# Initialize uv project
uv init

# Set Python version
echo "3.11" > .python-version

# Install dependencies
uv pip install -e ".[dev]"

# Or install from pyproject.toml
uv sync
```

### Running the Application
```bash
# Development mode with auto-reload
uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Or use the uv Python directly
uv run python -m uvicorn app.main:app --reload
```

### Database Migrations with Alembic
```bash
# Initialize Alembic (first time only)
uv run alembic init alembic

# Create a new migration
uv run alembic revision --autogenerate -m "Initial schema"

# Apply migrations
uv run alembic upgrade head

# Rollback migration
uv run alembic downgrade -1
```

### Running Tests
```bash
# Run all tests
uv run pytest

# Run with coverage
uv run pytest --cov=app --cov-report=html

# Run specific test file
uv run pytest tests/unit/test_auth.py
```

---

## Environment Variables

### Frontend `.env`
```env
VITE_API_BASE_URL=http://localhost:8000/api/v1
VITE_APP_NAME=QA Team Portal
VITE_FILE_UPLOAD_MAX_SIZE=52428800
```

### Backend `.env`
```env
# Application
PROJECT_NAME=QA Team Portal
API_V1_STR=/api/v1
ENVIRONMENT=development

# Database
DATABASE_URL=postgresql+asyncpg://user:password@localhost:5432/qa_portal

# Security
SECRET_KEY=your-super-secret-key-change-this-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=15
REFRESH_TOKEN_EXPIRE_DAYS=7

# CORS
ALLOWED_ORIGINS=["http://localhost:5173","http://localhost:3000"]

# File Upload
MAX_UPLOAD_SIZE=52428800
UPLOAD_DIR=./storage/uploads
ALLOWED_EXTENSIONS=["pdf","pptx","docx","mp4","jpg","png","svg"]

# Email
MAIL_USERNAME=noreply@company.com
MAIL_PASSWORD=your-email-password
MAIL_FROM=noreply@company.com
MAIL_SERVER=smtp.company.com
MAIL_PORT=587
MAIL_TLS=true

# Logging
LOG_LEVEL=INFO
```

---

## Git Ignore Patterns

### Backend `.gitignore`
```gitignore
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# uv
.venv/
venv/
uv.lock

# Environment
.env
.env.local
.env.production

# Database
*.db
*.sqlite3

# Uploads
storage/uploads/*
!storage/uploads/.gitkeep

# Logs
storage/logs/*
!storage/logs/.gitkeep
*.log

# Backups
storage/backups/*

# IDE
.vscode/
.idea/
*.swp
*.swo
.DS_Store

# Testing
.coverage
htmlcov/
.pytest_cache/
.tox/

# Alembic
# Keep this commented if you want to track migrations
# alembic/versions/
```

---

## Storage Organization

### Uploaded Files Structure
```
backend/storage/uploads/
├── profiles/              # Team member profile photos
│   ├── uuid-1.jpg
│   └── uuid-2.jpg
├── tools/                 # Tool icons
│   ├── uuid-3.svg
│   └── uuid-4.png
└── resources/             # Training materials
    ├── presentations/
    │   └── uuid-5.pdf
    ├── videos/
    │   └── uuid-6.mp4
    └── documents/
        └── uuid-7.docx
```

**Security Notes:**
- All files stored with UUID filenames
- No direct public access (served via FastAPI)
- File type validation enforced
- Virus scanning on upload (optional integration)

---

## Database Backup Structure

```
backend/storage/backups/
├── 2025-11-01_qa_portal.sql.gz
├── 2025-11-02_qa_portal.sql.gz
└── ...
```

**Retention Policy:** 30 days

---

## Logging Structure

```
backend/storage/logs/
├── app-2025-11-01.log              # Application logs
├── security-2025-11-01.log         # Security events
└── api-2025-11-01.log              # API request logs
```

---

## Development Workflow with uv

### Daily Development
```bash
# Activate virtual environment (optional with uv)
source .venv/bin/activate  # Linux/Mac
# or
.venv\Scripts\activate  # Windows

# Install new dependency
uv pip install package-name

# Update dependencies
uv pip install --upgrade-package package-name

# Run development server
uv run uvicorn app.main:app --reload

# Run tests
uv run pytest

# Format code
uv run black app/
uv run ruff check app/

# Type checking
uv run mypy app/
```

### Creating Database Migrations
```bash
# 1. Modify models in app/models/
# 2. Generate migration
uv run alembic revision --autogenerate -m "Add new field to team_member"

# 3. Review migration in alembic/versions/
# 4. Apply migration
uv run alembic upgrade head
```

### Adding New API Endpoint
```bash
# 1. Create Pydantic schema in app/schemas/
# 2. Create CRUD functions in app/crud/
# 3. Create route handler in app/api/v1/endpoints/
# 4. Register route in app/api/v1/router.py
# 5. Write tests in tests/integration/
```

---

## Production Deployment Structure

### Using uv in Production
```bash
# Install uv on production server
curl -LsSf https://astral.sh/uv/install.sh | sh

# Clone repository
git clone <repo-url> /var/www/qa-portal/backend

# Install dependencies (production only)
cd /var/www/qa-portal/backend
uv pip install -e .

# Run with production ASGI server
uv run gunicorn app.main:app \
  --workers 4 \
  --worker-class uvicorn.workers.UvicornWorker \
  --bind 0.0.0.0:8000
```

---

## Notes

1. **uv Advantages:**
   - 10-100x faster than pip
   - Built-in virtual environment management
   - Reliable dependency resolution
   - Better caching

2. **FastAPI Benefits:**
   - Automatic OpenAPI documentation
   - Built-in Pydantic validation
   - Async support for high performance
   - Type hints throughout

3. **Security:** Sensitive files (uploads, logs, .env) are gitignored
4. **Scalability:** Modular structure allows easy feature additions
5. **Testability:** Clear separation of concerns for unit/integration tests

---

**Document Version:** 2.0 (Python/uv Edition)
**Last Updated:** 2025-11-01
