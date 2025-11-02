# QA Team Portal - Deployment Quick Start

Quick reference guide for deploying the QA Team Portal.

## Quick Start

### Local Development (5 minutes)

```bash
# 1. Copy environment file
cp .env.example .env

# 2. Start all services
docker-compose up -d

# 3. Initialize database
./scripts/init_db.sh

# 4. Create admin user
./scripts/create_admin.py

# 5. Access application
open http://localhost:5173
```

Login: admin@evoketech.com / admin123 (change immediately!)

### Production Deployment

```bash
# 1. Configure environment
cp backend/.env.production.example backend/.env.production
cp frontend/.env.production.example frontend/.env.production
# Edit files with production values

# 2. Deploy
./scripts/deploy_all.sh production

# 3. Health check
./scripts/health_check.sh
```

## Service URLs

### Development
- Frontend: http://localhost:5173
- Backend: http://localhost:8000
- API Docs: http://localhost:8000/api/v1/docs
- Database: localhost:5432

### Monitoring
- Grafana: http://localhost:3000 (admin/admin)
- Prometheus: http://localhost:9090

## Essential Commands

### Start/Stop Services

```bash
# Development
docker-compose up -d              # Start all
docker-compose down               # Stop all
docker-compose restart backend    # Restart service

# Production
docker-compose -f docker-compose.prod.yml up -d
docker-compose -f docker-compose.prod.yml down
```

### View Logs

```bash
docker-compose logs -f                    # All services
docker-compose logs -f backend            # Backend only
docker-compose logs --tail=100 backend    # Last 100 lines
```

### Database Management

```bash
./scripts/backup_db.sh                    # Create backup
./scripts/restore_db.sh backups/file.gz   # Restore backup
./scripts/init_db.sh                      # Initialize database
./scripts/create_admin.py                 # Create admin user
```

### Deployment

```bash
./scripts/deploy_backend.sh production    # Deploy backend
./scripts/deploy_frontend.sh production   # Deploy frontend
./scripts/deploy_all.sh production        # Deploy everything
./scripts/health_check.sh                 # Check health
```

## File Structure

```
qa-team-portal/
├── backend/
│   ├── Dockerfile              # Production backend image
│   ├── Dockerfile.dev          # Development backend image
│   └── .env.production.example # Backend environment template
├── frontend/
│   ├── Dockerfile              # Production frontend image
│   ├── Dockerfile.dev          # Development frontend image
│   ├── nginx.conf              # Frontend nginx config
│   └── .env.production.example # Frontend environment template
├── scripts/
│   ├── init_db.sh              # Initialize database
│   ├── backup_db.sh            # Backup database
│   ├── restore_db.sh           # Restore database
│   ├── create_admin.py         # Create admin user
│   ├── deploy_backend.sh       # Deploy backend
│   ├── deploy_frontend.sh      # Deploy frontend
│   ├── deploy_all.sh           # Deploy full stack
│   └── health_check.sh         # Health check
├── nginx/
│   ├── nginx.conf              # Main nginx config
│   └── conf.d/default.conf     # Reverse proxy config
├── monitoring/
│   ├── prometheus/             # Prometheus config
│   ├── grafana/                # Grafana dashboards
│   ├── loki/                   # Loki config
│   └── promtail/               # Promtail config
├── .github/workflows/
│   ├── backend-tests.yml       # Backend CI
│   ├── frontend-tests.yml      # Frontend CI
│   ├── security-scan.yml       # Security scanning
│   └── deploy.yml              # Production deployment
├── docker-compose.yml          # Development stack
├── docker-compose.prod.yml     # Production stack
├── docker-compose.monitoring.yml # Monitoring stack
├── .env.example                # Environment template
├── DEPLOYMENT.md               # Complete deployment guide
├── DOCKER.md                   # Docker guide
└── MONITORING.md               # Monitoring guide
```

## Environment Variables

### Required

```bash
# Database
POSTGRES_USER=postgres
POSTGRES_PASSWORD=your-secure-password
POSTGRES_DB=qa_portal

# Security (generate with: openssl rand -hex 32)
SECRET_KEY=your-secret-key

# Frontend
VITE_API_BASE_URL=http://localhost:8000/api/v1
```

### Optional

```bash
# Email (for password reset)
MAIL_USERNAME=your-email@example.com
MAIL_PASSWORD=your-email-password
MAIL_FROM=noreply@evoketech.com

# Monitoring
SENTRY_DSN=your-sentry-dsn
```

## Troubleshooting

### Container won't start

```bash
docker-compose logs [service]
docker-compose down
docker-compose up -d --build
```

### Database connection failed

```bash
docker-compose ps db
docker-compose logs db
docker-compose restart db
```

### Can't access frontend

```bash
docker-compose logs frontend
docker-compose restart frontend
curl http://localhost:5173
```

### Out of disk space

```bash
df -h
docker system prune -a --volumes
find backups/ -mtime +30 -delete
```

## Health Checks

```bash
# Run comprehensive health check
./scripts/health_check.sh

# Manual checks
curl http://localhost:8000/api/v1/health         # Backend
curl http://localhost:8000/api/v1/health/db      # Database
curl http://localhost:5173                        # Frontend
```

## CI/CD Setup

### Required GitHub Secrets

```
PROD_SERVER_HOST        # Production server IP/hostname
PROD_SERVER_USER        # SSH username
PROD_SERVER_SSH_KEY     # SSH private key
PROD_SERVER_PORT        # SSH port (default: 22)
VITE_API_BASE_URL       # Frontend API URL
SLACK_WEBHOOK           # Slack webhook (optional)
```

### Trigger Deployment

Automatic: Push to `main` branch
Manual: `gh workflow run deploy.yml`

## Monitoring

### Start Monitoring Stack

```bash
# Start Prometheus, Grafana, Loki
docker-compose -f docker-compose.monitoring.yml up -d

# Access dashboards
open http://localhost:3000  # Grafana (admin/admin)
open http://localhost:9090  # Prometheus
```

### View Metrics

```bash
# Prometheus metrics
curl http://localhost:9090/api/v1/targets

# Application metrics
curl http://localhost:8000/api/v1/metrics
```

## Backup Strategy

### Automated Backups

```bash
# Add to crontab
crontab -e

# Daily backup at 2 AM
0 2 * * * /path/to/qa-portal/scripts/backup_db.sh
```

### Manual Backup

```bash
# Create backup
./scripts/backup_db.sh

# Backups stored in: ./backups/
# Retention: 30 days (configurable)
```

### Restore

```bash
# List backups
ls -lh backups/

# Restore from backup
./scripts/restore_db.sh backups/backup_20251101_020000.sql.gz
```

## Security Checklist

Before production:

- [ ] Change default passwords
- [ ] Generate strong SECRET_KEY
- [ ] Configure SSL/TLS certificates
- [ ] Set up firewall
- [ ] Enable automated backups
- [ ] Configure error tracking
- [ ] Set up monitoring
- [ ] Review CORS origins
- [ ] Test health checks
- [ ] Review security scan results

## Performance Tips

### Database

```bash
# Connection pooling (already configured)
# Indexes for frequent queries (add via migrations)
docker-compose exec backend alembic revision -m "add indexes"
```

### Backend

```bash
# Increase workers (edit Dockerfile or docker-compose)
# CMD ["uvicorn", "app.main:app", "--workers", "4"]
```

### Frontend

```bash
# Enable caching (already configured in nginx)
# Optimize bundle size
cd frontend && npm run build -- --stats
```

## Common Issues

### Issue: "Port already in use"

```bash
# Find process using port
sudo lsof -i :8000
# Kill process
kill -9 <PID>
```

### Issue: "Database migration failed"

```bash
# Check migration status
docker-compose exec backend alembic current

# Rollback one migration
docker-compose exec backend alembic downgrade -1

# Reapply migrations
docker-compose exec backend alembic upgrade head
```

### Issue: "Frontend shows 404"

```bash
# Check nginx config
docker-compose exec frontend nginx -t

# Check if files exist
docker-compose exec frontend ls -la /usr/share/nginx/html/

# Rebuild frontend
docker-compose up -d --build frontend
```

## Support

### Documentation

- **DEPLOYMENT.md** - Complete deployment guide (3,500+ lines)
- **DOCKER.md** - Docker guide (2,000+ lines)
- **MONITORING.md** - Monitoring guide (1,800+ lines)
- **DEPLOYMENT_SUMMARY.md** - Detailed summary

### Scripts

All scripts in `scripts/` directory are documented and executable.

### Contact

For issues: support@evoketech.com

## Next Steps

1. Start development: `docker-compose up -d`
2. Configure production environment
3. Set up CI/CD secrets
4. Deploy to production: `./scripts/deploy_all.sh production`
5. Enable monitoring: `docker-compose -f docker-compose.monitoring.yml up -d`
6. Set up automated backups

---

For detailed information, see:
- DEPLOYMENT.md - Complete deployment guide
- DOCKER.md - Docker usage and troubleshooting
- MONITORING.md - Monitoring and logging setup
