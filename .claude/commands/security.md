---
description: Run security audits, fix vulnerabilities, or apply security best practices
argument-hint: <action> [target] [options]
allowed-tools: Read, Grep, Glob, Bash
---

Perform security audits, scans, and fixes.

**Actions:** audit | scan | fix | checklist | deps

**Usage:**
- `/security audit` - Full security audit (OWASP Top 10)
- `/security scan auth` - Scan specific feature
- `/security fix` - Fix identified vulnerabilities
- `/security checklist` - Review SECURITY_CHECKLIST.md
- `/security deps` - Check dependency vulnerabilities

**Arguments:** $ARGUMENTS

Based on the action:

1. **audit** - Complete security review:
   - Authentication/authorization checks
   - Input validation review
   - SQL injection testing
   - XSS prevention verification
   - CSRF protection check
   - File upload security
   - API security (rate limiting, CORS)
   - Review against SECURITY_CHECKLIST.md
   - Generate detailed report with severity levels

2. **scan** - Targeted security scan:
   - Scan specific feature or file
   - Test for common vulnerabilities
   - Check against OWASP Top 10
   - Test with attack patterns
   - Report findings with remediation

3. **fix** - Remediate vulnerabilities:
   - Review identified issues
   - Apply security patches
   - Update code to follow best practices
   - Add input validation
   - Fix authentication issues
   - Re-scan to verify fixes

4. **checklist** - Review compliance:
   - Go through SECURITY_CHECKLIST.md
   - Mark completed items
   - Report uncompleted items
   - Suggest priorities
   - Generate compliance report

5. **deps** - Dependency security:
   - Backend: `cd backend && uv run pip-audit`
   - Frontend: `cd frontend && npm audit`
   - Report vulnerable packages
   - Suggest updates
   - Check for CVEs

**Test commands:**
```bash
# SQL injection test
curl -X POST /api/v1/auth/login -d '{"email":"admin'\'' OR 1=1--"}'

# XSS test
curl -X POST /api/v1/updates -d '{"title":"<script>alert(1)</script>"}'

# Rate limiting test
for i in {1..20}; do curl /api/v1/auth/login; done
```

Read SECURITY_CHECKLIST.md for complete requirements.

Report findings with:
- [CRITICAL], [HIGH], [MEDIUM], [LOW] severity
- Location (file:line)
- Description
- Impact
- Remediation steps
