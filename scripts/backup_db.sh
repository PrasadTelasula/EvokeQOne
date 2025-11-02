#!/bin/bash
# Backup PostgreSQL database for QA Team Portal
# This script creates a compressed backup with timestamp

set -e

echo "=========================================="
echo "QA Team Portal - Database Backup"
echo "=========================================="
echo ""

# Load environment variables
if [ -f .env ]; then
    export $(cat .env | grep -v '^#' | xargs)
fi

# Configuration
DATE=$(date +%Y%m%d_%H%M%S)
BACKUP_DIR="${BACKUP_DIR:-./backups}"
DB_CONTAINER="${DB_CONTAINER:-qa-portal-db}"
DB_NAME="${POSTGRES_DB:-qa_portal}"
DB_USER="${POSTGRES_USER:-postgres}"
RETENTION_DAYS="${BACKUP_RETENTION_DAYS:-30}"

BACKUP_FILE="$BACKUP_DIR/backup_${DB_NAME}_$DATE.sql.gz"

echo "Database: $DB_NAME"
echo "Container: $DB_CONTAINER"
echo "Backup file: $BACKUP_FILE"
echo "Retention: $RETENTION_DAYS days"
echo ""

# Create backup directory if it doesn't exist
mkdir -p "$BACKUP_DIR"

# Check if database container is running
if ! docker ps | grep -q "$DB_CONTAINER"; then
    echo "Error: Database container '$DB_CONTAINER' is not running"
    exit 1
fi

# Perform backup
echo "Starting backup..."
docker exec -t "$DB_CONTAINER" pg_dump -U "$DB_USER" "$DB_NAME" | gzip > "$BACKUP_FILE"

# Check if backup was successful
if [ $? -eq 0 ] && [ -f "$BACKUP_FILE" ]; then
    BACKUP_SIZE=$(du -h "$BACKUP_FILE" | cut -f1)
    echo ""
    echo "=========================================="
    echo "Backup successful!"
    echo "=========================================="
    echo "File: $BACKUP_FILE"
    echo "Size: $BACKUP_SIZE"
    echo ""

    # Remove old backups
    echo "Cleaning up old backups (older than $RETENTION_DAYS days)..."
    find "$BACKUP_DIR" -name "backup_${DB_NAME}_*.sql.gz" -mtime +$RETENTION_DAYS -delete

    OLD_COUNT=$(find "$BACKUP_DIR" -name "backup_${DB_NAME}_*.sql.gz" -mtime +$RETENTION_DAYS | wc -l)
    if [ "$OLD_COUNT" -gt 0 ]; then
        echo "Removed $OLD_COUNT old backup(s)"
    else
        echo "No old backups to remove"
    fi

    # List recent backups
    echo ""
    echo "Recent backups:"
    ls -lh "$BACKUP_DIR"/backup_${DB_NAME}_*.sql.gz | tail -5

else
    echo ""
    echo "=========================================="
    echo "Backup failed!"
    echo "=========================================="
    exit 1
fi

echo ""
echo "=========================================="
echo "Backup completed successfully!"
echo "=========================================="
