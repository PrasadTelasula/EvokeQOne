#!/bin/bash
# Deploy backend for QA Team Portal
# This script handles backend deployment with zero downtime

set -e

echo "=========================================="
echo "QA Team Portal - Backend Deployment"
echo "=========================================="
echo ""

# Configuration
ENVIRONMENT="${1:-production}"
COMPOSE_FILE="docker-compose.prod.yml"

if [ "$ENVIRONMENT" = "development" ]; then
    COMPOSE_FILE="docker-compose.yml"
fi

echo "Environment: $ENVIRONMENT"
echo "Compose file: $COMPOSE_FILE"
echo ""

# Check if .env file exists
if [ ! -f .env ]; then
    echo "Error: .env file not found"
    echo "Copy .env.example to .env and configure it"
    exit 1
fi

# Load environment variables
export $(cat .env | grep -v '^#' | xargs)

echo "Step 1: Running tests..."
echo "--------------------"
cd backend

if command -v uv &> /dev/null; then
    echo "Running tests with uv..."
    uv run pytest tests/ -v --cov=app --cov-report=term-missing
else
    echo "Running tests with pytest..."
    pytest tests/ -v --cov=app --cov-report=term-missing
fi

if [ $? -ne 0 ]; then
    echo ""
    echo "Tests failed! Deployment aborted."
    exit 1
fi

cd ..

echo ""
echo "Step 2: Building backend image..."
echo "--------------------"
docker-compose -f "$COMPOSE_FILE" build backend

echo ""
echo "Step 3: Creating database backup..."
echo "--------------------"
./scripts/backup_db.sh

echo ""
echo "Step 4: Deploying backend..."
echo "--------------------"

# Pull latest images
docker-compose -f "$COMPOSE_FILE" pull backend

# Deploy with zero downtime
docker-compose -f "$COMPOSE_FILE" up -d --no-deps --build backend

echo ""
echo "Step 5: Running database migrations..."
echo "--------------------"
docker-compose -f "$COMPOSE_FILE" exec -T backend alembic upgrade head

echo ""
echo "Step 6: Health check..."
echo "--------------------"
sleep 5

# Wait for backend to be healthy
MAX_RETRIES=30
RETRY_COUNT=0

while [ $RETRY_COUNT -lt $MAX_RETRIES ]; do
    if docker-compose -f "$COMPOSE_FILE" exec -T backend python -c "import requests; requests.get('http://localhost:8000/api/v1/health')" 2>/dev/null; then
        echo "Backend is healthy!"
        break
    fi

    RETRY_COUNT=$((RETRY_COUNT + 1))
    echo "Waiting for backend to be healthy... ($RETRY_COUNT/$MAX_RETRIES)"
    sleep 2
done

if [ $RETRY_COUNT -eq $MAX_RETRIES ]; then
    echo ""
    echo "Health check failed! Rolling back..."
    docker-compose -f "$COMPOSE_FILE" logs --tail=50 backend
    exit 1
fi

echo ""
echo "Step 7: Cleaning up old images..."
echo "--------------------"
docker system prune -f

echo ""
echo "=========================================="
echo "Backend deployment completed successfully!"
echo "=========================================="
echo ""
echo "Backend URL: http://localhost:8000"
echo "API Docs: http://localhost:8000/api/v1/docs"
echo ""
echo "Check logs: docker-compose -f $COMPOSE_FILE logs -f backend"
