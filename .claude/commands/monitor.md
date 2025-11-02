---
name: monitor
description: Monitor application performance, view logs, track metrics, and configure alerts. Auto-invokes devops-engineer and performance-monitoring skill.
---

You help monitor the QA Team Portal application health, performance, and usage.

## Usage

```bash
/monitor <action> [options]
```

## Actions

### `setup [environment]`
Set up monitoring and logging for an environment

**Example:**
```bash
/monitor setup production
/monitor setup staging
/monitor setup development
```

**What it does:**
- Configures logging (rotating file handlers)
- Sets up performance monitoring middleware
- Configures Sentry (optional)
- Creates health check endpoints
- Sets up metrics tracking

---

### `logs [service] [options]`
View and analyze application logs

**Example:**
```bash
/monitor logs backend
/monitor logs backend --errors
/monitor logs backend --today
/monitor logs backend --tail 100
/monitor logs frontend
```

**What it does:**
- Displays recent logs
- Filters by log level (ERROR, WARNING, INFO)
- Filters by date/time range
- Highlights errors and warnings
- Shows slow requests (> 200ms)

---

### `metrics [options]`
View performance metrics and analytics

**Example:**
```bash
/monitor metrics
/monitor metrics --performance
/monitor metrics --usage
/monitor metrics --last-7-days
```

**What it does:**
- Shows API response times (avg, min, max)
- Displays page load times
- Shows active users count
- Lists top pages by views
- Shows tool download statistics

---

### `alerts [action]`
Configure or view alerts

**Example:**
```bash
/monitor alerts
/monitor alerts create slow-api
/monitor alerts create high-error-rate
/monitor alerts list
```

**What it does:**
- Creates alert rules
- Configures thresholds (e.g., response time > 1s)
- Sets up notifications (email, Slack)
- Lists active alerts
- Shows triggered alerts

---

### `health`
Check application health status

**Example:**
```bash
/monitor health
/monitor health --detailed
```

**What it does:**
- Checks API health
- Verifies database connection
- Checks system resources (CPU, memory, disk)
- Tests external services (email, etc.)
- Returns overall health status

---

### `analytics [options]`
View usage analytics and insights

**Example:**
```bash
/monitor analytics
/monitor analytics --page-views
/monitor analytics --user-activity
/monitor analytics --tool-downloads
```

**What it does:**
- Shows page view statistics
- Displays user activity metrics
- Lists most downloaded tools
- Shows user engagement metrics
- Generates usage reports

---

### `dashboard`
Generate monitoring dashboard

**Example:**
```bash
/monitor dashboard
/monitor dashboard --prometheus
/monitor dashboard --grafana
```

**What it does:**
- Creates admin dashboard component
- Shows real-time metrics
- Displays charts and graphs
- Lists recent errors
- Shows system health

---

## Common Workflows

### 1. Production Monitoring Setup
```bash
# Set up monitoring
/monitor setup production

# Verify health
/monitor health --detailed

# Check metrics
/monitor metrics --performance
```

### 2. Debug Performance Issues
```bash
# Check slow requests
/monitor logs backend --errors

# View performance metrics
/monitor metrics --performance

# Analyze bottlenecks
/monitor analytics --page-views
```

### 3. Usage Analytics
```bash
# View overall analytics
/monitor analytics

# Check page views
/monitor analytics --page-views

# See tool downloads
/monitor analytics --tool-downloads
```

### 4. Configure Alerts
```bash
# Create alert for slow API
/monitor alerts create slow-api --threshold 1000ms

# Create alert for error rate
/monitor alerts create high-error-rate --threshold 5%

# List all alerts
/monitor alerts list
```

## What Gets Created

Depending on the action:

- **Setup**: Logging config, middleware, health endpoints
- **Logs**: Log viewer and analysis tools
- **Metrics**: Metrics service and storage
- **Alerts**: Alert rules and notification system
- **Dashboard**: React dashboard component
- **Analytics**: Analytics tracking and reports

## Files Modified/Created

```
backend/
├── app/
│   ├── core/
│   │   └── logging_config.py          # Logging setup
│   ├── middleware/
│   │   └── monitoring_middleware.py   # Performance tracking
│   ├── services/
│   │   ├── metrics_service.py         # Metrics collection
│   │   └── alert_service.py           # Alert management
│   ├── api/v1/endpoints/
│   │   ├── health.py                  # Health checks
│   │   └── metrics.py                 # Metrics API
│   └── models/
│       └── metric.py                  # Metric model
├── logs/
│   ├── app.log                        # Application logs
│   ├── error.log                      # Error logs
│   └── access.log                     # Access logs
└── scripts/
    └── analyze_logs.py                # Log analysis

frontend/
└── src/
    ├── utils/
    │   └── analytics.ts               # Frontend tracking
    ├── pages/admin/
    │   └── MonitoringDashboard.tsx    # Dashboard
    └── components/
        └── MetricsChart.tsx           # Metrics visualization
```

## Monitoring Metrics Tracked

### Performance Metrics
- API response time (avg, p50, p95, p99)
- Page load time
- Database query time
- Cache hit rate

### Usage Metrics
- Page views (by page)
- Active users (daily, weekly, monthly)
- Tool downloads (by tool)
- API endpoint usage

### System Metrics
- CPU usage
- Memory usage
- Disk usage
- Database connections

### Error Metrics
- Error rate (per endpoint)
- Failed login attempts
- 4xx/5xx responses
- Exception counts

## Alert Types

### Performance Alerts
- API response time > 1s
- Page load time > 3s
- Database query time > 500ms

### Error Alerts
- Error rate > 5%
- Failed logins > 5 in 5 minutes
- Database connection failures

### Resource Alerts
- CPU usage > 80%
- Memory usage > 90%
- Disk usage > 85%

### Security Alerts
- Multiple failed login attempts
- Suspicious activity patterns
- Unauthorized access attempts

## Example Output

### Health Check
```bash
/monitor health
```

```json
{
  "status": "healthy",
  "services": {
    "api": "✅ healthy",
    "database": "✅ connected",
    "cache": "✅ available"
  },
  "resources": {
    "cpu": "45%",
    "memory": "62%",
    "disk": "38%"
  },
  "timestamp": "2025-11-01T10:30:00Z"
}
```

### Metrics Summary
```bash
/monitor metrics --performance
```

```
Performance Metrics (Last 24h)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

API Response Time:
  Average: 145ms ✅
  P95: 280ms ✅
  P99: 450ms ⚠️

Page Load Time:
  Average: 1.8s ✅
  P95: 2.5s ✅

Slow Requests (>200ms):
  /api/v1/tools: 15 requests
  /api/v1/team-members: 8 requests

Database Queries:
  Average: 25ms ✅
  Slowest: 180ms

Total Requests: 15,247
Error Rate: 0.2% ✅
```

### Analytics Dashboard
```bash
/monitor analytics
```

```
Usage Analytics (Last 7 Days)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Page Views:
  Total: 3,542
  Top Pages:
    1. /team (1,245 views)
    2. /tools (892 views)
    3. / (687 views)

Active Users:
  Daily: 85
  Weekly: 234
  Monthly: 456

Tool Downloads:
  Total: 428
  Top Tools:
    1. Playwright (145 downloads)
    2. Postman (92 downloads)
    3. JMeter (78 downloads)

Average Session Duration: 4m 32s
Bounce Rate: 28%
```

## Integration with Other Tools

### Sentry (Error Tracking)
```python
# Automatically configured if SENTRY_DSN provided
SENTRY_DSN=https://your-sentry-dsn
```

### Prometheus (Metrics)
```bash
/monitor setup production --prometheus
# Exposes /metrics endpoint for Prometheus scraping
```

### Grafana (Dashboards)
```bash
/monitor dashboard --grafana
# Generates Grafana dashboard JSON
```

## Tips

- Set up monitoring early in development
- Configure alerts for critical metrics
- Review logs daily in production
- Monitor performance trends over time
- Set up automated log cleanup (30-day retention)
- Use health checks in load balancer
- Track business metrics (downloads, usage)

## Related Commands

- `/deploy` - Deployment operations
- `/security audit` - Security monitoring
- `/test` - Test monitoring integration
- `/perf` - Performance optimization

## Agents/Skills Invoked

- **devops-engineer** agent - Infrastructure and logging setup
- **performance-monitoring** skill - Metrics tracking implementation
- **performance-optimizer** agent - Performance analysis
