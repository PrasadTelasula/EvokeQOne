# QA Team Portal - Deployment Guide

This guide provides comprehensive instructions for deploying the QA Team Portal to various environments.

## Table of Contents

- [Prerequisites](#prerequisites)
- [Environment Setup](#environment-setup)
- [Local Development Deployment](#local-development-deployment)
- [Production Deployment](#production-deployment)
- [Database Management](#database-management)
- [Monitoring](#monitoring)
- [Troubleshooting](#troubleshooting)
- [Rollback Procedures](#rollback-procedures)

## Prerequisites

### System Requirements

- **Operating System:** Ubuntu 22.04 LTS (recommended for production)
- **Docker:** 20.10+
- **Docker Compose:** 2.0+
- **Git:** 2.30+
- **Minimum Resources:**
  - CPU: 2 cores
  - RAM: 4GB
  - Disk: 20GB

### Required Software

```bash
# Install Docker
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh

# Install Docker Compose
sudo apt-get install docker-compose-plugin

# Verify installations
docker --version
docker compose version
```

## Environment Setup

### 1. Clone Repository

```bash
git clone https://github.com/your-org/qa-team-portal.git
cd qa-team-portal
```

### 2. Configure Environment Variables

#### Development Environment

```bash
# Copy example environment file
cp .env.example .env

# Edit .env with your values
nano .env
```

Required environment variables:
- `POSTGRES_USER` - Database username
- `POSTGRES_PASSWORD` - Database password
- `POSTGRES_DB` - Database name
- `SECRET_KEY` - Generate with: `openssl rand -hex 32`

#### Production Environment

```bash
# Copy production example
cp backend/.env.production.example backend/.env.production
cp frontend/.env.production.example frontend/.env.production

# Edit with production values
nano backend/.env.production
nano frontend/.env.production
```

Important production settings:
- Use strong passwords (minimum 16 characters)
- Set `ENVIRONMENT=production`
- Configure real SMTP credentials
- Set actual domain in `ALLOWED_ORIGINS`
- Configure Sentry DSN for error tracking

### 3. SSL Certificate Setup (Production Only)

```bash
# Install certbot
sudo apt-get install certbot

# Obtain SSL certificate
sudo certbot certonly --standalone -d qa-portal.evoketech.com \
  --non-interactive --agree-tos -m admin@evoketech.com

# Create SSL directory
mkdir -p nginx/ssl

# Link certificates
ln -sf /etc/letsencrypt/live/qa-portal.evoketech.com/fullchain.pem nginx/ssl/
ln -sf /etc/letsencrypt/live/qa-portal.evoketech.com/privkey.pem nginx/ssl/

# Set up auto-renewal
echo "0 0 * * 0 certbot renew --quiet && docker-compose restart nginx" | sudo crontab -
```

## Local Development Deployment

### Quick Start

```bash
# Start all services
docker-compose up -d

# Check status
docker-compose ps

# View logs
docker-compose logs -f
```

### Step-by-Step Deployment

#### 1. Start Database

```bash
docker-compose up -d db

# Wait for database to be ready
docker-compose logs -f db
```

#### 2. Initialize Database

```bash
# Run migrations
./scripts/init_db.sh

# Create admin user
./scripts/create_admin.py
```

#### 3. Start Backend

```bash
docker-compose up -d backend

# Check backend health
curl http://localhost:8000/api/v1/health
```

#### 4. Start Frontend

```bash
docker-compose up -d frontend

# Access application
open http://localhost:5173
```

### Accessing Services

- **Frontend:** http://localhost:5173
- **Backend API:** http://localhost:8000
- **API Documentation:** http://localhost:8000/api/v1/docs
- **Database:** localhost:5432

## Production Deployment

### Automated Deployment

```bash
# Deploy entire stack
./scripts/deploy_all.sh production

# Deploy backend only
./scripts/deploy_backend.sh production

# Deploy frontend only
./scripts/deploy_frontend.sh production
```

### Manual Production Deployment

#### 1. Server Setup

```bash
# Run server setup script (first time only)
sudo ./scripts/setup_server.sh

# Configure firewall
sudo ufw allow ssh
sudo ufw allow http
sudo ufw allow https
sudo ufw enable
```

#### 2. Database Setup

```bash
# Start database
docker-compose -f docker-compose.prod.yml up -d db

# Initialize database
./scripts/init_db.sh

# Create admin user
./scripts/create_admin.py
```

#### 3. Backend Deployment

```bash
# Build backend image
docker-compose -f docker-compose.prod.yml build backend

# Start backend
docker-compose -f docker-compose.prod.yml up -d backend

# Run migrations
docker-compose -f docker-compose.prod.yml exec backend alembic upgrade head

# Health check
curl http://localhost:8000/api/v1/health
```

#### 4. Frontend Deployment

```bash
# Build frontend image
docker-compose -f docker-compose.prod.yml build frontend

# Start frontend
docker-compose -f docker-compose.prod.yml up -d frontend
```

#### 5. Nginx Setup

```bash
# Update nginx configuration for production
nano nginx/conf.d/default.conf

# Uncomment HTTPS server block
# Update server_name with your domain

# Start nginx
docker-compose -f docker-compose.prod.yml up -d nginx

# Test configuration
docker-compose -f docker-compose.prod.yml exec nginx nginx -t

# Reload nginx
docker-compose -f docker-compose.prod.yml exec nginx nginx -s reload
```

#### 6. Health Check

```bash
# Run health check script
./scripts/health_check.sh
```

### Zero-Downtime Deployment

For production updates without downtime:

```bash
# Pull latest code
git pull origin main

# Build new images
docker-compose -f docker-compose.prod.yml build

# Create database backup
./scripts/backup_db.sh

# Deploy with rolling update
docker-compose -f docker-compose.prod.yml up -d --no-deps --build backend
docker-compose -f docker-compose.prod.yml up -d --no-deps --build frontend

# Run migrations
docker-compose -f docker-compose.prod.yml exec -T backend alembic upgrade head

# Health check
./scripts/health_check.sh
```

## Database Management

### Backup Database

```bash
# Manual backup
./scripts/backup_db.sh

# Automated daily backups (add to crontab)
crontab -e
# Add: 0 2 * * * /opt/qa-portal/scripts/backup_db.sh
```

Backups are stored in `./backups/` directory with 30-day retention.

### Restore Database

```bash
# List available backups
ls -lh backups/

# Restore from backup
./scripts/restore_db.sh backups/backup_qa_portal_20251101_020000.sql.gz
```

### Database Migrations

```bash
# Create new migration
docker-compose exec backend alembic revision --autogenerate -m "description"

# Apply migrations
docker-compose exec backend alembic upgrade head

# Rollback last migration
docker-compose exec backend alembic downgrade -1

# View migration history
docker-compose exec backend alembic history
```

## Monitoring

### Health Checks

```bash
# Run comprehensive health check
./scripts/health_check.sh

# Check individual services
curl http://localhost:8000/api/v1/health         # Backend
curl http://localhost:8000/api/v1/health/db      # Database
curl http://localhost:5173                        # Frontend
```

### Logs

```bash
# View all logs
docker-compose logs -f

# View specific service logs
docker-compose logs -f backend
docker-compose logs -f frontend
docker-compose logs -f db

# View last 100 lines
docker-compose logs --tail=100 backend

# View logs with timestamps
docker-compose logs -f -t backend
```

### Resource Monitoring

```bash
# Container stats
docker stats

# Disk usage
docker system df

# Container inspection
docker inspect qa-portal-backend
```

### Monitoring Stack (Optional)

Start Prometheus, Grafana, and Loki:

```bash
# Start monitoring services
docker-compose -f docker-compose.monitoring.yml up -d

# Access dashboards
# Grafana: http://localhost:3000 (admin/admin)
# Prometheus: http://localhost:9090
```

## Troubleshooting

### Common Issues

#### Database Connection Failed

```bash
# Check if database is running
docker-compose ps db

# Check database logs
docker-compose logs db

# Verify connection string
docker-compose exec backend env | grep DATABASE_URL

# Test connection manually
docker-compose exec db psql -U postgres -d qa_portal -c "SELECT 1"
```

#### Backend Not Starting

```bash
# Check backend logs
docker-compose logs backend

# Verify environment variables
docker-compose exec backend env

# Check migrations
docker-compose exec backend alembic current

# Restart backend
docker-compose restart backend
```

#### Frontend Not Loading

```bash
# Check frontend logs
docker-compose logs frontend

# Verify environment variables
docker-compose exec frontend env | grep VITE

# Check nginx configuration
docker-compose exec nginx nginx -t

# Rebuild frontend
docker-compose up -d --build frontend
```

#### Disk Space Full

```bash
# Check disk usage
df -h

# Clean up Docker
docker system prune -a -f

# Remove old backups
find backups/ -mtime +30 -delete

# Remove old logs
find backend/storage/logs/ -mtime +7 -delete
```

### Debug Mode

```bash
# Run backend in debug mode
docker-compose -f docker-compose.yml run --rm -e LOG_LEVEL=DEBUG backend

# Run frontend in debug mode
docker-compose -f docker-compose.yml run --rm frontend npm run dev -- --debug
```

## Rollback Procedures

### Rollback Application

```bash
# 1. Stop current version
docker-compose -f docker-compose.prod.yml down

# 2. Checkout previous version
git log --oneline -10  # View recent commits
git checkout <commit-hash>

# 3. Restore database backup (if needed)
./scripts/restore_db.sh backups/backup_before_deploy.sql.gz

# 4. Deploy previous version
docker-compose -f docker-compose.prod.yml up -d --build

# 5. Health check
./scripts/health_check.sh
```

### Rollback Database Migration

```bash
# Rollback one migration
docker-compose exec backend alembic downgrade -1

# Rollback to specific revision
docker-compose exec backend alembic downgrade <revision>

# Restore from backup (last resort)
./scripts/restore_db.sh backups/backup_before_migration.sql.gz
```

## CI/CD Deployment

### GitHub Actions

Automatic deployment is triggered on push to `main` branch. See `.github/workflows/deploy.yml`.

#### Required Secrets

Configure these secrets in GitHub repository settings:

- `PROD_SERVER_HOST` - Production server IP/hostname
- `PROD_SERVER_USER` - SSH username
- `PROD_SERVER_SSH_KEY` - SSH private key
- `PROD_SERVER_PORT` - SSH port (default: 22)
- `VITE_API_BASE_URL` - Frontend API URL
- `SLACK_WEBHOOK` - Slack webhook for notifications (optional)

### Manual Trigger

```bash
# Trigger deployment via GitHub CLI
gh workflow run deploy.yml

# View workflow status
gh run list --workflow=deploy.yml
```

## Security Checklist

Before production deployment:

- [ ] Change default passwords
- [ ] Generate strong SECRET_KEY
- [ ] Configure SSL/TLS certificates
- [ ] Set up firewall rules
- [ ] Enable automated backups
- [ ] Configure error tracking (Sentry)
- [ ] Set up monitoring and alerts
- [ ] Review CORS origins
- [ ] Disable debug mode
- [ ] Configure rate limiting
- [ ] Set up log rotation
- [ ] Review file upload permissions
- [ ] Enable audit logging

## Performance Optimization

### Database

```bash
# Enable connection pooling (already configured in SQLAlchemy)
# Adjust pool size in backend/app/db/session.py if needed

# Create indexes for frequent queries
docker-compose exec backend alembic revision -m "add indexes"
# Add index creation in migration file
```

### Backend

```bash
# Increase worker processes (in Dockerfile or docker-compose)
# CMD ["uvicorn", "app.main:app", "--workers", "4", "--host", "0.0.0.0"]

# Enable caching (Redis - optional)
# Add redis service to docker-compose.prod.yml
```

### Frontend

```bash
# Enable compression (already configured in nginx)
# Enable browser caching (already configured)

# Monitor bundle size
cd frontend && npm run build -- --stats
```

## Support

For deployment issues:

1. Check logs: `docker-compose logs -f`
2. Run health check: `./scripts/health_check.sh`
3. Review documentation: `DOCKER.md`, `MONITORING.md`
4. Contact: support@evoketech.com
