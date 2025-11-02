---
description: Prepare for deployment, build, or deploy to different environments
argument-hint: <action> [environment] [options]
allowed-tools: Read, Write, Edit, Bash, Glob
---

Build, deploy, or prepare application for different environments.

**Actions:** build | check | env | deploy | rollback

**Usage:**
- `/deploy build production` - Build for production
- `/deploy check` - Pre-deployment checklist
- `/deploy env staging` - Setup environment config
- `/deploy deploy staging` - Deploy to staging
- `/deploy rollback production` - Rollback last deployment

**Arguments:** $ARGUMENTS

Based on the action:

1. **build** - Build for environment:
   - Backend: Install production deps with uv
   - Frontend: Run `npm run build`
   - Optimize assets
   - Generate source maps (if dev/staging)
   - Run build verification tests
   - Report bundle sizes

2. **check** - Pre-deployment checklist:
   - ✓ All tests passing
   - ✓ Security audit clean
   - ✓ No critical vulnerabilities in deps
   - ✓ Environment variables configured
   - ✓ Database migrations ready
   - ✓ Backup created
   - ✓ Rollback plan documented
   - ✓ Monitoring configured
   - Report readiness status

3. **env** - Environment configuration:
   - Create/update `.env` for environment
   - Set appropriate values for:
     - DATABASE_URL
     - SECRET_KEY (generate if needed)
     - ALLOWED_ORIGINS
     - LOG_LEVEL
     - External service configs
   - Validate all required vars present
   - Show checklist of what to configure

4. **deploy** - Deploy to environment:
   - Pull latest code
   - Install dependencies
   - Run database migrations
   - Build application
   - Restart services
   - Run smoke tests
   - Report deployment status

   **Environments:** development | staging | production

   For staging/production:
   - Require confirmation
   - Create backup first
   - Deploy with zero-downtime strategy
   - Verify health checks pass

5. **rollback** - Rollback deployment:
   - Confirm rollback action
   - Restore previous version
   - Rollback database migrations if needed
   - Restart services
   - Verify rollback successful
   - Report status

**Deployment commands:**

Backend (Gunicorn + Uvicorn):
```bash
cd backend
uv pip install -e .
uv run alembic upgrade head
uv run gunicorn app.main:app \
  --workers 4 \
  --worker-class uvicorn.workers.UvicornWorker \
  --bind 0.0.0.0:8000
```

Frontend (Nginx):
```bash
cd frontend
npm run build
# Copy dist/ to web server
```

**Health checks:**
- Backend: `curl http://localhost:8000/health`
- Frontend: `curl http://localhost:3000`

Report deployment status with:
- Version deployed
- Timestamp
- Health check results
- Any issues or warnings
