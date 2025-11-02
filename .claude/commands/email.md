---
name: email
description: Configure and test email functionality with FastAPI-Mail. Set up SMTP, create templates, and send test emails. Auto-invokes email-integration skill.
---

You help configure and test email functionality for the QA Team Portal.

## Usage

```bash
/email <action> [options]
```

## Actions

### `setup [provider]`
Configure email service

**Example:**
```bash
/email setup
/email setup gmail
/email setup sendgrid
/email setup aws-ses
/email setup smtp
```

**What it does:**
- Creates email service configuration
- Sets up FastAPI-Mail
- Configures SMTP settings
- Creates .env template
- Tests connection
- Provides setup instructions

---

### `test <recipient>`
Send test email

**Example:**
```bash
/email test admin@test.com
/email test admin@test.com --template welcome
/email test admin@test.com --html
```

**What it does:**
- Sends test email to recipient
- Verifies SMTP connection
- Checks email delivery
- Shows email content
- Reports delivery status

---

### `template <name>`
Create or view email template

**Example:**
```bash
/email template password-reset
/email template welcome
/email template account-locked
/email template list
```

**What it does:**
- Creates Jinja2 email template
- Includes base layout
- Adds template variables
- Provides preview
- Documents usage

---

### `queue [action]`
Manage email queue

**Example:**
```bash
/email queue status
/email queue list
/email queue retry failed
/email queue clear
```

**What it does:**
- Shows queue status
- Lists pending emails
- Retries failed emails
- Clears queue
- Displays statistics

---

### `config [action]`
View or update email configuration

**Example:**
```bash
/email config view
/email config test
/email config update
```

**What it does:**
- Displays current config
- Tests configuration
- Updates settings
- Validates credentials
- Shows environment variables

---

### `send <type> <recipient>`
Send specific email type

**Example:**
```bash
/email send welcome user@example.com
/email send password-reset user@example.com
/email send test-notification admin@test.com
```

**What it does:**
- Sends specific email type
- Uses appropriate template
- Includes required data
- Logs sending activity
- Reports success/failure

---

## Common Workflows

### 1. Initial Email Setup
```bash
# Configure email service
/email setup gmail

# Test connection
/email test admin@test.com

# Verify email received
# Check inbox for test email
```

### 2. Create Email Template
```bash
# Create template
/email template password-reset

# View templates
/email template list

# Test template
/email test admin@test.com --template password-reset
```

### 3. Debug Email Issues
```bash
# Check configuration
/email config view

# Test connection
/email config test

# Check queue
/email queue status

# Send test
/email test admin@test.com
```

### 4. Production Email Verification
```bash
# Verify config
/email config view

# Send test to different providers
/email test admin@gmail.com
/email test admin@outlook.com
/email test admin@yahoo.com

# Check spam scores
# Verify email headers
```

## What Gets Created

### Email Service Files

```
backend/
├── app/
│   ├── core/
│   │   └── email_config.py         # Email configuration
│   ├── services/
│   │   └── email_service.py        # Email sending service
│   ├── templates/
│   │   └── email/
│   │       ├── base.html           # Base template
│   │       ├── password_reset.html # Password reset
│   │       ├── welcome.html        # Welcome email
│   │       └── account_locked.html # Account locked
│   └── api/v1/endpoints/
│       └── email.py                # Email endpoints (admin)
└── .env                            # Email credentials
```

### Email Templates

```html
<!-- backend/app/templates/email/base.html -->
<!DOCTYPE html>
<html>
<head>
    <style>
        /* Email-safe CSS */
    </style>
</head>
<body>
    <div class="header">
        <h1>QA Team Portal</h1>
    </div>
    <div class="content">
        {% block content %}{% endblock %}
    </div>
    <div class="footer">
        <p>© 2025 Evoke Technologies</p>
    </div>
</body>
</html>
```

## Email Configuration

### Environment Variables

```bash
# .env
MAIL_USERNAME=noreply@evoketech.com
MAIL_PASSWORD=your-smtp-password
MAIL_FROM=noreply@evoketech.com
MAIL_PORT=587
MAIL_SERVER=smtp.gmail.com
MAIL_FROM_NAME=QA Team Portal
MAIL_TLS=true
MAIL_SSL=false
```

### Provider-Specific Setup

#### Gmail
```bash
# Enable 2FA: https://myaccount.google.com/security
# Generate App Password: https://myaccount.google.com/apppasswords

MAIL_SERVER=smtp.gmail.com
MAIL_PORT=587
MAIL_USERNAME=your-email@gmail.com
MAIL_PASSWORD=<app-password>
```

#### SendGrid
```bash
MAIL_SERVER=smtp.sendgrid.net
MAIL_PORT=587
MAIL_USERNAME=apikey
MAIL_PASSWORD=<sendgrid-api-key>
```

#### AWS SES
```bash
MAIL_SERVER=email-smtp.us-east-1.amazonaws.com
MAIL_PORT=587
MAIL_USERNAME=<smtp-username>
MAIL_PASSWORD=<smtp-password>
```

#### Custom SMTP
```bash
MAIL_SERVER=smtp.your-domain.com
MAIL_PORT=587
MAIL_USERNAME=noreply@your-domain.com
MAIL_PASSWORD=<your-password>
```

## Email Service Implementation

```python
# backend/app/services/email_service.py
from fastapi_mail import FastMail, MessageSchema, ConnectionConfig
from app.core.config import settings

conf = ConnectionConfig(
    MAIL_USERNAME=settings.MAIL_USERNAME,
    MAIL_PASSWORD=settings.MAIL_PASSWORD,
    MAIL_FROM=settings.MAIL_FROM,
    MAIL_PORT=settings.MAIL_PORT,
    MAIL_SERVER=settings.MAIL_SERVER,
    MAIL_FROM_NAME=settings.MAIL_FROM_NAME,
    MAIL_STARTTLS=settings.MAIL_TLS,
    MAIL_SSL_TLS=settings.MAIL_SSL,
    TEMPLATE_FOLDER=Path(__file__).parent.parent / 'templates' / 'email'
)

fm = FastMail(conf)

async def send_password_reset_email(email: str, reset_token: str):
    """Send password reset email."""
    message = MessageSchema(
        subject="Password Reset Request",
        recipients=[email],
        template_body={
            "reset_url": f"{settings.FRONTEND_URL}/reset-password?token={reset_token}",
            "expiry_minutes": 15
        },
        subtype="html"
    )

    await fm.send_message(message, template_name="password_reset.html")
```

## Example Output

### Setup Email
```bash
/email setup gmail
```

```
Email Service Setup - Gmail
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Follow these steps:

1. Enable 2-Factor Authentication
   → https://myaccount.google.com/security

2. Generate App Password
   → https://myaccount.google.com/apppasswords
   → Select "Mail" and "Other (custom name)"
   → Name it "QA Team Portal"
   → Copy the 16-character password

3. Update .env file:

MAIL_SERVER=smtp.gmail.com
MAIL_PORT=587
MAIL_USERNAME=your-email@gmail.com
MAIL_PASSWORD=<paste-app-password>
MAIL_FROM=your-email@gmail.com
MAIL_FROM_NAME=QA Team Portal
MAIL_TLS=true

✅ Configuration template created: backend/.env.email

Next steps:
  1. Add your Gmail credentials to .env
  2. Run: /email test admin@test.com
```

### Test Email
```bash
/email test admin@test.com
```

```
Sending Test Email
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Configuration:
  Server: smtp.gmail.com:587
  From: noreply@evoketech.com
  To: admin@test.com

Connecting to SMTP server...  ✅
Authenticating...             ✅
Sending email...              ✅
Verifying delivery...         ✅

✅ Email sent successfully!

Email Details:
  Subject: Test Email - QA Team Portal
  Size: 2.3 KB
  Sent at: 2025-11-01 15:30:45

Please check the inbox of admin@test.com
```

### Create Template
```bash
/email template welcome
```

```
Creating Email Template: welcome
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

✅ Created: backend/app/templates/email/welcome.html

Template Variables:
  - name (string): User's name
  - login_url (string): Login URL

Usage Example:
  await EmailService.send_welcome_email(
      email="user@example.com",
      name="John Doe"
  )

Preview:
┌─────────────────────────────────┐
│  QA Team Portal                 │
├─────────────────────────────────┤
│  Welcome, John Doe!             │
│                                 │
│  Your account has been created. │
│  Click below to login:          │
│                                 │
│  [Login to Portal]              │
│                                 │
│  If you have questions, contact │
│  us at support@evoketech.com    │
└─────────────────────────────────┘

✅ Template ready to use!
```

### Queue Status
```bash
/email queue status
```

```
Email Queue Status
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Queue: Active
Backend: Redis (localhost:6379)

Statistics:
  Pending: 3
  Processing: 1
  Sent (24h): 147
  Failed (24h): 2

Recent Activity:
  ✅ Welcome email → user1@example.com (2m ago)
  ✅ Password reset → user2@example.com (5m ago)
  ⏳ Welcome email → user3@example.com (processing)
  ❌ Password reset → invalid@email (failed - invalid address)

Failed Emails:
  1. user@invalid.domain - Invalid domain
  2. test@test - Invalid email format

Actions:
  • Retry failed: /email queue retry failed
  • Clear failed: /email queue clear failed
```

### Config View
```bash
/email config view
```

```
Email Configuration
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Provider: Gmail (SMTP)
  Server: smtp.gmail.com
  Port: 587
  Security: STARTTLS

Sender:
  Email: noreply@evoketech.com
  Name: QA Team Portal

Authentication:
  Username: noreply@evoketech.com
  Password: **************** (configured)

Templates:
  ✅ base.html
  ✅ password_reset.html
  ✅ welcome.html
  ✅ account_locked.html

Test Configuration:
  /email config test
```

## Email Templates

### Password Reset
```html
{% extends "base.html" %}

{% block content %}
<h2>Password Reset Request</h2>

<p>Hello,</p>

<p>We received a request to reset your password.</p>

<center>
    <a href="{{ reset_url }}" class="button">
        Reset Password
    </a>
</center>

<p>This link expires in {{ expiry_minutes }} minutes.</p>

<p>If you didn't request this, ignore this email.</p>
{% endblock %}
```

### Welcome Email
```html
{% extends "base.html" %}

{% block content %}
<h2>Welcome to QA Team Portal!</h2>

<p>Hi {{ name }},</p>

<p>Your account has been created successfully.</p>

<center>
    <a href="{{ login_url }}" class="button">
        Login to Portal
    </a>
</center>

<h3>What you can do:</h3>
<ul>
    <li>View team members</li>
    <li>Download QA tools</li>
    <li>Access resources</li>
    <li>Read latest updates</li>
</ul>
{% endblock %}
```

## Testing Email Delivery

### Check Spam Score
```bash
# Send to mail-tester.com
/email test check@mail-tester.com

# Visit mail-tester.com to see score
# Aim for 10/10 score
```

### Test Different Providers
```bash
# Test Gmail delivery
/email test user@gmail.com

# Test Outlook delivery
/email test user@outlook.com

# Test Yahoo delivery
/email test user@yahoo.com

# Check all arrive in inbox (not spam)
```

## Troubleshooting

### Email Not Sending
```bash
# Check configuration
/email config test

# Verify credentials
# Check .env file has correct values

# Test connection
/email test admin@test.com

# Check logs
/monitor logs backend --errors
```

### Email Goes to Spam
- Add SPF record to DNS
- Add DKIM signature
- Add DMARC policy
- Use verified sender domain
- Avoid spam trigger words
- Include unsubscribe link

### Authentication Failed
- Verify username/password
- Check 2FA is enabled (Gmail)
- Use App Password (Gmail)
- Check firewall allows port 587/465
- Try different SMTP port

## Email Best Practices

### Content
- Keep subject lines clear and concise
- Use plain text alternative
- Include unsubscribe link (for newsletters)
- Brand emails consistently
- Test on multiple email clients

### Deliverability
- Authenticate emails (SPF, DKIM, DMARC)
- Use reputable SMTP provider
- Monitor bounce rates
- Clean email lists regularly
- Avoid sending too many emails too fast

### Security
- Never log email contents
- Use TLS encryption
- Store credentials securely
- Validate email addresses
- Implement rate limiting

### Performance
- Use background tasks for sending
- Queue emails for bulk sends
- Implement retry logic
- Monitor send success rate
- Log all email activity

## Tips

- Test emails before production launch
- Use real email addresses in testing
- Check both desktop and mobile clients
- Verify all links work
- Test unsubscribe functionality
- Monitor delivery rates
- Set up email bounce handling
- Use transactional email service for production

## Related Commands

- `/test` - Test email functionality
- `/security` - Security audit for email
- `/monitor` - Monitor email metrics
- `/deploy` - Deploy with email config

## Skill Invoked

**email-integration** skill - Full FastAPI-Mail setup, SMTP configuration, template creation, testing, and troubleshooting
