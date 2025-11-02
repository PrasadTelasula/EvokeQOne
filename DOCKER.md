# QA Team Portal - Docker Guide

Complete guide for Docker-based development and deployment.

## Table of Contents

- [Overview](#overview)
- [Docker Architecture](#docker-architecture)
- [Getting Started](#getting-started)
- [Development Workflow](#development-workflow)
- [Production Configuration](#production-configuration)
- [Docker Commands](#docker-commands)
- [Troubleshooting](#troubleshooting)
- [Best Practices](#best-practices)

## Overview

The QA Team Portal uses Docker for containerization with the following benefits:

- **Consistency:** Same environment across development, staging, and production
- **Isolation:** Services run in isolated containers
- **Scalability:** Easy to scale services independently
- **Portability:** Runs on any platform with Docker installed

### Services

- **db** - PostgreSQL 14 database
- **backend** - FastAPI Python application
- **frontend** - React application with Nginx
- **nginx** - Reverse proxy and load balancer (production)

## Docker Architecture

### Development Stack (docker-compose.yml)

```
┌─────────────────────────────────────────┐
│          Docker Network                  │
│                                          │
│  ┌──────────┐  ┌──────────┐  ┌────────┐│
│  │ Frontend │  │ Backend  │  │   DB   ││
│  │  :5173   │  │  :8000   │  │ :5432  ││
│  │  (Vite)  │  │ (FastAPI)│  │(Postgres)│
│  └──────────┘  └──────────┘  └────────┘│
│                                          │
└─────────────────────────────────────────┘
```

### Production Stack (docker-compose.prod.yml)

```
┌─────────────────────────────────────────────────┐
│             Docker Network                       │
│                                                  │
│  ┌────────┐  ┌──────────┐  ┌──────────┐  ┌────┐│
│  │ Nginx  │─▶│ Frontend │  │ Backend  │  │ DB ││
│  │  :80   │  │   :80    │  │  :8000   │  │:5432│
│  │  :443  │  │ (Nginx)  │  │ (FastAPI)│  │(PG) ││
│  └────────┘  └──────────┘  └──────────┘  └────┘│
│                                                  │
└─────────────────────────────────────────────────┘
```

## Getting Started

### Prerequisites

```bash
# Check Docker installation
docker --version
# Should be 20.10+

# Check Docker Compose
docker compose version
# Should be 2.0+
```

### Initial Setup

```bash
# 1. Clone repository
git clone https://github.com/your-org/qa-team-portal.git
cd qa-team-portal

# 2. Configure environment
cp .env.example .env
nano .env

# 3. Start all services
docker-compose up -d

# 4. Initialize database
./scripts/init_db.sh

# 5. Create admin user
./scripts/create_admin.py

# 6. Check status
docker-compose ps
```

## Development Workflow

### Starting Services

```bash
# Start all services
docker-compose up -d

# Start specific service
docker-compose up -d backend

# Start with logs visible
docker-compose up backend

# Start and rebuild
docker-compose up -d --build
```

### Stopping Services

```bash
# Stop all services
docker-compose stop

# Stop specific service
docker-compose stop backend

# Stop and remove containers
docker-compose down

# Stop and remove containers + volumes
docker-compose down -v
```

### Viewing Logs

```bash
# All services
docker-compose logs -f

# Specific service
docker-compose logs -f backend

# Last 100 lines
docker-compose logs --tail=100 backend

# With timestamps
docker-compose logs -f -t backend
```

### Hot Reload

Development containers are configured with hot reload:

**Backend (FastAPI):**
- Changes to Python files automatically reload the server
- Volume: `./backend:/app`

**Frontend (Vite):**
- Changes to TypeScript/React files trigger HMR
- Volume: `./frontend:/app` (node_modules excluded)

### Executing Commands

```bash
# Run command in backend container
docker-compose exec backend <command>

# Examples:
docker-compose exec backend pytest tests/
docker-compose exec backend alembic upgrade head
docker-compose exec backend python -c "import sys; print(sys.version)"

# Run command in frontend container
docker-compose exec frontend npm run test
docker-compose exec frontend npm run lint

# Run command in database container
docker-compose exec db psql -U postgres -d qa_portal
```

### Database Management

```bash
# Access database shell
docker-compose exec db psql -U postgres -d qa_portal

# Run SQL file
docker-compose exec -T db psql -U postgres -d qa_portal < script.sql

# Backup database
./scripts/backup_db.sh

# Restore database
./scripts/restore_db.sh backups/backup_20251101.sql.gz

# View database logs
docker-compose logs -f db
```

## Production Configuration

### Environment Files

Create production environment files:

```bash
# Backend
cp backend/.env.production.example backend/.env.production

# Frontend
cp frontend/.env.production.example frontend/.env.production

# Docker Compose
cp .env.example .env
```

### Building Production Images

```bash
# Build all images
docker-compose -f docker-compose.prod.yml build

# Build specific service
docker-compose -f docker-compose.prod.yml build backend

# Build with no cache
docker-compose -f docker-compose.prod.yml build --no-cache

# Build and push to registry
docker-compose -f docker-compose.prod.yml build
docker tag qa-portal-backend:latest registry.example.com/qa-portal-backend:latest
docker push registry.example.com/qa-portal-backend:latest
```

### Starting Production

```bash
# Start production stack
docker-compose -f docker-compose.prod.yml up -d

# With specific profile
docker-compose -f docker-compose.prod.yml --profile monitoring up -d

# Check status
docker-compose -f docker-compose.prod.yml ps

# View logs
docker-compose -f docker-compose.prod.yml logs -f
```

## Docker Commands

### Container Management

```bash
# List running containers
docker ps

# List all containers
docker ps -a

# Container stats
docker stats

# Inspect container
docker inspect qa-portal-backend

# Start container
docker start qa-portal-backend

# Stop container
docker stop qa-portal-backend

# Restart container
docker restart qa-portal-backend

# Remove container
docker rm qa-portal-backend

# Remove all stopped containers
docker container prune
```

### Image Management

```bash
# List images
docker images

# Remove image
docker rmi qa-portal-backend:latest

# Remove unused images
docker image prune

# Remove all unused images
docker image prune -a

# View image history
docker history qa-portal-backend:latest

# Tag image
docker tag qa-portal-backend:latest qa-portal-backend:v1.0.0
```

### Volume Management

```bash
# List volumes
docker volume ls

# Inspect volume
docker volume inspect qa-portal_postgres_data

# Remove volume
docker volume rm qa-portal_postgres_data

# Remove all unused volumes
docker volume prune
```

### Network Management

```bash
# List networks
docker network ls

# Inspect network
docker network inspect qa-portal_qa-portal-network

# Remove network
docker network rm qa-portal_qa-portal-network

# Remove all unused networks
docker network prune
```

### System Management

```bash
# View disk usage
docker system df

# Clean up everything
docker system prune -a --volumes

# View system-wide info
docker info

# View Docker version
docker version
```

## Troubleshooting

### Container Won't Start

```bash
# Check logs
docker-compose logs backend

# Inspect container
docker inspect qa-portal-backend

# Check if port is already in use
sudo netstat -tulpn | grep 8000

# Remove and recreate
docker-compose down
docker-compose up -d
```

### Database Connection Issues

```bash
# Check if database is running
docker-compose ps db

# View database logs
docker-compose logs db

# Test connection
docker-compose exec db psql -U postgres -c "SELECT 1"

# Verify environment variables
docker-compose exec backend env | grep DATABASE_URL

# Restart database
docker-compose restart db
```

### Out of Disk Space

```bash
# Check disk usage
df -h
docker system df

# Clean up stopped containers
docker container prune

# Clean up unused images
docker image prune -a

# Clean up unused volumes
docker volume prune

# Clean up everything
docker system prune -a --volumes
```

### Permission Issues

```bash
# Fix file permissions
sudo chown -R $USER:$USER .

# Fix volume permissions
docker-compose exec backend chown -R appuser:appuser /app/storage

# Run as root (debugging only)
docker-compose exec -u root backend bash
```

### Networking Issues

```bash
# Check network
docker network ls
docker network inspect qa-portal_qa-portal-network

# Test connectivity between containers
docker-compose exec backend ping db
docker-compose exec frontend ping backend

# Recreate network
docker-compose down
docker network rm qa-portal_qa-portal-network
docker-compose up -d
```

### Build Issues

```bash
# Clear build cache
docker builder prune

# Build with no cache
docker-compose build --no-cache

# Check Dockerfile
docker build -t test ./backend

# Use build kit for better errors
DOCKER_BUILDKIT=1 docker build -t test ./backend
```

## Best Practices

### Development

1. **Use .dockerignore**
   - Exclude unnecessary files from build context
   - Speeds up builds and reduces image size

2. **Mount source code as volumes**
   - Enables hot reload
   - No need to rebuild for code changes

3. **Don't commit .env files**
   - Use .env.example as template
   - Add .env to .gitignore

4. **Use docker-compose for multi-container**
   - Easier than managing multiple `docker run` commands
   - Automatically handles networking

5. **Name containers consistently**
   - Use `container_name` in docker-compose.yml
   - Makes logs and management easier

### Production

1. **Multi-stage builds**
   - Reduces final image size
   - Separates build and runtime dependencies

2. **Use specific image tags**
   - Don't use `:latest` in production
   - Use semantic versioning (e.g., `v1.2.3`)

3. **Set resource limits**
   - Prevent containers from consuming all resources
   - Use `deploy.resources.limits` in docker-compose

4. **Run as non-root user**
   - Improves security
   - Already configured in Dockerfiles

5. **Health checks**
   - Define HEALTHCHECK in Dockerfile
   - Docker can automatically restart unhealthy containers

6. **Use secrets management**
   - Don't hardcode secrets in images
   - Use environment variables or Docker secrets

7. **Regular image updates**
   - Update base images regularly
   - Scan for vulnerabilities

### Security

1. **Scan images for vulnerabilities**
   ```bash
   docker scan qa-portal-backend:latest
   ```

2. **Use official base images**
   - python:3.11-slim, node:20-alpine, postgres:14-alpine
   - Regularly updated and secure

3. **Minimize layers**
   - Combine RUN commands
   - Reduces attack surface

4. **Don't store secrets in images**
   - Use environment variables
   - Use Docker secrets in Swarm mode

5. **Keep images small**
   - Use slim/alpine variants
   - Remove unnecessary files
   - Use multi-stage builds

### Monitoring

1. **Check container health**
   ```bash
   docker ps
   docker stats
   ```

2. **Monitor logs**
   ```bash
   docker-compose logs -f
   ```

3. **Set up alerts**
   - Use monitoring stack (Prometheus + Grafana)
   - Get notified of issues

4. **Regular backups**
   ```bash
   ./scripts/backup_db.sh
   ```

## Advanced Topics

### Docker Compose Profiles

```bash
# Start with monitoring profile
docker-compose --profile monitoring up -d

# Start without optional services
docker-compose up -d
```

### Docker Compose Override

Create `docker-compose.override.yml` for local customizations:

```yaml
version: '3.8'

services:
  backend:
    environment:
      - DEBUG=true
    ports:
      - "5678:5678"  # Debugger port
```

### Build Arguments

```dockerfile
# Dockerfile
ARG PYTHON_VERSION=3.11
FROM python:${PYTHON_VERSION}-slim
```

```bash
# Build with argument
docker build --build-arg PYTHON_VERSION=3.12 -t backend .
```

### Docker Secrets (Swarm)

```bash
# Create secret
echo "my-secret-password" | docker secret create db_password -

# Use in service
docker service create --name db \
  --secret db_password \
  postgres:14-alpine
```

## Resources

- [Docker Documentation](https://docs.docker.com/)
- [Docker Compose Documentation](https://docs.docker.com/compose/)
- [Docker Best Practices](https://docs.docker.com/develop/dev-best-practices/)
- [Dockerfile Reference](https://docs.docker.com/engine/reference/builder/)

## Support

For Docker-related issues:
- Check container logs: `docker-compose logs -f`
- Review this guide
- Contact: support@evoketech.com
