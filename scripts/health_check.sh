#!/bin/bash
# Health check script for QA Team Portal
# This script checks the health of all services

set -e

echo "=========================================="
echo "QA Team Portal - Health Check"
echo "=========================================="
echo ""

# Configuration
BACKEND_URL="${BACKEND_URL:-http://localhost:8000}"
FRONTEND_URL="${FRONTEND_URL:-http://localhost:5173}"
DB_CONTAINER="${DB_CONTAINER:-qa-portal-db}"

ALL_HEALTHY=true

# Check Database
echo "Checking Database..."
echo "--------------------"
if docker ps | grep -q "$DB_CONTAINER"; then
    if docker exec "$DB_CONTAINER" pg_isready -U postgres >/dev/null 2>&1; then
        echo "✓ Database: HEALTHY"
    else
        echo "✗ Database: UNHEALTHY"
        ALL_HEALTHY=false
    fi
else
    echo "✗ Database: NOT RUNNING"
    ALL_HEALTHY=false
fi

echo ""

# Check Backend
echo "Checking Backend..."
echo "--------------------"
if docker ps | grep -q "qa-portal-backend"; then
    # Check health endpoint
    if curl -f "$BACKEND_URL/api/v1/health" >/dev/null 2>&1; then
        echo "✓ Backend: HEALTHY"
        echo "  URL: $BACKEND_URL"

        # Check database connectivity
        if curl -f "$BACKEND_URL/api/v1/health/db" >/dev/null 2>&1; then
            echo "✓ Backend Database Connection: HEALTHY"
        else
            echo "✗ Backend Database Connection: UNHEALTHY"
            ALL_HEALTHY=false
        fi
    else
        echo "✗ Backend: UNHEALTHY"
        ALL_HEALTHY=false
    fi
else
    echo "✗ Backend: NOT RUNNING"
    ALL_HEALTHY=false
fi

echo ""

# Check Frontend
echo "Checking Frontend..."
echo "--------------------"
if docker ps | grep -q "qa-portal-frontend"; then
    if curl -f "$FRONTEND_URL" >/dev/null 2>&1; then
        echo "✓ Frontend: HEALTHY"
        echo "  URL: $FRONTEND_URL"
    else
        echo "✗ Frontend: UNHEALTHY"
        ALL_HEALTHY=false
    fi
else
    echo "✗ Frontend: NOT RUNNING"
    ALL_HEALTHY=false
fi

echo ""

# Check Nginx (if running)
echo "Checking Nginx..."
echo "--------------------"
if docker ps | grep -q "qa-portal-nginx"; then
    if curl -f "http://localhost:80" >/dev/null 2>&1; then
        echo "✓ Nginx: HEALTHY"
    else
        echo "✗ Nginx: UNHEALTHY"
        ALL_HEALTHY=false
    fi
else
    echo "○ Nginx: NOT RUNNING (optional)"
fi

echo ""

# Container Status
echo "Container Status:"
echo "--------------------"
docker ps --filter "name=qa-portal" --format "table {{.Names}}\t{{.Status}}\t{{.Ports}}"

echo ""

# Resource Usage
echo "Resource Usage:"
echo "--------------------"
docker stats --no-stream --filter "name=qa-portal" --format "table {{.Name}}\t{{.CPUPerc}}\t{{.MemUsage}}\t{{.NetIO}}"

echo ""

# Summary
echo "=========================================="
if [ "$ALL_HEALTHY" = true ]; then
    echo "All services are HEALTHY ✓"
    echo "=========================================="
    exit 0
else
    echo "Some services are UNHEALTHY ✗"
    echo "=========================================="
    echo ""
    echo "Check logs:"
    echo "  docker-compose logs -f"
    exit 1
fi
