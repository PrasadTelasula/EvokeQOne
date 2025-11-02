#!/bin/bash
# Deploy complete QA Team Portal stack
# This script deploys database, backend, and frontend

set -e

echo "=========================================="
echo "QA Team Portal - Full Stack Deployment"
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

# Confirmation
read -p "This will deploy the entire stack. Continue? (yes/no): " CONFIRM
if [ "$CONFIRM" != "yes" ]; then
    echo "Deployment cancelled."
    exit 0
fi

echo ""
echo "Step 1: Starting database..."
echo "--------------------"
docker-compose -f "$COMPOSE_FILE" up -d db

# Wait for database
echo "Waiting for database to be ready..."
sleep 5

echo ""
echo "Step 2: Running database migrations..."
echo "--------------------"
./scripts/init_db.sh

echo ""
echo "Step 3: Deploying backend..."
echo "--------------------"
./scripts/deploy_backend.sh "$ENVIRONMENT"

echo ""
echo "Step 4: Deploying frontend..."
echo "--------------------"
./scripts/deploy_frontend.sh "$ENVIRONMENT"

echo ""
echo "Step 5: Starting Nginx (if configured)..."
echo "--------------------"
if [ "$ENVIRONMENT" = "production" ]; then
    docker-compose -f "$COMPOSE_FILE" up -d nginx
fi

echo ""
echo "Step 6: Final health check..."
echo "--------------------"
sleep 5
./scripts/health_check.sh

echo ""
echo "=========================================="
echo "Full stack deployment completed!"
echo "=========================================="
echo ""
echo "Access the application:"
if [ "$ENVIRONMENT" = "production" ]; then
    echo "  Frontend: http://localhost"
else
    echo "  Frontend: http://localhost:5173"
fi
echo "  Backend: http://localhost:8000"
echo "  API Docs: http://localhost:8000/api/v1/docs"
echo ""
echo "Useful commands:"
echo "  Check status: ./scripts/health_check.sh"
echo "  View logs: docker-compose -f $COMPOSE_FILE logs -f"
echo "  Stop all: docker-compose -f $COMPOSE_FILE down"
