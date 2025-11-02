---
name: cicd
description: Set up and manage CI/CD pipelines with GitHub Actions or Jenkins. Automate testing, building, and deployment. Auto-invokes devops-engineer agent.
---

You help set up and manage CI/CD pipelines for the QA Team Portal.

## Usage

```bash
/cicd <action> [options]
```

## Actions

### `init [platform]`
Initialize CI/CD pipeline configuration

**Example:**
```bash
/cicd init github-actions
/cicd init jenkins
/cicd init gitlab-ci
```

**What it does:**
- Creates workflow/pipeline configuration
- Sets up test jobs
- Configures build jobs
- Sets up deployment jobs
- Configures secrets and environment variables
- Creates status badges

---

### `test [options]`
Run CI/CD pipeline locally

**Example:**
```bash
/cicd test
/cicd test --workflow deploy
/cicd test --job backend-tests
```

**What it does:**
- Validates workflow syntax
- Runs jobs locally (using act for GitHub Actions)
- Tests without committing
- Verifies secrets are set
- Checks job dependencies

---

### `deploy <environment>`
Trigger deployment pipeline

**Example:**
```bash
/cicd deploy staging
/cicd deploy production
/cicd deploy production --skip-tests
```

**What it does:**
- Triggers deployment workflow
- Runs all tests first
- Builds Docker images
- Pushes to registry
- Deploys to environment
- Runs smoke tests
- Sends notifications

---

### `status [options]`
Check pipeline status

**Example:**
```bash
/cicd status
/cicd status --workflow deploy
/cicd status --recent 10
```

**What it does:**
- Shows recent workflow runs
- Displays job statuses
- Shows duration and timing
- Lists failed jobs
- Provides run URLs

---

### `logs [run-id]`
View pipeline logs

**Example:**
```bash
/cicd logs
/cicd logs latest
/cicd logs 1234567890
/cicd logs --job backend-tests
```

**What it does:**
- Fetches workflow run logs
- Shows job outputs
- Highlights errors
- Displays timestamps
- Provides debugging info

---

### `cancel [run-id]`
Cancel running pipeline

**Example:**
```bash
/cicd cancel
/cicd cancel latest
/cicd cancel 1234567890
```

**What it does:**
- Cancels workflow run
- Stops all running jobs
- Cleans up resources
- Logs cancellation

---

### `secrets <action>`
Manage pipeline secrets

**Example:**
```bash
/cicd secrets list
/cicd secrets add DATABASE_URL
/cicd secrets delete OLD_SECRET
```

**What it does:**
- Lists configured secrets
- Adds new secrets
- Updates existing secrets
- Deletes secrets
- Validates secret names

---

## Common Workflows

### 1. Initial Setup
```bash
# Initialize GitHub Actions
/cicd init github-actions

# Test locally
/cicd test

# Commit and push
git add .github/workflows/
git commit -m "Add CI/CD pipeline"
git push
```

### 2. Deploy to Staging
```bash
# Check status
/cicd status

# Deploy to staging
/cicd deploy staging

# Monitor deployment
/cicd logs latest
```

### 3. Deploy to Production
```bash
# Run tests first
/test all

# Deploy to production
/cicd deploy production

# Verify deployment
/monitor health
```

### 4. Debug Failed Pipeline
```bash
# Check status
/cicd status

# View logs
/cicd logs latest

# Test locally
/cicd test

# Fix and redeploy
git push
```

## What Gets Created

### GitHub Actions Workflows

```yaml
.github/workflows/
├── ci.yml                  # Continuous Integration
├── deploy-staging.yml      # Staging deployment
├── deploy-production.yml   # Production deployment
├── test.yml               # Run tests
└── security-scan.yml      # Security scanning
```

### Jenkins Pipelines

```groovy
Jenkinsfile                # Main pipeline
jenkins/
├── Jenkinsfile.staging    # Staging pipeline
├── Jenkinsfile.production # Production pipeline
└── shared-library/        # Shared pipeline code
```

### GitLab CI

```yaml
.gitlab-ci.yml            # Main CI/CD config
```

## GitHub Actions Pipeline Example

**File:** `.github/workflows/ci.yml`

```yaml
name: CI Pipeline

on:
  push:
    branches: [main, develop]
  pull_request:
    branches: [main]

jobs:
  backend-tests:
    runs-on: ubuntu-latest

    services:
      postgres:
        image: postgres:14
        env:
          POSTGRES_PASSWORD: postgres
          POSTGRES_DB: test_qa_portal
        options: >-
          --health-cmd pg_isready
          --health-interval 10s
          --health-timeout 5s
          --health-retries 5

    steps:
      - uses: actions/checkout@v3

      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'

      - name: Install dependencies
        run: |
          pip install uv
          cd backend
          uv pip install -r requirements.txt

      - name: Run tests
        run: |
          cd backend
          pytest tests/ -v --cov=app --cov-report=xml

      - name: Upload coverage
        uses: codecov/codecov-action@v3
        with:
          file: ./backend/coverage.xml

  frontend-tests:
    runs-on: ubuntu-latest

    steps:
      - uses: actions/checkout@v3

      - name: Setup Node.js
        uses: actions/setup-node@v3
        with:
          node-version: '20'

      - name: Install dependencies
        run: |
          cd frontend
          npm ci

      - name: Run unit tests
        run: |
          cd frontend
          npm run test:unit

      - name: Run E2E tests
        run: |
          cd frontend
          npm run test:e2e

  security-scan:
    runs-on: ubuntu-latest

    steps:
      - uses: actions/checkout@v3

      - name: Run Bandit security scan
        run: |
          pip install bandit
          bandit -r backend/app -f json -o bandit-report.json

      - name: Run Safety check
        run: |
          pip install safety
          safety check --json

  build:
    needs: [backend-tests, frontend-tests, security-scan]
    runs-on: ubuntu-latest

    steps:
      - uses: actions/checkout@v3

      - name: Set up Docker Buildx
        uses: docker/setup-buildx-action@v2

      - name: Build images
        run: |
          docker-compose build

      - name: Push to registry
        if: github.ref == 'refs/heads/main'
        run: |
          echo ${{ secrets.DOCKER_PASSWORD }} | docker login -u ${{ secrets.DOCKER_USERNAME }} --password-stdin
          docker-compose push
```

## Deployment Pipeline Example

**File:** `.github/workflows/deploy-production.yml`

```yaml
name: Deploy to Production

on:
  workflow_dispatch:
  push:
    branches:
      - main
    tags:
      - 'v*'

jobs:
  deploy:
    runs-on: ubuntu-latest
    environment: production

    steps:
      - uses: actions/checkout@v3

      - name: Run tests
        run: |
          # Backend tests
          cd backend
          pip install uv
          uv pip install -r requirements.txt
          pytest tests/

          # Frontend tests
          cd ../frontend
          npm ci
          npm run test

      - name: Build Docker images
        run: |
          docker build -t qa-portal-backend:${{ github.sha }} ./backend
          docker build -t qa-portal-frontend:${{ github.sha }} ./frontend

      - name: Push to registry
        run: |
          echo ${{ secrets.DOCKER_PASSWORD }} | docker login -u ${{ secrets.DOCKER_USERNAME }} --password-stdin
          docker push qa-portal-backend:${{ github.sha }}
          docker push qa-portal-frontend:${{ github.sha }}

      - name: Deploy to server
        uses: appleboy/ssh-action@master
        with:
          host: ${{ secrets.PROD_SERVER_HOST }}
          username: ${{ secrets.PROD_SERVER_USER }}
          key: ${{ secrets.PROD_SERVER_SSH_KEY }}
          script: |
            cd /opt/qa-portal

            # Backup database
            ./scripts/backup_database.sh

            # Pull new images
            docker pull qa-portal-backend:${{ github.sha }}
            docker pull qa-portal-frontend:${{ github.sha }}

            # Update docker-compose
            export IMAGE_TAG=${{ github.sha }}
            docker-compose up -d

            # Run migrations
            docker-compose exec -T backend alembic upgrade head

            # Health check
            sleep 10
            curl -f http://localhost/api/health || exit 1

      - name: Smoke tests
        run: |
          curl -f https://qa-portal.evoketech.com/api/health
          curl -f https://qa-portal.evoketech.com/

      - name: Notify deployment
        if: always()
        uses: 8398a7/action-slack@v3
        with:
          status: ${{ job.status }}
          text: 'Production deployment ${{ job.status }}'
          webhook_url: ${{ secrets.SLACK_WEBHOOK }}
```

## Pipeline Stages

### 1. Test Stage
- Lint code
- Run unit tests
- Run integration tests
- Check code coverage
- Security scanning

### 2. Build Stage
- Build Docker images
- Optimize bundles
- Run Lighthouse audit
- Generate documentation

### 3. Deploy Stage
- Backup database
- Pull new images
- Update containers
- Run migrations
- Health checks
- Smoke tests

### 4. Post-Deploy
- Monitor deployment
- Send notifications
- Update status badges
- Generate deployment report

## Required Secrets

### GitHub Actions Secrets

```bash
# Docker Registry
DOCKER_USERNAME=<username>
DOCKER_PASSWORD=<password>

# Server Access
PROD_SERVER_HOST=<server-ip>
PROD_SERVER_USER=<ssh-user>
PROD_SERVER_SSH_KEY=<private-key>

# Database
DATABASE_URL=<connection-string>

# API Keys
SENTRY_DSN=<sentry-dsn>
SLACK_WEBHOOK=<webhook-url>

# Application
SECRET_KEY=<jwt-secret>
```

### Setting Secrets
```bash
# Via GitHub UI
Settings → Secrets and variables → Actions → New repository secret

# Via GitHub CLI
gh secret set DOCKER_USERNAME
gh secret set DOCKER_PASSWORD
```

## Example Output

### Pipeline Status
```bash
/cicd status
```

```
Recent Workflow Runs
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

✅ CI Pipeline               #145   main    2m ago    2m 34s
✅ Deploy to Staging         #144   main    1h ago    5m 12s
❌ CI Pipeline               #143   feat    2h ago    1m 45s
✅ Security Scan             #142   main    3h ago    45s

Latest Run: CI Pipeline (#145)
  Status: ✅ Success
  Branch: main
  Commit: abc1234 "Add team members API"
  Duration: 2m 34s

  Jobs:
    ✅ backend-tests     (45s)
    ✅ frontend-tests    (1m 12s)
    ✅ security-scan     (23s)
    ✅ build            (14s)
```

### Deployment Output
```bash
/cicd deploy production
```

```
Deploying to Production
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Workflow: Deploy to Production
Run: #146

Running Pre-Deployment Checks...
  ✅ All tests passed
  ✅ Security scan clean
  ✅ No blocking issues

Building Images...
  ✅ Backend image built
  ✅ Frontend image built
  ✅ Images pushed to registry

Deploying to Server...
  ✅ Database backup created
  ✅ New images pulled
  ✅ Containers updated
  ✅ Migrations applied

Post-Deployment Checks...
  ✅ Health check passed
  ✅ Smoke tests passed
  ✅ Application responsive

✅ Deployment successful!

URL: https://qa-portal.evoketech.com
Duration: 5m 23s
```

## Best Practices

### Pipeline Design
- Run tests in parallel
- Cache dependencies
- Use matrix builds for cross-platform
- Fail fast on errors
- Keep pipelines fast (< 10 minutes)

### Security
- Never commit secrets
- Use encrypted secrets
- Rotate credentials regularly
- Scan for vulnerabilities
- Sign commits

### Deployment
- Always backup before deploy
- Run migrations safely
- Implement health checks
- Use blue-green deployments
- Have rollback plan

### Monitoring
- Track deployment frequency
- Monitor failure rates
- Set up alerts for failures
- Log all deployments
- Generate deployment reports

## Tips

- Test pipelines locally before pushing
- Use workflow templates for consistency
- Document required secrets
- Set up status badges in README
- Monitor pipeline performance
- Keep workflows DRY (reuse steps)
- Use environments for approvals
- Tag releases properly

## Related Commands

- `/deploy` - Manual deployment
- `/test` - Run tests
- `/security` - Security scanning
- `/backup` - Database backups
- `/monitor` - Monitor deployments

## Agent Invoked

**devops-engineer** agent - Full CI/CD expertise, GitHub Actions, Jenkins, GitLab CI, deployment automation
