---
name: backup
description: Manage database backups and recovery. Create, restore, schedule, and verify backups. Auto-invokes devops-engineer agent.
---

You help manage database backups and disaster recovery for the QA Team Portal.

## Usage

```bash
/backup <action> [options]
```

## Actions

### `create [environment]`
Create a database backup

**Example:**
```bash
/backup create
/backup create production
/backup create staging
/backup create --compress
```

**What it does:**
- Creates PostgreSQL dump
- Compresses with gzip
- Names with timestamp (backup_YYYYMMDD_HHMMSS.sql.gz)
- Stores in `/backups` directory
- Logs backup creation
- Verifies backup integrity

---

### `restore <backup-file>`
Restore database from backup

**Example:**
```bash
/backup restore backup_20251101_143000.sql.gz
/backup restore latest
/backup restore backup_20251101_143000.sql.gz --verify
```

**What it does:**
- Warns about data loss
- Confirms restoration
- Drops current database
- Creates fresh database
- Restores from backup file
- Runs migrations if needed
- Verifies restoration

---

### `schedule <frequency>`
Configure automated backups

**Example:**
```bash
/backup schedule daily
/backup schedule hourly
/backup schedule weekly
/backup schedule "0 2 * * *"  # Custom cron
```

**What it does:**
- Creates backup script
- Configures cron job
- Sets up log rotation
- Configures retention policy
- Tests scheduled backup

---

### `list [options]`
List available backups

**Example:**
```bash
/backup list
/backup list --size
/backup list --last-7-days
/backup list --production
```

**What it does:**
- Lists all backup files
- Shows file sizes
- Shows creation dates
- Sorts by date (newest first)
- Highlights corrupted backups

---

### `verify <backup-file>`
Verify backup file integrity

**Example:**
```bash
/backup verify backup_20251101_143000.sql.gz
/backup verify latest
/backup verify --all
```

**What it does:**
- Checks file exists
- Verifies gzip compression
- Checks file size > 0
- Tests decompression
- Validates SQL syntax (optional)
- Reports verification status

---

### `clean [options]`
Clean up old backups

**Example:**
```bash
/backup clean
/backup clean --older-than 30d
/backup clean --keep-last 10
/backup clean --dry-run
```

**What it does:**
- Lists backups to delete
- Applies retention policy (default: 30 days)
- Confirms deletion
- Removes old backups
- Logs cleanup activity

---

### `upload [destination]`
Upload backup to cloud storage

**Example:**
```bash
/backup upload s3
/backup upload backup_20251101.sql.gz s3://my-bucket/backups/
/backup upload latest google-drive
```

**What it does:**
- Compresses backup
- Uploads to cloud (S3, Google Drive, etc.)
- Verifies upload
- Logs upload activity
- Returns cloud URL

---

## Common Workflows

### 1. Manual Backup Before Major Changes
```bash
# Create backup
/backup create production

# Verify it worked
/backup verify latest

# List to confirm
/backup list
```

### 2. Set Up Automated Backups
```bash
# Schedule daily backups at 2 AM
/backup schedule daily

# Verify cron job created
crontab -l

# Test backup script
/backup create --test
```

### 3. Restore from Backup
```bash
# List available backups
/backup list

# Verify backup integrity
/backup verify backup_20251101_143000.sql.gz

# Restore (with confirmation)
/backup restore backup_20251101_143000.sql.gz

# Verify restoration
/monitor health
```

### 4. Cloud Backup Strategy
```bash
# Create local backup
/backup create production

# Upload to cloud
/backup upload latest s3://my-backups/

# Clean old local backups
/backup clean --older-than 7d
```

## What Gets Created

### Backup Scripts

```bash
backend/scripts/
├── backup_database.sh       # Backup script
├── restore_database.sh      # Restore script
└── cleanup_backups.sh       # Cleanup script
```

### Backup Directory Structure

```
backups/
├── backup_20251101_020000.sql.gz   # Daily backup
├── backup_20251101_143000.sql.gz   # Manual backup
├── backup_20251031_020000.sql.gz   # Previous day
└── .backup.log                     # Backup activity log
```

### Cron Configuration

```bash
# Daily backups at 2 AM
0 2 * * * /opt/qa-portal/scripts/backup_database.sh >> /var/log/backup.log 2>&1

# Weekly cleanup (keep 30 days)
0 3 * * 0 /opt/qa-portal/scripts/cleanup_backups.sh >> /var/log/backup.log 2>&1
```

## Backup Script Example

```bash
#!/bin/bash
# scripts/backup_database.sh

set -e

DATE=$(date +%Y%m%d_%H%M%S)
BACKUP_DIR="/backups"
DB_CONTAINER="qa-portal-db-1"
DB_NAME="qa_portal"

echo "Creating backup: backup_$DATE.sql.gz"

# Create backup
docker exec -t $DB_CONTAINER pg_dump -U postgres $DB_NAME | \
  gzip > "$BACKUP_DIR/backup_$DATE.sql.gz"

# Verify backup
if [ $? -eq 0 ]; then
    echo "✅ Backup created successfully"

    # Log backup
    echo "$(date) - Backup created: backup_$DATE.sql.gz" >> $BACKUP_DIR/.backup.log
else
    echo "❌ Backup failed!"
    exit 1
fi
```

## Restore Script Example

```bash
#!/bin/bash
# scripts/restore_database.sh

set -e

if [ -z "$1" ]; then
    echo "Usage: $0 <backup_file.sql.gz>"
    exit 1
fi

BACKUP_FILE=$1
DB_CONTAINER="qa-portal-db-1"
DB_NAME="qa_portal"

echo "⚠️  WARNING: This will DELETE all current data!"
read -p "Type 'YES' to confirm: " confirm

if [ "$confirm" != "YES" ]; then
    echo "❌ Restore cancelled"
    exit 0
fi

echo "Restoring from $BACKUP_FILE..."

# Drop and recreate database
docker exec -t $DB_CONTAINER psql -U postgres -c "DROP DATABASE IF EXISTS $DB_NAME;"
docker exec -t $DB_CONTAINER psql -U postgres -c "CREATE DATABASE $DB_NAME;"

# Restore from backup
gunzip -c $BACKUP_FILE | docker exec -i $DB_CONTAINER psql -U postgres $DB_NAME

echo "✅ Database restored successfully!"
```

## Backup Best Practices

### Retention Policy
- **Development**: 7 days
- **Staging**: 30 days
- **Production**: 90 days (local) + indefinite (cloud)

### Backup Frequency
- **Development**: Daily
- **Staging**: Daily
- **Production**: Every 6 hours + before deployments

### Verification
- Verify backups after creation
- Test restoration monthly
- Monitor backup sizes for anomalies

### Storage
- Store backups on separate disk/server
- Upload to cloud storage (S3, Google Cloud)
- Encrypt backups in production
- Compress to save space

### Disaster Recovery
- Document restore procedure
- Test full recovery quarterly
- Keep backup credentials secure
- Maintain backup monitoring

## Example Output

### Create Backup
```bash
/backup create production
```

```
Creating production database backup...
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Database: qa_portal
Container: qa-portal-db-1
Timestamp: 2025-11-01 14:30:00

Dumping database...  ✅
Compressing...       ✅
Verifying...         ✅

Backup created: backup_20251101_143000.sql.gz
Size: 2.4 MB
Location: /backups/backup_20251101_143000.sql.gz

✅ Backup completed successfully!
```

### List Backups
```bash
/backup list
```

```
Available Backups
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

backup_20251101_143000.sql.gz    2.4 MB    2 hours ago    ✅
backup_20251101_020000.sql.gz    2.3 MB    14 hours ago   ✅
backup_20251031_020000.sql.gz    2.2 MB    1 day ago      ✅
backup_20251030_020000.sql.gz    2.1 MB    2 days ago     ✅

Total: 4 backups (9.0 MB)
Oldest: 2 days ago
Newest: 2 hours ago
```

### Verify Backup
```bash
/backup verify latest
```

```
Verifying backup: backup_20251101_143000.sql.gz
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

✅ File exists
✅ File size: 2.4 MB (> 0)
✅ Gzip format valid
✅ Decompression test passed
✅ SQL syntax valid

✅ Backup verification successful!
```

### Schedule Backups
```bash
/backup schedule daily
```

```
Configuring Daily Backups
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

✅ Backup script created: /scripts/backup_database.sh
✅ Cron job configured: Daily at 2:00 AM
✅ Log rotation configured
✅ Retention policy: 30 days
✅ Test backup completed

Cron Schedule:
  0 2 * * * /opt/qa-portal/scripts/backup_database.sh

Next Backup: Tomorrow at 2:00 AM

✅ Automated backups configured!
```

## Environment Variables

```bash
# .env
BACKUP_DIR=/backups
BACKUP_RETENTION_DAYS=30
POSTGRES_USER=postgres
POSTGRES_PASSWORD=<password>
POSTGRES_DB=qa_portal

# Cloud backup (optional)
AWS_S3_BUCKET=my-backups
AWS_ACCESS_KEY_ID=<key>
AWS_SECRET_ACCESS_KEY=<secret>
```

## Troubleshooting

**Backup fails:**
- Check database container is running
- Verify database credentials
- Ensure sufficient disk space
- Check file permissions on /backups

**Restore fails:**
- Verify backup file integrity first
- Check database container is running
- Ensure no active connections to database
- Review error logs

**Cron job not running:**
- Verify cron service is running
- Check cron job syntax: `crontab -l`
- Review cron logs: `/var/log/cron.log`
- Ensure script has execute permissions

## Tips

- Always verify backups after creation
- Test restore procedure before you need it
- Keep multiple backup copies (3-2-1 rule)
- Monitor backup size for anomalies
- Document your restore procedure
- Automate cloud uploads for production
- Set up alerts for backup failures

## Related Commands

- `/deploy` - Deployment with backup
- `/db` - Database operations
- `/monitor` - Monitor backup health

## Agent Invoked

**devops-engineer** agent - Full backup/restore expertise, cron setup, cloud storage integration
