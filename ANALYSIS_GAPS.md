# Gap Analysis - Missing Claude Code Features

Based on PROJECT_PLAN.md analysis, here are the missing slash commands, sub-agents, and skills needed to complete the QA Team Portal project.

---

## 📊 Analysis Summary

### ✅ Currently Covered
- **API Development** - `/api` command
- **Database Operations** - `/db` command + database-migration skill
- **UI Development** - `/ui` command
- **Testing** - `/test` command + api-testing & component-testing skills
- **Security** - `/security` command + security-auditor agent
- **Deployment** - `/deploy` command
- **Documentation** - `/docs` command
- **Debugging** - `/fix` command
- **Backend Development** - backend-developer agent
- **Frontend Development** - frontend-developer agent
- **Code Review** - code-reviewer agent

### ❌ Missing or Incomplete

Based on PROJECT_PLAN.md phases and requirements, we're missing:

---

## 🆕 Missing Slash Commands

### 1. `/design` - UI/UX Design Command
**Needed for:** Phase 1 (UI/UX wireframes design)

**Purpose:** Create wireframes, design mockups, and define design system

**Actions needed:**
- `wireframe` - Create wireframes for pages/sections
- `mockup` - Create high-fidelity mockups
- `design-system` - Define colors, typography, components
- `prototype` - Create interactive prototypes

**Example usage:**
```bash
/design wireframe HomePage
/design mockup AdminDashboard
/design design-system
/design prototype login-flow
```

**Why missing:** PROJECT_PLAN.md mentions "UI/UX wireframes design" in Phase 1, but we have no command to support this.

---

### 2. `/monitor` - Monitoring & Analytics Command
**Needed for:** Post-launch monitoring, analytics tracking

**Purpose:** Set up monitoring, logging, and analytics

**Actions needed:**
- `setup` - Configure monitoring tools
- `logs` - View/analyze application logs
- `metrics` - View performance metrics
- `alerts` - Configure alerting rules
- `analytics` - Set up usage analytics

**Example usage:**
```bash
/monitor setup production
/monitor logs backend --errors
/monitor metrics --performance
/monitor alerts failed-logins
/monitor analytics page-views
```

**Why missing:** PROJECT_PLAN.md mentions "Application logging and error tracking" in DevOps section and "Admin Portal Usage", "Tool Downloads", "Page Views" in Success Metrics.

---

### 3. `/backup` - Backup & Recovery Command
**Needed for:** Data protection, disaster recovery

**Purpose:** Manage database backups and recovery

**Actions needed:**
- `create` - Create database backup
- `restore` - Restore from backup
- `schedule` - Configure automated backups
- `list` - List available backups
- `verify` - Verify backup integrity

**Example usage:**
```bash
/backup create production
/backup restore backup-2025-11-01
/backup schedule daily
/backup list
/backup verify latest
```

**Why missing:** PROJECT_PLAN.md mentions "Regular database backups" in security requirements and "Backup strategy, rollback plan" in risk mitigation.

---

### 4. `/perf` - Performance Optimization Command
**Needed for:** Phase 5 (Performance testing) and optimization

**Purpose:** Analyze and optimize performance

**Actions needed:**
- `analyze` - Analyze performance bottlenecks
- `lighthouse` - Run Lighthouse audit
- `bundle` - Analyze bundle size
- `optimize` - Optimize code/assets
- `load-test` - Run load tests

**Example usage:**
```bash
/perf analyze frontend
/perf lighthouse
/perf bundle --frontend
/perf optimize images
/perf load-test --users 100
```

**Why missing:** PROJECT_PLAN.md mentions "Performance testing" in Phase 5, "Page Load Time: <3s", "API Response Time: <200ms", "Lighthouse Score: >90", and "Load Testing: Simulate 100+ concurrent users".

---

### 5. `/cicd` - CI/CD Pipeline Command
**Needed for:** DevOps automation

**Purpose:** Set up and manage CI/CD pipelines

**Actions needed:**
- `init` - Initialize CI/CD configuration
- `test` - Run CI/CD pipeline locally
- `deploy` - Trigger deployment pipeline
- `status` - Check pipeline status
- `logs` - View pipeline logs

**Example usage:**
```bash
/cicd init github-actions
/cicd test
/cicd deploy staging
/cicd status
/cicd logs last-run
```

**Why missing:** PROJECT_PLAN.md mentions "CI/CD: GitHub Actions / Jenkins" in DevOps section.

---

### 6. `/email` - Email Configuration Command
**Needed for:** Password reset, notifications

**Purpose:** Configure and test email functionality

**Actions needed:**
- `setup` - Configure email service
- `test` - Send test email
- `template` - Create email templates
- `queue` - Manage email queue

**Example usage:**
```bash
/email setup smtp
/email test admin@test.com
/email template password-reset
/email queue status
```

**Why missing:** PROJECT_PLAN.md mentions "Email: FastAPI-Mail (for notifications)" and "Password reset flow (email-based)".

---

## 🤖 Missing Sub-Agents

### 1. devops-engineer Agent
**Purpose:** Handle DevOps tasks, infrastructure, deployment

**Expertise:**
- Docker & containerization
- CI/CD pipeline setup (GitHub Actions, Jenkins)
- Server configuration
- Database administration
- Monitoring & logging setup
- Backup & recovery
- SSL/TLS certificate management

**When to invoke:** Deployment, infrastructure setup, DevOps tasks

**Why missing:** PROJECT_PLAN.md has a DevOps Engineer role and Phase 7 involves production deployment, SSL certificate installation, and monitoring setup.

---

### 2. qa-tester Agent
**Purpose:** QA testing specialist for comprehensive testing

**Expertise:**
- Manual testing
- Test plan creation
- Cross-browser testing
- Performance testing
- Load testing
- UAT coordination
- Bug reporting

**When to invoke:** Testing phases, UAT, bug verification

**Why missing:** PROJECT_PLAN.md has "QA/Security Tester" role and Phase 5 involves extensive testing including cross-browser, performance, and accessibility testing.

---

### 3. ui-designer Agent
**Purpose:** UI/UX design and user experience

**Expertise:**
- Wireframe creation
- Mockup design
- Design system definition
- Accessibility design (WCAG 2.1 AA)
- Responsive design
- User flow design
- Prototype creation

**When to invoke:** Design phase, UI improvements, design decisions

**Why missing:** PROJECT_PLAN.md mentions "UI/UX Designer" role in team and Phase 1 involves "UI/UX wireframes design" and detailed design guidelines.

---

### 4. performance-optimizer Agent
**Purpose:** Performance analysis and optimization

**Expertise:**
- Performance profiling
- Bundle size optimization
- Image optimization
- Caching strategies
- Database query optimization
- CDN configuration
- Lazy loading implementation

**When to invoke:** Performance issues, optimization needed

**Why missing:** PROJECT_PLAN.md has strict performance requirements: "Page Load Time: <3s", "API Response Time: <200ms", "Lighthouse Score: >90".

---

## 🎯 Missing Skills

### 1. email-integration Skill
**Trigger keywords:** "email", "notification", "password reset email"

**Capabilities:**
- Configure FastAPI-Mail
- Create email templates
- Send transactional emails
- Test email delivery
- Handle email queue

**Why missing:** PROJECT_PLAN.md requires password reset flow via email and mentions FastAPI-Mail for notifications.

---

### 2. file-upload-handling Skill
**Trigger keywords:** "file upload", "upload validation", "file storage"

**Capabilities:**
- Validate file types (whitelist)
- Check file sizes
- Generate secure filenames (UUID)
- Store files outside web root
- Implement virus scanning
- Handle multiple file uploads

**Why missing:** PROJECT_PLAN.md has detailed file upload security requirements and multiple sections need file uploads (profile photos, resources, tools).

---

### 3. authentication-setup Skill
**Trigger keywords:** "authentication", "JWT", "login", "password hashing"

**Capabilities:**
- Implement JWT authentication
- Set up refresh tokens
- Password hashing with bcrypt
- Account lockout mechanism
- Password reset flow
- Session management

**Why missing:** PROJECT_PLAN.md has extensive authentication requirements including JWT, bcrypt, account lockout, and password reset.

---

### 4. role-based-access Skill
**Trigger keywords:** "RBAC", "authorization", "permissions", "roles"

**Capabilities:**
- Implement role-based access control
- Define user roles (admin, lead, member)
- Create permission middleware
- Check user permissions
- Restrict endpoints by role

**Why missing:** PROJECT_PLAN.md mentions "Role-based access control (RBAC)" and different user roles with different permissions.

---

### 5. audit-logging Skill
**Trigger keywords:** "audit log", "activity log", "tracking"

**Capabilities:**
- Log all CRUD operations
- Capture user ID, timestamp, IP, user agent
- Store old/new values
- Create audit log viewer
- Export audit logs to CSV
- Implement retention policy

**Why missing:** PROJECT_PLAN.md has explicit audit logging requirements with specific fields to capture and 1-year retention policy.

---

### 6. responsive-design Skill
**Trigger keywords:** "responsive", "mobile", "tablet", "breakpoints"

**Capabilities:**
- Implement mobile-first design
- Add responsive breakpoints (sm, md, lg, xl)
- Test on multiple devices
- Optimize for touch interfaces
- Implement responsive images

**Why missing:** PROJECT_PLAN.md emphasizes "Responsive: Mobile, tablet, desktop support" and responsive design verification is a milestone.

---

### 7. accessibility-compliance Skill
**Trigger keywords:** "accessibility", "WCAG", "a11y", "screen reader"

**Capabilities:**
- Implement WCAG 2.1 AA compliance
- Add ARIA labels
- Test keyboard navigation
- Test with screen readers
- Check color contrast
- Generate accessibility report

**Why missing:** PROJECT_PLAN.md requires "WCAG 2.1 AA compliance" and Phase 5 includes accessibility testing.

---

### 8. performance-monitoring Skill
**Trigger keywords:** "performance", "monitoring", "metrics", "slow"

**Capabilities:**
- Set up application monitoring
- Track API response times
- Monitor page load times
- Set up performance alerts
- Generate performance reports
- Identify bottlenecks

**Why missing:** PROJECT_PLAN.md mentions "Application logging and error tracking" in DevOps and has specific performance metrics to track.

---

### 9. cross-browser-testing Skill
**Trigger keywords:** "cross-browser", "browser compatibility", "Chrome", "Firefox", "Safari"

**Capabilities:**
- Test on multiple browsers
- Identify browser-specific issues
- Add polyfills if needed
- Test on different browser versions
- Generate compatibility report

**Why missing:** PROJECT_PLAN.md requires "Cross-browser compatibility (Chrome, Firefox, Safari, Edge)" and Phase 5 includes cross-browser testing.

---

### 10. data-seeding Skill
**Trigger keywords:** "seed data", "sample data", "test data"

**Capabilities:**
- Create seed scripts
- Generate realistic test data
- Seed all database tables
- Handle relationships
- Reset and reseed database

**Why missing:** Multiple phases in PROJECT_PLAN.md would benefit from test data, and database seeding is common in development.

---

## 📋 Recommendations

### Priority 1 (Critical - Needed for Core Functionality)
1. ✅ **authentication-setup** skill - Phase 3, core requirement
2. ✅ **file-upload-handling** skill - Phase 3-4, multiple features need this
3. ✅ **role-based-access** skill - Phase 3-4, security requirement
4. ✅ **audit-logging** skill - Phase 4, explicit requirement

### Priority 2 (Important - Needed for Quality)
5. ✅ **devops-engineer** agent - Phase 7, deployment
6. ✅ **qa-tester** agent - Phase 5-6, testing
7. ✅ **performance-optimizer** agent - Phase 5, performance requirements
8. ✅ **responsive-design** skill - Phase 2, design requirement
9. ✅ **accessibility-compliance** skill - Phase 5, compliance requirement
10. ✅ **/monitor** command - Post-launch, operational requirement

### Priority 3 (Nice to Have - Improves Workflow)
11. ✅ **ui-designer** agent - Phase 1, design phase
12. ✅ **/design** command - Phase 1, wireframes/mockups
13. ✅ **/backup** command - Ongoing, data protection
14. ✅ **/perf** command - Phase 5, optimization
15. ✅ **/cicd** command - DevOps automation
16. ✅ **email-integration** skill - Phase 3, password reset
17. ✅ **cross-browser-testing** skill - Phase 5, compatibility
18. ✅ **data-seeding** skill - Development, testing
19. ✅ **performance-monitoring** skill - Post-launch, monitoring
20. ✅ **/email** command - Setup and testing

---

## 💡 Implementation Suggestions

### Quick Wins (Add These First)
1. **authentication-setup** skill - Immediate need for Phase 3
2. **file-upload-handling** skill - Immediate need for Phase 3
3. **devops-engineer** agent - Critical for Phase 7

### Phase-Specific Additions

**Phase 1 (Planning & Design):**
- Add `/design` command
- Add **ui-designer** agent

**Phase 3 (Backend Development):**
- Add **authentication-setup** skill
- Add **file-upload-handling** skill
- Add **role-based-access** skill
- Add **email-integration** skill

**Phase 4 (Admin Portal):**
- Add **audit-logging** skill
- Add **data-seeding** skill

**Phase 5 (Testing):**
- Add **qa-tester** agent
- Add **responsive-design** skill
- Add **accessibility-compliance** skill
- Add **cross-browser-testing** skill
- Add `/perf` command
- Add **performance-optimizer** agent

**Phase 7 (Deployment):**
- Add **devops-engineer** agent
- Add `/cicd` command
- Add `/backup` command
- Add `/monitor` command
- Add **performance-monitoring** skill

---

## 🎯 Summary

**Total Missing:**
- **6 Slash Commands**: /design, /monitor, /backup, /perf, /cicd, /email
- **4 Sub-Agents**: devops-engineer, qa-tester, ui-designer, performance-optimizer
- **10 Skills**: authentication-setup, file-upload-handling, role-based-access, audit-logging, email-integration, responsive-design, accessibility-compliance, performance-monitoring, cross-browser-testing, data-seeding

**Already Have:**
- **8 Slash Commands**: /api, /db, /ui, /test, /security, /deploy, /docs, /fix
- **4 Sub-Agents**: backend-developer, frontend-developer, security-auditor, code-reviewer
- **3 Skills**: database-migration, api-testing, component-testing

**Completion Status:** 55% of needed automation is in place

---

**Created:** 2025-11-01
**Based on:** PROJECT_PLAN.md v1.0
