#!/bin/bash
# Deploy frontend for QA Team Portal
# This script handles frontend deployment

set -e

echo "=========================================="
echo "QA Team Portal - Frontend Deployment"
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

echo "Step 1: Running tests..."
echo "--------------------"
cd frontend

if [ "$ENVIRONMENT" = "production" ]; then
    echo "Running unit tests..."
    npm run test -- --run --coverage

    if [ $? -ne 0 ]; then
        echo ""
        echo "Tests failed! Deployment aborted."
        exit 1
    fi

    echo ""
    echo "Running E2E tests..."
    npm run test:e2e

    if [ $? -ne 0 ]; then
        echo ""
        echo "E2E tests failed! Deployment aborted."
        exit 1
    fi
fi

cd ..

echo ""
echo "Step 2: Building frontend image..."
echo "--------------------"
docker-compose -f "$COMPOSE_FILE" build frontend

echo ""
echo "Step 3: Deploying frontend..."
echo "--------------------"

# Pull latest images
docker-compose -f "$COMPOSE_FILE" pull frontend

# Deploy
docker-compose -f "$COMPOSE_FILE" up -d --no-deps --build frontend

echo ""
echo "Step 4: Health check..."
echo "--------------------"
sleep 3

# Wait for frontend to be healthy
MAX_RETRIES=30
RETRY_COUNT=0

while [ $RETRY_COUNT -lt $MAX_RETRIES ]; do
    if curl -f http://localhost:5173 >/dev/null 2>&1 || curl -f http://localhost:80 >/dev/null 2>&1; then
        echo "Frontend is healthy!"
        break
    fi

    RETRY_COUNT=$((RETRY_COUNT + 1))
    echo "Waiting for frontend to be healthy... ($RETRY_COUNT/$MAX_RETRIES)"
    sleep 2
done

if [ $RETRY_COUNT -eq $MAX_RETRIES ]; then
    echo ""
    echo "Health check failed! Rolling back..."
    docker-compose -f "$COMPOSE_FILE" logs --tail=50 frontend
    exit 1
fi

echo ""
echo "Step 5: Cleaning up old images..."
echo "--------------------"
docker system prune -f

echo ""
echo "=========================================="
echo "Frontend deployment completed successfully!"
echo "=========================================="
echo ""
echo "Frontend URL: http://localhost"
echo ""
echo "Check logs: docker-compose -f $COMPOSE_FILE logs -f frontend"
