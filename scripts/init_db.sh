#!/bin/bash
# Initialize database for QA Team Portal
# This script creates the database and runs migrations

set -e

echo "=========================================="
echo "QA Team Portal - Database Initialization"
echo "=========================================="
echo ""

# Load environment variables
if [ -f .env ]; then
    echo "Loading environment variables from .env"
    export $(cat .env | grep -v '^#' | xargs)
else
    echo "Warning: .env file not found"
fi

# Default values
DB_CONTAINER="${DB_CONTAINER:-qa-portal-db}"
DB_NAME="${POSTGRES_DB:-qa_portal}"
DB_USER="${POSTGRES_USER:-postgres}"

echo "Database: $DB_NAME"
echo "User: $DB_USER"
echo "Container: $DB_CONTAINER"
echo ""

# Check if database container is running
if ! docker ps | grep -q "$DB_CONTAINER"; then
    echo "Error: Database container '$DB_CONTAINER' is not running"
    echo "Start it with: docker-compose up -d db"
    exit 1
fi

# Wait for database to be ready
echo "Waiting for database to be ready..."
until docker exec "$DB_CONTAINER" pg_isready -U "$DB_USER" > /dev/null 2>&1; do
    echo -n "."
    sleep 1
done
echo ""
echo "Database is ready!"
echo ""

# Check if database exists
DB_EXISTS=$(docker exec "$DB_CONTAINER" psql -U "$DB_USER" -tAc "SELECT 1 FROM pg_database WHERE datname='$DB_NAME'")

if [ "$DB_EXISTS" = "1" ]; then
    echo "Database '$DB_NAME' already exists"
    read -p "Do you want to drop and recreate it? (yes/no): " RECREATE

    if [ "$RECREATE" = "yes" ]; then
        echo "Dropping database '$DB_NAME'..."
        docker exec "$DB_CONTAINER" psql -U "$DB_USER" -c "DROP DATABASE $DB_NAME;"
        echo "Creating database '$DB_NAME'..."
        docker exec "$DB_CONTAINER" psql -U "$DB_USER" -c "CREATE DATABASE $DB_NAME;"
    fi
else
    echo "Creating database '$DB_NAME'..."
    docker exec "$DB_CONTAINER" psql -U "$DB_USER" -c "CREATE DATABASE $DB_NAME;"
fi

echo ""
echo "Running database migrations..."

# Run Alembic migrations
if [ -d "backend" ]; then
    cd backend
fi

if docker ps | grep -q "qa-portal-backend"; then
    echo "Running migrations in backend container..."
    docker exec qa-portal-backend alembic upgrade head
else
    echo "Running migrations locally..."
    if command -v uv &> /dev/null; then
        uv run alembic upgrade head
    else
        alembic upgrade head
    fi
fi

echo ""
echo "=========================================="
echo "Database initialization completed!"
echo "=========================================="
echo ""
echo "Next steps:"
echo "1. Create admin user: ./scripts/create_admin.py"
echo "2. Start the application: docker-compose up -d"
