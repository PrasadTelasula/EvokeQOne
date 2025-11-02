---
name: perf
description: Analyze and optimize application performance. Run Lighthouse audits, bundle analysis, load tests, and identify bottlenecks. Auto-invokes performance-optimizer agent.
---

You help analyze and optimize performance for the QA Team Portal.

## Usage

```bash
/perf <action> [options]
```

## Actions

### `analyze [target]`
Analyze performance and identify bottlenecks

**Example:**
```bash
/perf analyze frontend
/perf analyze backend
/perf analyze api
/perf analyze database
```

**What it does:**
- Frontend: Bundle size, render time, Web Vitals
- Backend: API response times, slow queries
- Database: Query performance, missing indexes
- Identifies top bottlenecks and suggests fixes

---

### `lighthouse [url]`
Run Lighthouse performance audit

**Example:**
```bash
/perf lighthouse
/perf lighthouse http://localhost:5173
/perf lighthouse --mobile
/perf lighthouse --desktop
```

**What it does:**
- Runs Lighthouse audit
- Checks Performance, Accessibility, Best Practices, SEO
- Generates detailed report
- Highlights issues and improvements
- Scores must be > 90 for all categories

---

### `bundle [options]`
Analyze frontend bundle size

**Example:**
```bash
/perf bundle
/perf bundle --visualize
/perf bundle --analyze
```

**What it does:**
- Analyzes Vite bundle
- Shows bundle size breakdown
- Identifies large dependencies
- Visualizes bundle composition
- Suggests code splitting opportunities

---

### `optimize [target]`
Apply performance optimizations

**Example:**
```bash
/perf optimize images
/perf optimize css
/perf optimize javascript
/perf optimize database
/perf optimize all
```

**What it does:**
- **Images**: Convert to WebP, compress, lazy load
- **CSS**: Minify, remove unused, inline critical
- **JavaScript**: Minify, tree shake, code split
- **Database**: Add indexes, optimize queries
- **All**: Applies all optimizations

---

### `load-test [options]`
Run load testing

**Example:**
```bash
/perf load-test
/perf load-test --users 100
/perf load-test --duration 60s
/perf load-test --endpoint /api/v1/team-members
```

**What it does:**
- Simulates concurrent users (default: 50)
- Tests API endpoints under load
- Measures response times (p50, p95, p99)
- Identifies breaking points
- Generates load test report

---

### `profile [target]`
Profile code execution

**Example:**
```bash
/perf profile backend
/perf profile frontend
/perf profile component TeamCard
```

**What it does:**
- Backend: Python cProfile analysis
- Frontend: React DevTools profiler
- Identifies slow functions
- Shows execution time breakdown
- Suggests optimization opportunities

---

### `cache [action]`
Configure caching strategies

**Example:**
```bash
/perf cache setup
/perf cache analyze
/perf cache clear
```

**What it does:**
- Sets up Redis caching
- Configures HTTP caching headers
- Implements service worker caching
- Analyzes cache hit rates
- Clears cache when needed

---

### `report`
Generate comprehensive performance report

**Example:**
```bash
/perf report
/perf report --detailed
/perf report --export pdf
```

**What it does:**
- Runs all performance tests
- Collects metrics from all sources
- Generates detailed report
- Compares against targets
- Exports in multiple formats

---

## Common Workflows

### 1. Initial Performance Audit
```bash
# Analyze everything
/perf analyze frontend
/perf analyze backend

# Run Lighthouse
/perf lighthouse

# Check bundle size
/perf bundle

# Generate report
/perf report
```

### 2. Optimize Application
```bash
# Identify issues
/perf analyze all

# Apply optimizations
/perf optimize images
/perf optimize javascript
/perf optimize database

# Verify improvements
/perf lighthouse
```

### 3. Load Testing
```bash
# Run load test
/perf load-test --users 100 --duration 60s

# Analyze results
/perf analyze backend

# Optimize if needed
/perf optimize database
```

### 4. Debug Slow Page
```bash
# Profile the page
/perf profile frontend

# Analyze bundle
/perf bundle --visualize

# Check Lighthouse
/perf lighthouse

# Apply fixes
/perf optimize all
```

## Performance Targets

From PROJECT_PLAN.md:

### Page Load Time
- **Target:** < 3 seconds
- **Current:** Check with `/perf lighthouse`
- **Optimize:** `/perf optimize all`

### API Response Time
- **Target:** < 200ms
- **Current:** Check with `/perf analyze backend`
- **Optimize:** `/perf optimize database`

### Lighthouse Score
- **Target:** > 90 (all categories)
- **Current:** Check with `/perf lighthouse`
- **Optimize:** `/perf optimize all`

### Bundle Size
- **Target:** < 500 KB (gzipped)
- **Current:** Check with `/perf bundle`
- **Optimize:** `/perf optimize javascript`

## What Gets Created

### Performance Scripts

```
backend/scripts/
├── profile_api.py              # API profiling
├── analyze_queries.sql         # Query analysis
└── load_test.py               # Load testing

frontend/scripts/
├── analyze-bundle.js          # Bundle analyzer
└── lighthouse.js              # Lighthouse runner
```

### Configuration Files

```
frontend/
├── vite.config.ts             # Build optimization
└── .lighthouserc.js          # Lighthouse CI config

backend/
└── locustfile.py             # Load test scenarios
```

### Reports

```
reports/
├── lighthouse-report.html     # Lighthouse results
├── bundle-stats.html         # Bundle visualization
├── load-test-report.html     # Load test results
└── performance-report.pdf    # Comprehensive report
```

## Example Output

### Lighthouse Audit
```bash
/perf lighthouse
```

```
Running Lighthouse Audit...
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

URL: http://localhost:5173
Device: Desktop

Scores:
  Performance:      92  ✅
  Accessibility:    95  ✅
  Best Practices:   100 ✅
  SEO:             91  ✅

Metrics:
  First Contentful Paint:  0.8s  ✅
  Largest Contentful Paint: 1.2s  ✅
  Total Blocking Time:     50ms  ✅
  Cumulative Layout Shift: 0.02  ✅
  Speed Index:            1.5s  ✅

Opportunities:
  🔹 Serve images in next-gen formats (Save 145 KB)
  🔹 Remove unused JavaScript (Save 78 KB)

Report saved: reports/lighthouse-report.html

✅ All scores above 90!
```

### Bundle Analysis
```bash
/perf bundle
```

```
Bundle Analysis
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Total Bundle Size: 487 KB (gzipped)  ✅

Breakdown:
  React + React DOM:     142 KB  (29%)
  Tailwind CSS:          89 KB   (18%)
  ShadCN Components:     67 KB   (14%)
  Application Code:      124 KB  (25%)
  Other Dependencies:    65 KB   (14%)

Largest Dependencies:
  1. react-dom          89 KB
  2. @radix-ui          45 KB
  3. axios              34 KB

Recommendations:
  ✅ Bundle size is within target (< 500 KB)
  💡 Consider lazy loading @radix-ui components
  💡 Use dynamic imports for large routes

Visualization: reports/bundle-stats.html
```

### Load Test Results
```bash
/perf load-test --users 100
```

```
Load Test Results
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Configuration:
  Users: 100
  Duration: 60s
  Ramp-up: 10s

Results:
  Total Requests:     45,234
  Failed Requests:    12 (0.03%)  ✅
  Requests/sec:       753

Response Times:
  Average:   145ms  ✅
  Median:    132ms  ✅
  95th %ile: 278ms  ⚠️
  99th %ile: 456ms  ❌

Slowest Endpoints:
  1. POST /api/v1/tools         324ms avg
  2. GET  /api/v1/team-members  198ms avg
  3. POST /api/v1/auth/login    187ms avg

Recommendations:
  ⚠️ P95 response time exceeds 200ms target
  💡 Add database indexes for tools table
  💡 Implement caching for team-members

Detailed report: reports/load-test-report.html
```

### Performance Analysis
```bash
/perf analyze backend
```

```
Backend Performance Analysis
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

API Response Times (Last 24h):
  Average: 145ms  ✅
  P95:     280ms  ⚠️
  P99:     450ms  ❌

Slow Endpoints (> 200ms):
  1. /api/v1/tools              15 requests  324ms avg
  2. /api/v1/team-members       8 requests   198ms avg

Database Queries:
  Total Queries:        1,234
  Slow Queries (>50ms): 23
  N+1 Queries Detected: 3

Top Issues:
  ❌ N+1 query in team_members endpoint
     → Use selectinload() to eager load relations

  ⚠️ Missing index on tools.category_id
     → Add index to speed up category filtering

  ⚠️ No query result caching
     → Implement Redis for frequently accessed data

Recommendations:
  1. Fix N+1 queries (impact: -120ms avg)
  2. Add database indexes (impact: -80ms avg)
  3. Implement caching (impact: -60ms avg)

Estimated improvement: 200ms → 110ms
```

## Optimization Strategies

### Frontend Optimization
1. **Code Splitting**: Lazy load routes
2. **Image Optimization**: WebP, compression, lazy loading
3. **CSS Optimization**: Remove unused, inline critical
4. **Bundle Size**: Tree shaking, dynamic imports
5. **Caching**: Service worker, HTTP caching

### Backend Optimization
1. **Database Indexes**: Add for frequently queried columns
2. **Query Optimization**: Fix N+1 queries, use eager loading
3. **Caching**: Redis for frequently accessed data
4. **Connection Pooling**: Optimize database connections
5. **Response Compression**: Gzip/Brotli

### Database Optimization
1. **Indexes**: Add for foreign keys, frequently filtered columns
2. **Query Analysis**: Use EXPLAIN ANALYZE
3. **Pagination**: Limit result sets
4. **Materialized Views**: For complex aggregations
5. **Vacuum**: Regular maintenance

## Performance Monitoring

```bash
# Set up continuous monitoring
/monitor setup production

# Track Web Vitals
/perf lighthouse --ci

# Monitor API performance
/monitor metrics --performance

# Set up alerts
/monitor alerts create slow-api --threshold 200ms
```

## Tips

- Run Lighthouse regularly (daily in CI/CD)
- Monitor bundle size in pull requests
- Load test before production deployments
- Profile before optimizing (measure first!)
- Set performance budgets
- Test on slow networks (3G)
- Test on low-end devices
- Cache aggressively, invalidate carefully

## Related Commands

- `/monitor` - Performance monitoring
- `/test` - Performance testing
- `/deploy` - Deployment with performance checks
- `/ui` - UI optimization

## Agents/Skills Invoked

- **performance-optimizer** agent - Full optimization expertise
- **performance-monitoring** skill - Metrics tracking
- **qa-tester** agent - Load testing scenarios
- **frontend-developer** agent - Frontend optimizations
- **backend-developer** agent - Backend optimizations
