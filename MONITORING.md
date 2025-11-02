# QA Team Portal - Monitoring and Logging Guide

Complete guide for monitoring, logging, and observability.

## Table of Contents

- [Overview](#overview)
- [Application Logging](#application-logging)
- [Health Checks](#health-checks)
- [Monitoring Stack](#monitoring-stack)
- [Metrics Collection](#metrics-collection)
- [Log Aggregation](#log-aggregation)
- [Alerting](#alerting)
- [Performance Monitoring](#performance-monitoring)
- [Error Tracking](#error-tracking)
- [Troubleshooting](#troubleshooting)

## Overview

The QA Team Portal includes comprehensive monitoring and logging capabilities:

- **Application Logs:** Structured logging with rotation
- **Health Checks:** Endpoint-based health monitoring
- **Metrics:** Prometheus-based metrics collection
- **Log Aggregation:** Loki for centralized log management
- **Visualization:** Grafana dashboards
- **Error Tracking:** Sentry integration (optional)

## Application Logging

### Log Configuration

Logging is configured in `backend/app/core/logging.py`:

- **Console Handler:** stdout with INFO level
- **File Handler:** Rotating file handler (10MB, 5 backups)
- **Error Handler:** Daily rotating error logs (30-day retention)

### Log Locations

```
backend/storage/logs/
├── app.log          # All application logs
└── error.log        # Error and critical logs only
```

### Log Levels

- **DEBUG:** Detailed debugging information
- **INFO:** General informational messages
- **WARNING:** Warning messages
- **ERROR:** Error messages
- **CRITICAL:** Critical issues

### Viewing Logs

```bash
# Application logs
tail -f backend/storage/logs/app.log

# Error logs only
tail -f backend/storage/logs/error.log

# Container logs
docker-compose logs -f backend
docker-compose logs -f frontend

# Last 100 lines
docker-compose logs --tail=100 backend

# Follow logs with timestamps
docker-compose logs -f -t backend
```

### Log Format

```
2025-11-01 10:30:45 - app.api.v1.endpoints.auth - INFO - login:45 - User admin@evoketech.com logged in successfully
```

Format: `timestamp - logger_name - level - function:line - message`

### Searching Logs

```bash
# Search for errors
grep "ERROR" backend/storage/logs/app.log

# Search for specific user activity
grep "admin@evoketech.com" backend/storage/logs/app.log

# Search with context
grep -A 5 -B 5 "ERROR" backend/storage/logs/app.log

# Count error occurrences
grep -c "ERROR" backend/storage/logs/app.log
```

## Health Checks

### Health Check Endpoints

#### Basic Health Check

```bash
curl http://localhost:8000/api/v1/health
```

Response:
```json
{
  "status": "healthy",
  "service": "qa-portal-api"
}
```

#### Database Health Check

```bash
curl http://localhost:8000/api/v1/health/db
```

Response:
```json
{
  "status": "healthy",
  "database": "connected"
}
```

#### Readiness Check

```bash
curl http://localhost:8000/api/v1/health/ready
```

Used by load balancers to determine if service is ready to receive traffic.

### Automated Health Checks

```bash
# Run comprehensive health check
./scripts/health_check.sh
```

This script checks:
- Database connectivity
- Backend health
- Frontend availability
- Nginx status (if running)
- Container status
- Resource usage

### Docker Health Checks

Health checks are defined in Dockerfiles:

**Backend:**
```dockerfile
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD python -c "import requests; requests.get('http://localhost:8000/api/v1/health')" || exit 1
```

**Frontend:**
```dockerfile
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
    CMD wget --quiet --tries=1 --spider http://localhost:80/ || exit 1
```

View health status:
```bash
docker ps
# Look for "health: starting" or "healthy" status
```

## Monitoring Stack

### Starting Monitoring Services

```bash
# Create network (if not exists)
docker network create qa-portal-network

# Start monitoring stack
docker-compose -f docker-compose.monitoring.yml up -d

# Check status
docker-compose -f docker-compose.monitoring.yml ps
```

### Accessing Dashboards

- **Grafana:** http://localhost:3000
  - Username: `admin`
  - Password: `admin` (change on first login)

- **Prometheus:** http://localhost:9090

- **Loki:** http://localhost:3100 (API only)

### Monitoring Services

1. **Prometheus** - Metrics collection and storage
2. **Grafana** - Visualization and dashboards
3. **Loki** - Log aggregation
4. **Promtail** - Log shipping
5. **Node Exporter** - System metrics
6. **PostgreSQL Exporter** - Database metrics

## Metrics Collection

### Prometheus Metrics

#### Application Metrics

Custom metrics exposed at `/api/v1/metrics`:

```python
# Request counter
http_requests_total{method="GET", path="/api/v1/users", status="200"}

# Request duration histogram
http_request_duration_seconds{method="POST", path="/api/v1/auth/login"}

# Active connections
active_connections{service="backend"}
```

#### Database Metrics

Collected by PostgreSQL Exporter:

- `pg_stat_database_numbackends` - Active connections
- `pg_database_size_bytes` - Database size
- `pg_stat_database_xact_commit` - Transaction commits
- `pg_stat_database_xact_rollback` - Transaction rollbacks

#### System Metrics

Collected by Node Exporter:

- `node_cpu_seconds_total` - CPU usage
- `node_memory_MemAvailable_bytes` - Available memory
- `node_filesystem_avail_bytes` - Available disk space
- `node_network_receive_bytes_total` - Network received

### Viewing Metrics

```bash
# Query Prometheus
curl http://localhost:9090/api/v1/query?query=http_requests_total

# View targets
curl http://localhost:9090/api/v1/targets

# Check scrape status
curl http://localhost:9090/api/v1/targets | jq
```

### Grafana Dashboards

Pre-configured dashboards in `monitoring/grafana/dashboards/`:

1. **Overview Dashboard** - Request rate, response time, errors
2. **Database Dashboard** - Connections, queries, size
3. **System Dashboard** - CPU, memory, disk usage

#### Creating Custom Dashboard

1. Open Grafana: http://localhost:3000
2. Click "+" → "Dashboard"
3. Add panel
4. Select Prometheus as data source
5. Enter PromQL query
6. Save dashboard

Example PromQL queries:

```promql
# Request rate (last 5 minutes)
rate(http_requests_total[5m])

# 95th percentile response time
histogram_quantile(0.95, rate(http_request_duration_seconds_bucket[5m]))

# Error rate
rate(http_requests_total{status=~"5.."}[5m])

# Database connections
pg_stat_database_numbackends

# CPU usage
100 - (avg by(instance) (rate(node_cpu_seconds_total{mode="idle"}[5m])) * 100)
```

## Log Aggregation

### Loki Configuration

Logs are shipped to Loki by Promtail and stored for 14 days (configurable).

### Viewing Logs in Grafana

1. Open Grafana: http://localhost:3000
2. Go to "Explore"
3. Select "Loki" data source
4. Use LogQL queries

#### LogQL Examples

```logql
# All application logs
{job="app"}

# Error logs only
{job="app"} |= "ERROR"

# Logs from specific logger
{job="app"} | json | logger="app.api.v1.endpoints.auth"

# Rate of errors (last 5 minutes)
rate({job="app"} |= "ERROR" [5m])

# Count by level
sum by(level) (count_over_time({job="app"}[1h]))
```

### Log Retention

- **Application logs:** 5 rotated files (10MB each)
- **Error logs:** 30 days
- **Loki logs:** 14 days (configurable)

Change retention in `monitoring/loki/loki-config.yml`:

```yaml
table_manager:
  retention_deletes_enabled: true
  retention_period: 336h  # 14 days
```

## Alerting

### Alert Rules

Alert rules are defined in `monitoring/prometheus/rules/alerts.yml`:

1. **Application Alerts:**
   - High error rate (>5% for 5 minutes)
   - Slow response time (p95 >1s for 5 minutes)
   - Service down (>2 minutes)

2. **Database Alerts:**
   - High database connections (>80)
   - High database disk usage (>10GB)

3. **System Alerts:**
   - High CPU usage (>80% for 5 minutes)
   - High memory usage (>80% for 5 minutes)
   - Low disk space (<10%)

### Testing Alerts

```bash
# View active alerts
curl http://localhost:9090/api/v1/alerts

# View alert rules
curl http://localhost:9090/api/v1/rules
```

### Notification Channels

Configure notification channels in Grafana:

1. Go to "Alerting" → "Notification channels"
2. Click "New channel"
3. Select type (Email, Slack, PagerDuty, etc.)
4. Configure settings
5. Test notification

#### Slack Integration

```yaml
# In Grafana notification channel
type: slack
settings:
  url: https://hooks.slack.com/services/YOUR/WEBHOOK/URL
  recipient: "#alerts"
  username: Grafana
```

#### Email Notifications

```yaml
type: email
settings:
  addresses: "admin@evoketech.com;ops@evoketech.com"
  singleEmail: false
```

## Performance Monitoring

### Response Time Monitoring

Track API response times:

```bash
# View response time metrics
curl http://localhost:9090/api/v1/query?query=http_request_duration_seconds

# P50, P95, P99 percentiles
histogram_quantile(0.50, rate(http_request_duration_seconds_bucket[5m]))
histogram_quantile(0.95, rate(http_request_duration_seconds_bucket[5m]))
histogram_quantile(0.99, rate(http_request_duration_seconds_bucket[5m]))
```

### Database Performance

```bash
# Slow queries (>1 second)
SELECT query, calls, total_time, mean_time
FROM pg_stat_statements
WHERE mean_time > 1000
ORDER BY mean_time DESC
LIMIT 10;

# Connection pool stats
SELECT count(*) as connections,
       state,
       wait_event_type,
       wait_event
FROM pg_stat_activity
GROUP BY state, wait_event_type, wait_event;
```

### Frontend Performance

Monitor frontend performance using Lighthouse in CI/CD:

```bash
cd frontend
npx lighthouse http://localhost:5173 --output html --output-path=./lighthouse-report.html
```

Target scores:
- Performance: >90
- Accessibility: >90
- Best Practices: >90
- SEO: >90

## Error Tracking

### Sentry Integration

Configure Sentry for error tracking:

#### Backend

```python
# backend/app/main.py
import sentry_sdk
from sentry_sdk.integrations.fastapi import FastApiIntegration

if settings.SENTRY_DSN:
    sentry_sdk.init(
        dsn=settings.SENTRY_DSN,
        environment=settings.ENVIRONMENT,
        integrations=[FastApiIntegration()],
        traces_sample_rate=0.1,
    )
```

#### Frontend

```typescript
// frontend/src/main.tsx
import * as Sentry from "@sentry/react";

if (import.meta.env.VITE_SENTRY_DSN) {
  Sentry.init({
    dsn: import.meta.env.VITE_SENTRY_DSN,
    environment: import.meta.env.VITE_ENVIRONMENT,
    integrations: [new Sentry.BrowserTracing()],
    tracesSampleRate: 0.1,
  });
}
```

### Error Notification

Errors are automatically captured and sent to Sentry with:
- Stack trace
- Request context
- User information
- Environment details

## Troubleshooting

### Monitoring Stack Issues

#### Prometheus Not Scraping

```bash
# Check Prometheus targets
curl http://localhost:9090/api/v1/targets | jq

# Check Prometheus logs
docker-compose -f docker-compose.monitoring.yml logs prometheus

# Verify target configuration
cat monitoring/prometheus/prometheus.yml
```

#### Grafana Can't Connect to Prometheus

```bash
# Check datasource configuration
docker-compose -f docker-compose.monitoring.yml exec grafana \
  cat /etc/grafana/provisioning/datasources/datasources.yml

# Test connectivity
docker-compose -f docker-compose.monitoring.yml exec grafana \
  curl http://prometheus:9090/api/v1/query?query=up
```

#### Loki Not Receiving Logs

```bash
# Check Promtail logs
docker-compose -f docker-compose.monitoring.yml logs promtail

# Verify log files exist
ls -lh backend/storage/logs/

# Test Loki API
curl http://localhost:3100/ready
```

### High Resource Usage

```bash
# Check container stats
docker stats

# Limit Prometheus retention
# In prometheus.yml:
--storage.tsdb.retention.time=15d

# Limit Loki retention
# In loki-config.yml:
retention_period: 168h  # 7 days
```

### Disk Space Issues

```bash
# Check disk usage
df -h

# Clean old logs
find backend/storage/logs/ -name "*.log.*" -mtime +7 -delete

# Clean Docker volumes
docker system prune -a --volumes
```

## Best Practices

1. **Set up monitoring early** - Don't wait for production
2. **Monitor key metrics** - Focus on what matters (errors, latency, saturation)
3. **Set up alerts** - Get notified before users notice
4. **Regular log reviews** - Check logs for unusual patterns
5. **Document incidents** - Learn from issues
6. **Test monitoring** - Verify alerts work before incidents
7. **Monitor the monitors** - Ensure monitoring stack is healthy
8. **Set realistic thresholds** - Avoid alert fatigue
9. **Use log levels appropriately** - DEBUG for development, INFO for production
10. **Rotate logs regularly** - Prevent disk space issues

## Monitoring Checklist

- [ ] Health check endpoints implemented
- [ ] Logging configured with rotation
- [ ] Monitoring stack deployed
- [ ] Grafana dashboards created
- [ ] Alert rules configured
- [ ] Notification channels set up
- [ ] Error tracking integrated (Sentry)
- [ ] Database monitoring enabled
- [ ] System metrics collected
- [ ] Log aggregation working
- [ ] Backup monitoring in place
- [ ] Documentation updated

## Resources

- [Prometheus Documentation](https://prometheus.io/docs/)
- [Grafana Documentation](https://grafana.com/docs/)
- [Loki Documentation](https://grafana.com/docs/loki/)
- [Sentry Documentation](https://docs.sentry.io/)

## Support

For monitoring issues:
- Check service logs: `docker-compose -f docker-compose.monitoring.yml logs -f`
- Review configuration files in `monitoring/`
- Contact: support@evoketech.com
