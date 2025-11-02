#!/bin/bash
# Restore PostgreSQL database for QA Team Portal
# This script restores database from a backup file

set -e

echo "=========================================="
echo "QA Team Portal - Database Restore"
echo "=========================================="
echo ""

# Check if backup file is provided
if [ -z "$1" ]; then
    echo "Usage: $0 <backup_file.sql.gz>"
    echo ""
    echo "Available backups:"
    ls -lh ./backups/backup_*.sql.gz 2>/dev/null || echo "No backups found"
    exit 1
fi

BACKUP_FILE=$1

# Check if backup file exists
if [ ! -f "$BACKUP_FILE" ]; then
    echo "Error: Backup file '$BACKUP_FILE' not found"
    exit 1
fi

# Load environment variables
if [ -f .env ]; then
    export $(cat .env | grep -v '^#' | xargs)
fi

# Configuration
DB_CONTAINER="${DB_CONTAINER:-qa-portal-db}"
DB_NAME="${POSTGRES_DB:-qa_portal}"
DB_USER="${POSTGRES_USER:-postgres}"

echo "Database: $DB_NAME"
echo "Container: $DB_CONTAINER"
echo "Backup file: $BACKUP_FILE"
echo ""

# Check if database container is running
if ! docker ps | grep -q "$DB_CONTAINER"; then
    echo "Error: Database container '$DB_CONTAINER' is not running"
    echo "Start it with: docker-compose up -d db"
    exit 1
fi

# Warning
echo "=========================================="
echo "WARNING: This will overwrite the current database!"
echo "=========================================="
echo ""
read -p "Are you sure you want to restore from $BACKUP_FILE? (yes/no): " CONFIRM

if [ "$CONFIRM" != "yes" ]; then
    echo "Restore cancelled."
    exit 0
fi

# Create a backup of current database before restore
echo ""
echo "Creating backup of current database before restore..."
CURRENT_BACKUP="./backups/backup_before_restore_$(date +%Y%m%d_%H%M%S).sql.gz"
docker exec -t "$DB_CONTAINER" pg_dump -U "$DB_USER" "$DB_NAME" | gzip > "$CURRENT_BACKUP"
echo "Current database backed up to: $CURRENT_BACKUP"

# Stop backend if running (to close connections)
if docker ps | grep -q "qa-portal-backend"; then
    echo ""
    echo "Stopping backend container..."
    docker stop qa-portal-backend
    RESTART_BACKEND=true
fi

echo ""
echo "Restoring database from $BACKUP_FILE..."

# Drop existing connections
docker exec -t "$DB_CONTAINER" psql -U "$DB_USER" -c "SELECT pg_terminate_backend(pid) FROM pg_stat_activity WHERE datname = '$DB_NAME' AND pid <> pg_backend_pid();"

# Drop and recreate database
echo "Dropping database '$DB_NAME'..."
docker exec -t "$DB_CONTAINER" psql -U "$DB_USER" -c "DROP DATABASE IF EXISTS $DB_NAME;"

echo "Creating database '$DB_NAME'..."
docker exec -t "$DB_CONTAINER" psql -U "$DB_USER" -c "CREATE DATABASE $DB_NAME;"

# Restore from backup
echo "Restoring data..."
gunzip -c "$BACKUP_FILE" | docker exec -i "$DB_CONTAINER" psql -U "$DB_USER" "$DB_NAME"

if [ $? -eq 0 ]; then
    echo ""
    echo "=========================================="
    echo "Database restore completed successfully!"
    echo "=========================================="

    # Restart backend if it was running
    if [ "$RESTART_BACKEND" = true ]; then
        echo ""
        echo "Starting backend container..."
        docker start qa-portal-backend
    fi

else
    echo ""
    echo "=========================================="
    echo "Database restore failed!"
    echo "=========================================="
    echo ""
    echo "Attempting to restore from backup created before restore..."
    gunzip -c "$CURRENT_BACKUP" | docker exec -i "$DB_CONTAINER" psql -U "$DB_USER" "$DB_NAME"
    exit 1
fi
