# QA Team Portal - Backend API

FastAPI backend with JWT authentication, role-based access control, and async SQLAlchemy.

## Features

- **JWT Authentication**: Access tokens (15 min) and refresh tokens (7 days)
- **Account Security**: Account lockout after 5 failed login attempts (30 min)
- **Role-Based Access Control**: Admin, Lead, and Member roles
- **Password Security**: bcrypt hashing with cost factor 12
- **Async Database**: PostgreSQL with async SQLAlchemy 2.0
- **API Documentation**: Auto-generated OpenAPI (Swagger) docs
- **Comprehensive Testing**: Unit and integration tests with pytest
- **Type Safety**: Full type hints with mypy validation

## Tech Stack

- **Framework**: FastAPI 0.104+
- **Database**: PostgreSQL 14+ with asyncpg
- **ORM**: SQLAlchemy 2.0 (async)
- **Migrations**: Alembic
- **Authentication**: JWT (python-jose)
- **Password Hashing**: bcrypt (passlib)
- **Validation**: Pydantic v2
- **Testing**: pytest with pytest-asyncio
- **Package Manager**: uv (ultra-fast Python package manager)

## Quick Start

### 1. Prerequisites

- Python 3.11+
- PostgreSQL 14+
- uv package manager

### 2. Install uv

```bash
# macOS/Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Or with pip
pip install uv
```

### 3. Setup Environment

```bash
# Clone repository
cd backend

# Set Python version
echo "3.11" > .python-version

# Install dependencies
uv pip install -e ".[dev]"

# Copy environment template
cp .env.example .env

# Edit .env with your configuration
# IMPORTANT: Set DATABASE_URL and SECRET_KEY
nano .env
```

### 4. Generate Secret Key

```bash
# Generate a secure secret key
openssl rand -hex 32

# Add to .env file:
# SECRET_KEY=<generated-key-here>
```

### 5. Create Database

```bash
# Connect to PostgreSQL
psql -U postgres

# Create database and user
CREATE DATABASE qa_portal_db;
CREATE USER qa_portal_user WITH PASSWORD 'your_password';
GRANT ALL PRIVILEGES ON DATABASE qa_portal_db TO qa_portal_user;
\q
```

### 6. Run Migrations

```bash
# Create initial migration
uv run alembic revision --autogenerate -m "Initial schema with users table"

# Apply migrations
uv run alembic upgrade head
```

### 7. Create Admin User

```bash
# Run the create admin script
uv run python scripts/create_admin.py
```

### 8. Start Development Server

```bash
# Run with auto-reload
uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 9. Access API Documentation

Open your browser to:
- **Swagger UI**: http://localhost:8000/api/v1/docs
- **ReDoc**: http://localhost:8000/api/v1/redoc

## API Endpoints

### Authentication Endpoints

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| POST | `/api/v1/auth/login` | Login with email/password | No |
| POST | `/api/v1/auth/refresh` | Refresh access token | No |
| POST | `/api/v1/auth/logout` | Logout (client-side) | Yes |
| GET | `/api/v1/auth/me` | Get current user info | Yes |

### Example: Login

```bash
curl -X POST "http://localhost:8000/api/v1/auth/login" \
  -H "Content-Type: application/json" \
  -d '{"email": "admin@evoketech.com", "password": "YourPassword123!"}'
```

Response:
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "refresh_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

### Example: Get Current User

```bash
curl -X GET "http://localhost:8000/api/v1/auth/me" \
  -H "Authorization: Bearer <your-access-token>"
```

### Example: Refresh Token

```bash
curl -X POST "http://localhost:8000/api/v1/auth/refresh" \
  -H "Content-Type: application/json" \
  -d '{"refresh_token": "<your-refresh-token>"}'
```

## Development

### Running Tests

```bash
# Run all tests
uv run pytest

# Run with coverage
uv run pytest --cov=app --cov-report=html

# Run specific test file
uv run pytest tests/unit/test_auth.py

# Run integration tests only
uv run pytest tests/integration/

# Run unit tests only
uv run pytest tests/unit/
```

### Code Quality

```bash
# Format code with Black
uv run black app/

# Lint with Ruff
uv run ruff check app/

# Type check with mypy
uv run mypy app/
```

### Database Migrations

```bash
# Create new migration
uv run alembic revision --autogenerate -m "Add new table"

# Apply migrations
uv run alembic upgrade head

# Rollback one migration
uv run alembic downgrade -1

# View migration history
uv run alembic history
```

## Project Structure

```
backend/
├── app/
│   ├── api/
│   │   ├── deps.py              # Dependencies (auth, db)
│   │   └── v1/
│   │       ├── endpoints/       # API route handlers
│   │       │   └── auth.py      # Authentication endpoints
│   │       └── router.py        # API router aggregation
│   ├── core/
│   │   ├── config.py            # Settings (Pydantic)
│   │   ├── security.py          # JWT & password hashing
│   │   ├── exceptions.py        # Custom exceptions
│   │   └── logging.py           # Logging config
│   ├── crud/
│   │   └── user.py              # User CRUD operations
│   ├── db/
│   │   ├── base.py              # Base model imports
│   │   └── session.py           # Database session
│   ├── models/
│   │   └── user.py              # SQLAlchemy User model
│   ├── schemas/
│   │   ├── auth.py              # Auth request/response schemas
│   │   └── user.py              # User schemas
│   └── main.py                  # FastAPI app entry point
├── alembic/                     # Database migrations
├── tests/
│   ├── conftest.py              # Pytest fixtures
│   ├── unit/                    # Unit tests
│   │   ├── test_auth.py
│   │   └── test_user.py
│   └── integration/             # Integration tests
│       └── test_api_auth.py
└── scripts/
    └── create_admin.py          # Create admin user script
```

## Security Features

### Password Requirements

- Minimum 12 characters
- At least one uppercase letter
- At least one lowercase letter
- At least one digit
- At least one special character

### Account Lockout

- Maximum 5 failed login attempts
- Account locked for 30 minutes after exceeding limit
- Failed attempts reset on successful login

### JWT Tokens

- Access token expiry: 15 minutes
- Refresh token expiry: 7 days
- Tokens include: user_id, email, role, type

### Role-Based Access Control

```python
from app.api.deps import require_admin, require_admin_or_lead

@router.get("/admin-only")
async def admin_endpoint(
    current_user: User = Depends(require_admin)
):
    # Only admins can access
    pass

@router.get("/lead-or-admin")
async def lead_endpoint(
    current_user: User = Depends(require_admin_or_lead)
):
    # Admins and leads can access
    pass
```

## Environment Variables

See `.env.example` for all available configuration options.

**Critical Variables:**
- `DATABASE_URL` - PostgreSQL connection string
- `SECRET_KEY` - JWT signing key (min 32 characters)
- `ALLOWED_ORIGINS` - CORS allowed origins (comma-separated)

## Production Deployment

### 1. Update Environment

```bash
# Set production environment
ENVIRONMENT=production
DEBUG=false

# Use strong SECRET_KEY
SECRET_KEY=$(openssl rand -hex 32)

# Configure production database
DATABASE_URL=postgresql+asyncpg://user:pass@prod-host:5432/qa_portal

# Set CORS to production domain
ALLOWED_ORIGINS=https://qa-portal.yourcompany.com
```

### 2. Run with Gunicorn

```bash
uv run gunicorn app.main:app \
  --workers 4 \
  --worker-class uvicorn.workers.UvicornWorker \
  --bind 0.0.0.0:8000 \
  --access-logfile - \
  --error-logfile -
```

### 3. Use HTTPS

Always use HTTPS in production. Configure reverse proxy (nginx/Apache) with SSL certificate.

## Troubleshooting

### Database Connection Error

```bash
# Check PostgreSQL is running
pg_isready

# Verify DATABASE_URL format
# postgresql+asyncpg://user:password@host:port/database
```

### Migration Issues

```bash
# Reset database (development only!)
uv run alembic downgrade base
uv run alembic upgrade head

# Force migration version
uv run alembic stamp head
```

### Import Errors

```bash
# Ensure dependencies are installed
uv pip install -e ".[dev]"

# Check Python version
python --version  # Should be 3.11+
```

## Testing Coverage

Current coverage target: **80%**

View coverage report:
```bash
uv run pytest --cov=app --cov-report=html
open htmlcov/index.html
```

## Contributing

1. Create feature branch
2. Write tests for new functionality
3. Ensure all tests pass
4. Format code with Black
5. Submit pull request

## License

Internal use only - Evoke Technologies QA Team

## Support

For issues or questions, contact the QA Team development team.
