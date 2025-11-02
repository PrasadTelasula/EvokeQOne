# Quick Start Guide - QA Team Portal

## 🚀 Getting Started in 15 Minutes

This guide will help you set up the development environment for the QA Team Portal with Python (FastAPI + uv) backend and React (ShadCN UI) frontend.

---

## Prerequisites

Before starting, ensure you have:
- **Python 3.11+** installed
- **Node.js 18+** and npm installed
- **PostgreSQL 14+** installed and running
- **Git** installed
- **uv** package manager (we'll install this)

---

## Step 1: Install uv Package Manager

### macOS/Linux
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### Windows
```powershell
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

### Verify Installation
```bash
uv --version
# Should output something like: uv 0.x.x
```

---

## Step 2: Clone or Create Project Structure

```bash
# Create project directory
mkdir qa-team-portal
cd qa-team-portal

# Create main directories
mkdir -p frontend backend docs scripts
```

---

## Step 3: Backend Setup (Python FastAPI with uv)

### 3.1 Initialize Backend

```bash
cd backend

# Set Python version
echo "3.11" > .python-version

# Initialize uv project
uv init
```

### 3.2 Create `pyproject.toml`

Create `backend/pyproject.toml`:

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
```

### 3.3 Install Dependencies

```bash
# Install all dependencies including dev dependencies
uv pip install -e ".[dev]"

# Or use sync (recommended)
uv sync
```

### 3.4 Create Backend Directory Structure

```bash
# Create app structure
mkdir -p app/{api/v1/endpoints,core,db,models,schemas,crud,services,middleware,utils}
touch app/__init__.py
touch app/main.py
touch app/api/__init__.py
touch app/api/deps.py
touch app/api/v1/__init__.py
touch app/api/v1/router.py
touch app/core/{__init__.py,config.py,security.py,logging.py,exceptions.py}
touch app/db/{__init__.py,base.py,session.py,init_db.py}

# Create storage directories
mkdir -p storage/{uploads/{profiles,tools,resources},logs,backups}

# Create tests directory
mkdir -p tests/{unit,integration,fixtures}
touch tests/__init__.py
touch tests/conftest.py

# Create scripts
mkdir -p scripts
```

### 3.5 Create `.env` File

Create `backend/.env`:

```env
# Application
PROJECT_NAME=QA Team Portal
API_V1_STR=/api/v1
ENVIRONMENT=development

# Database
DATABASE_URL=postgresql+asyncpg://postgres:postgres@localhost:5432/qa_portal

# Security
SECRET_KEY=your-super-secret-key-change-this-in-production-use-openssl-rand-hex-32
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=15
REFRESH_TOKEN_EXPIRE_DAYS=7

# CORS
ALLOWED_ORIGINS=["http://localhost:5173","http://localhost:3000"]

# File Upload
MAX_UPLOAD_SIZE=52428800
UPLOAD_DIR=./storage/uploads
ALLOWED_EXTENSIONS=["pdf","pptx","docx","mp4","jpg","png","svg"]

# Logging
LOG_LEVEL=INFO
```

### 3.6 Create Basic FastAPI App

Create `backend/app/main.py`:

```python
"""
QA Team Portal - FastAPI Application
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings

app = FastAPI(
    title=settings.PROJECT_NAME,
    description="QA Team Portal API",
    version="1.0.0",
    openapi_url=f"{settings.API_V1_STR}/openapi.json",
    docs_url=f"{settings.API_V1_STR}/docs",
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "QA Team Portal API", "version": "1.0.0"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}
```

### 3.7 Create Configuration

Create `backend/app/core/config.py`:

```python
"""
Application Settings
"""
from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    PROJECT_NAME: str = "QA Team Portal"
    API_V1_STR: str = "/api/v1"
    ENVIRONMENT: str = "development"

    # Database
    DATABASE_URL: str

    # Security
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 15
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7

    # CORS
    ALLOWED_ORIGINS: List[str] = ["http://localhost:5173"]

    # File Upload
    MAX_UPLOAD_SIZE: int = 52428800
    UPLOAD_DIR: str = "./storage/uploads"
    ALLOWED_EXTENSIONS: List[str] = ["pdf", "pptx", "docx", "mp4", "jpg", "png", "svg"]

    # Logging
    LOG_LEVEL: str = "INFO"

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
```

### 3.8 Run Backend Server

```bash
# From backend directory
uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Visit:
- API: http://localhost:8000
- API Docs: http://localhost:8000/api/v1/docs
- Health Check: http://localhost:8000/health

---

## Step 4: Database Setup

### 4.1 Create PostgreSQL Database

```bash
# Connect to PostgreSQL
psql -U postgres

# Create database
CREATE DATABASE qa_portal;

# Create user (optional)
CREATE USER qa_portal_user WITH PASSWORD 'your_password';
GRANT ALL PRIVILEGES ON DATABASE qa_portal TO qa_portal_user;

# Exit
\q
```

### 4.2 Initialize Alembic

```bash
cd backend

# Initialize Alembic
uv run alembic init alembic
```

### 4.3 Configure Alembic

Edit `backend/alembic/env.py` and add:

```python
from app.core.config import settings
from app.db.base import Base  # Import all models

# Update target_metadata
target_metadata = Base.metadata

# Update sqlalchemy.url in config
config.set_main_option("sqlalchemy.url", settings.DATABASE_URL)
```

### 4.4 Create Initial Migration

```bash
# Create first migration
uv run alembic revision --autogenerate -m "Initial schema"

# Apply migration
uv run alembic upgrade head
```

---

## Step 5: Frontend Setup (React + ShadCN UI)

### 5.1 Initialize React + Vite Project

```bash
cd ../frontend

# Create Vite React TypeScript project
npm create vite@latest . -- --template react-ts

# Install dependencies
npm install
```

### 5.2 Install Tailwind CSS

```bash
npm install -D tailwindcss postcss autoprefixer
npx tailwindcss init -p
```

### 5.3 Configure Tailwind

Edit `frontend/tailwind.config.js`:

```javascript
/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {},
  },
  plugins: [],
}
```

### 5.4 Add Tailwind Directives

Create/edit `frontend/src/index.css`:

```css
@tailwind base;
@tailwind components;
@tailwind utilities;
```

### 5.5 Install ShadCN UI

```bash
# Install shadcn-ui CLI
npm install -D @shadcn/ui

# Initialize shadcn-ui
npx shadcn-ui@latest init
```

Follow the prompts:
- TypeScript: Yes
- Style: Default
- Base color: Slate
- CSS variables: Yes

### 5.6 Install Additional Dependencies

```bash
# React Router
npm install react-router-dom

# Axios for API calls
npm install axios

# React Hook Form + Zod
npm install react-hook-form @hookform/resolvers zod

# Date utilities
npm install date-fns

# Icons
npm install lucide-react
```

### 5.7 Create `.env` File

Create `frontend/.env`:

```env
VITE_API_BASE_URL=http://localhost:8000/api/v1
VITE_APP_NAME=QA Team Portal
VITE_FILE_UPLOAD_MAX_SIZE=52428800
```

### 5.8 Install ShadCN Components

```bash
# Install commonly used components
npx shadcn-ui@latest add button
npx shadcn-ui@latest add card
npx shadcn-ui@latest add input
npx shadcn-ui@latest add form
npx shadcn-ui@latest add dialog
npx shadcn-ui@latest add table
npx shadcn-ui@latest add tabs
npx shadcn-ui@latest add toast
```

### 5.9 Create Basic Frontend Structure

```bash
# Create directory structure
mkdir -p src/{components/{ui,layout,public,admin,shared},hooks,contexts,services,utils,types,pages,routes,styles}

# Create service files
touch src/services/api.ts
```

### 5.10 Create API Service

Create `frontend/src/services/api.ts`:

```typescript
import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000/api/v1';

export const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add request interceptor for auth token
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('access_token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => Promise.reject(error)
);

// Add response interceptor for error handling
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      // Handle unauthorized
      localStorage.removeItem('access_token');
      window.location.href = '/admin/login';
    }
    return Promise.reject(error);
  }
);
```

### 5.11 Run Frontend Server

```bash
npm run dev
```

Visit: http://localhost:5173

---

## Step 6: Verify Setup

### Backend Verification

```bash
# Terminal 1: Run backend
cd backend
uv run uvicorn app.main:app --reload
```

Test endpoints:
```bash
# Test root endpoint
curl http://localhost:8000

# Test health check
curl http://localhost:8000/health

# Visit API docs
open http://localhost:8000/api/v1/docs
```

### Frontend Verification

```bash
# Terminal 2: Run frontend
cd frontend
npm run dev
```

Visit: http://localhost:5173

---

## Step 7: Run Tests

### Backend Tests

```bash
cd backend

# Run all tests
uv run pytest

# Run with coverage
uv run pytest --cov=app --cov-report=html

# View coverage report
open htmlcov/index.html
```

### Frontend Tests

```bash
cd frontend

# Run tests
npm run test

# Run with coverage
npm run test -- --coverage
```

---

## Common Development Commands

### Backend (from `backend/` directory)

```bash
# Start dev server
uv run uvicorn app.main:app --reload

# Run tests
uv run pytest

# Format code
uv run black app/

# Lint code
uv run ruff check app/

# Type check
uv run mypy app/

# Create migration
uv run alembic revision --autogenerate -m "description"

# Apply migrations
uv run alembic upgrade head

# Rollback migration
uv run alembic downgrade -1
```

### Frontend (from `frontend/` directory)

```bash
# Start dev server
npm run dev

# Build for production
npm run build

# Preview production build
npm run preview

# Lint
npm run lint

# Type check
npm run type-check

# Add shadcn component
npx shadcn-ui@latest add [component-name]
```

---

## Troubleshooting

### Backend Issues

**Issue: `ModuleNotFoundError`**
```bash
# Ensure you're in the backend directory and run:
uv pip install -e ".[dev]"
```

**Issue: Database connection error**
```bash
# Check if PostgreSQL is running:
pg_isready

# Check DATABASE_URL in .env file
# Format: postgresql+asyncpg://user:password@host:port/database
```

**Issue: Alembic not found**
```bash
# Install alembic
uv pip install alembic
```

### Frontend Issues

**Issue: `Module not found`**
```bash
# Delete node_modules and reinstall
rm -rf node_modules package-lock.json
npm install
```

**Issue: Port 5173 already in use**
```bash
# Kill the process or use different port
npm run dev -- --port 3000
```

**Issue: ShadCN components not found**
```bash
# Reinstall shadcn-ui
npx shadcn-ui@latest init
```

---

## Next Steps

After setup is complete:

1. **Review Documentation:**
   - Read `PROJECT_PLAN.md` for full project overview
   - Check `FOLDER_STRUCTURE.md` for file organization
   - Review `SECURITY_CHECKLIST.md` for security requirements

2. **Start Development:**
   - Implement database models (backend/app/models/)
   - Create API endpoints (backend/app/api/v1/endpoints/)
   - Build UI components (frontend/src/components/)
   - Write tests (backend/tests/ and frontend/tests/)

3. **Set Up Git:**
```bash
git init
git add .
git commit -m "Initial project setup"
```

---

## Useful Resources

### Backend (FastAPI + uv)
- FastAPI Documentation: https://fastapi.tiangolo.com/
- uv Documentation: https://github.com/astral-sh/uv
- SQLAlchemy Documentation: https://docs.sqlalchemy.org/
- Alembic Documentation: https://alembic.sqlalchemy.org/
- Pydantic Documentation: https://docs.pydantic.dev/

### Frontend (React + ShadCN)
- React Documentation: https://react.dev/
- ShadCN UI Documentation: https://ui.shadcn.com/
- Tailwind CSS Documentation: https://tailwindcss.com/docs
- React Router Documentation: https://reactrouter.com/
- Vite Documentation: https://vitejs.dev/

---

## Support

For issues or questions:
1. Check the troubleshooting section above
2. Review the full `PROJECT_PLAN.md`
3. Consult the official documentation for each technology
4. Create an issue in the project repository

---

**Document Version:** 1.0
**Last Updated:** 2025-11-01
**Estimated Setup Time:** 15-30 minutes
