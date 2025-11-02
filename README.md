# QA Team Portal - Internal Landing Page

A modern, secure, full-stack web application for the Evoke Technologies QA Team featuring a public landing page and admin portal.

---

## 🎯 Project Overview

**Purpose:** Internal hub for QA team members showcasing team introduction, updates, tools, resources, and research with secure admin management.

**Tech Stack:**
- **Frontend:** React 18+ with TypeScript, ShadCN UI, Tailwind CSS
- **Backend:** Python 3.11+ with FastAPI, SQLAlchemy 2.0 (async)
- **Package Manager:** uv (ultra-fast Python package manager)
- **Database:** PostgreSQL 14+
- **Authentication:** JWT with bcrypt password hashing

---

## 📋 Features

### Public Landing Page
1. **Team Introduction** - Circular profile photos, names, roles, and bios
2. **Latest Updates** - Auto-scrolling news ticker with announcements
3. **Tools Section** - Downloadable QA tools (Automation, Performance, Security)
4. **Resources** - Training materials, presentations, videos, documentation
5. **Research** - Ongoing QA research topics and trends

### Admin Portal (QA Leads Only)
- Secure login with JWT authentication
- Full CRUD operations for all sections
- File upload management (photos, documents, videos)
- User management
- Audit logging for all actions

---

## 🚀 Quick Start

### Prerequisites
- Python 3.11+
- Node.js 18+
- PostgreSQL 14+
- uv package manager

### Setup in 15 Minutes

```bash
# Clone or create project
mkdir qa-team-portal && cd qa-team-portal

# Backend setup
cd backend
echo "3.11" > .python-version
# Follow QUICK_START_GUIDE.md for detailed steps

# Frontend setup
cd ../frontend
# Follow QUICK_START_GUIDE.md for detailed steps
```

**Full setup instructions:** See [`QUICK_START_GUIDE.md`](./QUICK_START_GUIDE.md)

---

## 📁 Project Structure

```
qa-team-portal/
├── backend/              # Python FastAPI backend
│   ├── app/
│   │   ├── api/         # API routes
│   │   ├── models/      # SQLAlchemy models
│   │   ├── schemas/     # Pydantic schemas
│   │   ├── crud/        # Database operations
│   │   └── core/        # Config, security, logging
│   ├── tests/           # Pytest tests
│   └── pyproject.toml   # uv dependencies
│
├── frontend/            # React + ShadCN UI
│   ├── src/
│   │   ├── components/  # React components
│   │   ├── pages/       # Route pages
│   │   ├── services/    # API integration
│   │   └── hooks/       # Custom hooks
│   └── package.json
│
├── docs/                # Documentation
└── .claude/             # Claude Code configuration
    ├── commands/        # Slash commands
    ├── agents/          # Sub-agents
    └── skills/          # Reusable skills
```

**Detailed structure:** See [`FOLDER_STRUCTURE.md`](./FOLDER_STRUCTURE.md)

---

## 📖 Documentation

| Document | Description |
|----------|-------------|
| [`PROJECT_PLAN.md`](./PROJECT_PLAN.md) | Complete 10-week development plan with timeline |
| [`SECURITY_CHECKLIST.md`](./SECURITY_CHECKLIST.md) | Comprehensive security requirements (OWASP) |
| [`FOLDER_STRUCTURE.md`](./FOLDER_STRUCTURE.md) | Directory layout with code examples |
| [`QUICK_START_GUIDE.md`](./QUICK_START_GUIDE.md) | Step-by-step setup instructions |
| [`CLAUDE_CODE_SETUP.md`](./CLAUDE_CODE_SETUP.md) | Claude Code commands, agents, and skills |

---

## 🔧 Development with Claude Code

This project is optimized for Claude Code with:

### ⚡ Slash Commands
```bash
/setup-backend              # Initialize Python FastAPI backend
/setup-frontend             # Initialize React + ShadCN frontend
/create-models <name>       # Create database models
/create-api-endpoint <name> # Create REST API endpoint
/build-component <name>     # Build React component
```

### 🤖 Sub-Agents
- **backend-developer** - FastAPI, SQLAlchemy, Python expert
- **frontend-developer** - React, TypeScript, ShadCN UI expert
- **security-auditor** - OWASP compliance and security testing
- **code-reviewer** - Code quality and best practices

### 🎯 Skills
- **database-migration** - Alembic migrations management
- **api-testing** - Pytest and API testing
- **component-testing** - React Testing Library + Playwright

**Learn more:** See [`CLAUDE_CODE_SETUP.md`](./CLAUDE_CODE_SETUP.md)

---

## 🔐 Security Features

✅ JWT authentication with refresh tokens
✅ Bcrypt password hashing (cost factor 12+)
✅ Role-based access control (RBAC)
✅ Input validation with Pydantic
✅ SQL injection prevention (ORM)
✅ XSS prevention (output encoding, CSP)
✅ CSRF protection
✅ Rate limiting on auth endpoints
✅ Secure file uploads (type validation, size limits)
✅ HTTPS enforced with security headers
✅ Audit logging for admin actions

**Full checklist:** See [`SECURITY_CHECKLIST.md`](./SECURITY_CHECKLIST.md)

---

## 🧪 Testing

### Backend Tests
```bash
cd backend

# Run all tests
uv run pytest

# Run with coverage
uv run pytest --cov=app --cov-report=html

# Run integration tests
uv run pytest tests/integration/
```

### Frontend Tests
```bash
cd frontend

# Unit tests
npm run test

# E2E tests
npx playwright test

# Accessibility tests
npx playwright test tests/e2e/accessibility.spec.ts
```

---

## 🚀 Deployment

### Backend
```bash
cd backend

# Production dependencies
uv pip install -e .

# Run with Gunicorn
uv run gunicorn app.main:app \
  --workers 4 \
  --worker-class uvicorn.workers.UvicornWorker \
  --bind 0.0.0.0:8000
```

### Frontend
```bash
cd frontend

# Build for production
npm run build

# Preview build
npm run preview
```

---

## 📊 Project Timeline

| Phase | Duration | Key Deliverables |
|-------|----------|------------------|
| **Phase 1:** Planning & Design | 2 weeks | Requirements, wireframes, DB schema |
| **Phase 2:** Frontend Development | 2 weeks | All public page sections |
| **Phase 3:** Backend Development | 2 weeks | All API endpoints |
| **Phase 4:** Admin Portal | 2 weeks | Full admin functionality |
| **Phase 5:** Integration & Testing | 1 week | E2E tests, bug fixes |
| **Phase 6:** Security Testing | 1 week | Penetration testing, audit |
| **Phase 7:** Deployment | 1 week | Production deployment |

**Total Duration:** 10 weeks

**Full timeline:** See [`PROJECT_PLAN.md`](./PROJECT_PLAN.md)

---

## 👥 Team Roles

- **QA Senior Director** - Project Sponsor
- **Delivery Managers (2)** - Requirements & Feedback
- **QA Leads (3)** - Admin Users & Content Managers
- **Backend Developer** - Python/FastAPI development
- **Frontend Developer** - React/TypeScript development
- **QA/Security Tester** - Testing & security audit

---

## 🛠️ Tech Stack Details

### Backend
- **FastAPI** - Modern, high-performance web framework
- **SQLAlchemy 2.0** - Async ORM with relationship management
- **Alembic** - Database migration tool
- **Pydantic v2** - Data validation and settings
- **PyJWT** - JSON Web Token implementation
- **Passlib** - Password hashing with bcrypt
- **uv** - Ultra-fast Python package manager

### Frontend
- **React 18+** - UI library with hooks and concurrent features
- **TypeScript** - Type-safe JavaScript
- **ShadCN UI** - High-quality accessible components
- **Tailwind CSS** - Utility-first CSS framework
- **React Router v6** - Client-side routing
- **React Hook Form** - Performant form handling
- **Zod** - TypeScript-first schema validation
- **Axios** - HTTP client with interceptors
- **Vite** - Fast build tool and dev server

### Testing
- **Pytest** - Python testing framework
- **Vitest** - Fast unit testing for React
- **React Testing Library** - Component testing
- **Playwright** - E2E browser testing
- **axe-core** - Accessibility testing

### Infrastructure
- **PostgreSQL** - Relational database
- **Uvicorn** - ASGI server
- **Gunicorn** - Production WSGI server
- **GitHub Actions** - CI/CD pipeline (optional)

---

## 📈 Success Metrics

- **Performance:** Page load <3s, API response <200ms
- **Accessibility:** Lighthouse score >90
- **Security:** Zero critical vulnerabilities
- **Code Quality:** 80%+ test coverage
- **Uptime:** 99.9% SLA

---

## 🤝 Contributing

1. Follow the project structure in `FOLDER_STRUCTURE.md`
2. Use slash commands for common tasks
3. Write tests for all new features
4. Follow security checklist before committing
5. Use code-reviewer agent before submitting

---

## 📄 License

Internal Evoke Technologies project. All rights reserved.

---

## 📞 Support

For questions or issues:
1. Check documentation in this repository
2. Review Claude Code setup guide
3. Contact project maintainers

---

## 🎓 Learning Resources

### Documentation
- [FastAPI Tutorial](https://fastapi.tiangolo.com/tutorial/)
- [uv Documentation](https://github.com/astral-sh/uv)
- [ShadCN UI Components](https://ui.shadcn.com/)
- [React Documentation](https://react.dev/)
- [Playwright Guide](https://playwright.dev/docs/intro)

### Best Practices
- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [React Best Practices](https://react.dev/learn/thinking-in-react)
- [Python Best Practices](https://docs.python-guide.org/)
- [PostgreSQL Performance](https://wiki.postgresql.org/wiki/Performance_Optimization)

---

## 🔄 Version History

- **v1.0.0** (2025-11-01) - Initial project setup with complete documentation

---

**Built with ❤️ by the Evoke Technologies QA Team**
