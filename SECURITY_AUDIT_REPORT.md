# Security Audit Report - QA Team Portal

**Date:** 2025-11-01  
**Auditor:** Claude Code Security Expert  
**Application:** QA Team Portal (Backend + Frontend)  
**Version:** 1.0.0  
**Status:** Development Phase

---

## Executive Summary

This comprehensive security audit evaluates the QA Team Portal against OWASP Top 10 2021 standards and industry best practices. The application is in early development with authentication infrastructure implemented.

**Overall Security Posture:** MODERATE (Early Development)

**Critical Findings:** 6  
**High Severity:** 8  
**Medium Severity:** 5  
**Low Severity:** 3  
**Info:** 2

**Key Strengths:**
- Strong password hashing with bcrypt (cost factor 12)
- Account lockout mechanism implemented
- JWT token implementation with type distinction
- Parameterized queries via SQLAlchemy (no SQL injection risk)
- Server-side password validation
- Input validation via Pydantic schemas

**Critical Gaps:**
- Missing security headers (CSP, HSTS, X-Frame-Options, etc.)
- Tokens stored in localStorage (XSS vulnerability)
- No rate limiting middleware implemented
- No CSRF protection
- Missing file upload endpoints (planned but not secured)
- No audit logging implementation
- Missing token blacklist/revocation mechanism

---

## Vulnerability Findings

### CRITICAL SEVERITY

#### [CRITICAL-01] JWT Tokens Stored in localStorage (XSS Exposure)

**Location:** `/Users/prasad/Documents/projects/EvokeQOne/frontend/src/services/api.ts:16`  
`/Users/prasad/Documents/projects/EvokeQOne/frontend/src/contexts/AuthContext.tsx:16,38`

**Issue:**  
Both access and refresh tokens are stored in `localStorage`, making them vulnerable to XSS attacks. Any JavaScript code (malicious script injection) can access these tokens.

```typescript
// VULNERABLE CODE
localStorage.setItem('access_token', access_token)
localStorage.setItem('refresh_token', refresh_token)
```

**Impact:**
- XSS attack can steal both tokens
- Attacker gains full account access
- Session hijacking possible
- Violates OWASP A03:2021 (Injection)

**OWASP Reference:** A03:2021 – Injection (XSS)

**Recommendation:**
```typescript
// Store access token in memory (React state/context only)
// Store refresh token in HttpOnly, Secure, SameSite=Strict cookie

// Backend should set cookies:
response.set_cookie(
    key="refresh_token",
    value=refresh_token,
    httponly=True,
    secure=True,
    samesite="strict",
    max_age=604800  # 7 days
)

// Frontend: Remove localStorage usage for tokens
// Access token should only be in memory
```

**Priority:** CRITICAL - Fix before production

---

#### [CRITICAL-02] No Security Headers Implemented

**Location:** `/Users/prasad/Documents/projects/EvokeQOne/backend/app/main.py`

**Issue:**  
Application does not set any security headers. Missing:
- `Content-Security-Policy` (CSP)
- `Strict-Transport-Security` (HSTS)
- `X-Content-Type-Options`
- `X-Frame-Options`
- `X-XSS-Protection`
- `Referrer-Policy`
- `Permissions-Policy`

**Impact:**
- No protection against clickjacking attacks
- MIME-sniffing vulnerabilities
- No HTTPS enforcement
- Violates OWASP A05:2021 (Security Misconfiguration)

**OWASP Reference:** A05:2021 – Security Misconfiguration

**Recommendation:**
Create middleware to add security headers:

```python
# backend/app/middleware/security_headers.py
from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware

class SecurityHeadersMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        response = await call_next(request)
        
        # CSP Header
        response.headers["Content-Security-Policy"] = (
            "default-src 'self'; "
            "script-src 'self' 'unsafe-inline' 'unsafe-eval'; "
            "style-src 'self' 'unsafe-inline'; "
            "img-src 'self' data: https:; "
            "font-src 'self' data:; "
            "connect-src 'self'; "
            "frame-ancestors 'none';"
        )
        
        # Other security headers
        response.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains; preload"
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["X-XSS-Protection"] = "1; mode=block"
        response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
        response.headers["Permissions-Policy"] = "geolocation=(), microphone=(), camera=()"
        
        return response

# In main.py:
from app.middleware.security_headers import SecurityHeadersMiddleware
app.add_middleware(SecurityHeadersMiddleware)
```

**Priority:** CRITICAL - Required for production

---

#### [CRITICAL-03] No Rate Limiting Middleware Implemented

**Location:** Configuration exists in `/Users/prasad/Documents/projects/EvokeQOne/backend/app/core/config.py:90-92` but not enforced

**Issue:**  
While rate limiting configuration exists, no middleware enforces it. Authentication endpoints are vulnerable to brute force attacks.

```python
# Config exists but not enforced
RATE_LIMIT_ENABLED: bool = True
RATE_LIMIT_AUTH_REQUESTS: int = 5
RATE_LIMIT_AUTH_WINDOW_SECONDS: int = 300
```

**Impact:**
- Brute force attacks on `/api/v1/auth/login`
- Password guessing attacks
- Account enumeration possible
- API abuse
- Violates OWASP A07:2021 (Authentication Failures)

**OWASP Reference:** A07:2021 – Identification and Authentication Failures

**Recommendation:**
Install and configure rate limiting middleware:

```bash
# Install slowapi
uv pip install slowapi
```

```python
# backend/app/middleware/rate_limit.py
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded

limiter = Limiter(key_func=get_remote_address)

# In main.py:
from app.middleware.rate_limit import limiter, RateLimitExceeded
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

# On auth endpoints:
@router.post("/login")
@limiter.limit("5/5minutes")
async def login(request: Request, ...):
    ...
```

**Priority:** CRITICAL - Fix before production

---

#### [CRITICAL-04] No CSRF Protection Implemented

**Location:** Entire application

**Issue:**  
No CSRF token validation for state-changing operations. While JWT provides some protection, it's insufficient if tokens are in localStorage.

**Impact:**
- CSRF attacks on admin endpoints
- Unauthorized state changes
- Account takeover if combined with XSS
- Violates OWASP A01:2021 (Broken Access Control)

**OWASP Reference:** A01:2021 – Broken Access Control

**Recommendation:**

**Option 1: Double Submit Cookie Pattern**
```python
# Install python-csrf
uv pip install python-csrf

# In middleware:
from csrf import generate_csrf_token, validate_csrf_token

# Add CSRF token to responses
@app.middleware("http")
async def csrf_middleware(request: Request, call_next):
    if request.method in ["POST", "PUT", "DELETE"]:
        csrf_token = request.headers.get("X-CSRF-Token")
        if not validate_csrf_token(csrf_token):
            raise HTTPException(status_code=403, detail="CSRF validation failed")
    response = await call_next(request)
    return response
```

**Option 2: SameSite Cookies (if using cookie-based auth)**
Already provides CSRF protection if tokens are in cookies with `SameSite=Strict`

**Priority:** CRITICAL - Required for production

---

#### [CRITICAL-05] No JWT Token Revocation/Blacklist

**Location:** `/Users/prasad/Documents/projects/EvokeQOne/backend/app/api/v1/endpoints/auth.py:120-139`

**Issue:**  
Logout endpoint doesn't invalidate tokens server-side. JWT tokens remain valid until expiry even after logout.

```python
@router.post("/logout")
async def logout(current_user: User = Depends(get_current_active_user)):
    # TODO: Add token to blacklist
    return LogoutResponse(message="Successfully logged out")
```

**Impact:**
- Stolen tokens remain valid after logout
- No way to forcefully invalidate compromised tokens
- Password change doesn't invalidate existing sessions
- Violates OWASP A07:2021 (Authentication Failures)

**OWASP Reference:** A07:2021 – Identification and Authentication Failures

**Recommendation:**

**Option 1: Redis Token Blacklist**
```python
# Install redis
uv pip install redis

# backend/app/core/redis.py
import redis
from app.core.config import settings

redis_client = redis.Redis(
    host=settings.REDIS_HOST,
    port=settings.REDIS_PORT,
    decode_responses=True
)

async def blacklist_token(token: str, expires_in: int):
    redis_client.setex(f"blacklist:{token}", expires_in, "1")

async def is_token_blacklisted(token: str) -> bool:
    return redis_client.exists(f"blacklist:{token}") > 0

# In auth.py:
@router.post("/logout")
async def logout(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    current_user: User = Depends(get_current_active_user)
):
    token = credentials.credentials
    # Blacklist for remaining token lifetime
    await blacklist_token(token, expires_in=900)  # 15 min
    return LogoutResponse(message="Successfully logged out")

# In deps.py get_current_user:
if await is_token_blacklisted(token):
    raise InvalidTokenError(detail="Token has been revoked")
```

**Option 2: Database Token Blacklist (if no Redis)**
Add `blacklisted_tokens` table with token hash and expiry.

**Priority:** CRITICAL - Required for production

---

#### [CRITICAL-06] Password Minimum Length Below Recommendation

**Location:** `/Users/prasad/Documents/projects/EvokeQOne/backend/app/core/config.py:53`

**Issue:**  
Password minimum length is 8 characters. SECURITY_CHECKLIST.md requires 12 characters minimum.

```python
PASSWORD_MIN_LENGTH: int = 8  # Should be 12
```

**Impact:**
- Weaker passwords allowed
- Easier brute force attacks
- Non-compliance with security policy
- Violates OWASP A07:2021 (Authentication Failures)

**OWASP Reference:** A07:2021 – Identification and Authentication Failures

**Recommendation:**
```python
# backend/app/core/config.py
PASSWORD_MIN_LENGTH: int = 12  # Updated to 12

# Also update schema validation:
# backend/app/schemas/user.py
password: str = Field(
    ...,
    min_length=12,  # Updated from 12 to match
    max_length=100,
    description="User password (min 12 characters...)"
)
```

**Priority:** CRITICAL - Fix before production

---

### HIGH SEVERITY

#### [HIGH-01] Missing File Upload Security Implementation

**Location:** File upload endpoints not yet implemented (planned)

**Issue:**  
File upload endpoints are planned but not yet secured. Configuration exists but no validation middleware.

**Impact:**
- File type validation bypass
- Malicious file uploads
- RCE via file upload
- XXE attacks
- Path traversal
- Violates OWASP A03:2021 (Injection) and A04:2021 (Insecure Design)

**OWASP Reference:** A03:2021 – Injection, A04:2021 – Insecure Design

**Recommendation:**
Implement secure file upload endpoint:

```python
# backend/app/api/v1/endpoints/upload.py
import uuid
import magic
from pathlib import Path
from fastapi import APIRouter, UploadFile, HTTPException, Depends
from app.core.config import settings
from app.api.deps import require_admin

router = APIRouter()

ALLOWED_MIME_TYPES = {
    "image/jpeg": [".jpg", ".jpeg"],
    "image/png": [".png"],
    "image/svg+xml": [".svg"],
    "application/pdf": [".pdf"],
    "application/vnd.openxmlformats-officedocument.presentationml.presentation": [".pptx"],
    "application/vnd.openxmlformats-officedocument.wordprocessingml.document": [".docx"],
    "video/mp4": [".mp4"],
}

@router.post("/upload")
async def upload_file(
    file: UploadFile,
    file_type: str,  # profile, tool, resource, document
    current_user = Depends(require_admin)
):
    # 1. Validate file size
    content = await file.read()
    if len(content) > settings.MAX_UPLOAD_SIZE:
        raise HTTPException(400, "File too large")
    
    # 2. Validate MIME type (magic bytes, not extension)
    mime = magic.from_buffer(content, mime=True)
    if mime not in ALLOWED_MIME_TYPES:
        raise HTTPException(400, f"File type not allowed: {mime}")
    
    # 3. Validate extension matches MIME
    file_ext = Path(file.filename).suffix.lower()
    if file_ext not in ALLOWED_MIME_TYPES[mime]:
        raise HTTPException(400, "File extension doesn't match content")
    
    # 4. Generate secure filename (UUID)
    secure_filename = f"{uuid.uuid4()}{file_ext}"
    
    # 5. Store outside web root
    upload_path = Path(settings.UPLOAD_DIR) / file_type / secure_filename
    upload_path.parent.mkdir(parents=True, exist_ok=True)
    
    # 6. Write file
    with upload_path.open("wb") as f:
        f.write(content)
    
    # 7. TODO: Scan with ClamAV or similar
    
    # 8. Log upload in audit trail
    # await log_file_upload(current_user, secure_filename, mime)
    
    return {
        "url": f"/uploads/{file_type}/{secure_filename}",
        "filename": secure_filename,
        "size": len(content),
        "type": mime
    }
```

**Install python-magic:**
```bash
uv pip install python-magic
```

**Priority:** HIGH - Required before file upload feature launch

---

#### [HIGH-02] No Audit Logging Implementation

**Location:** Audit log model exists but not used

**Issue:**  
`AuditLog` model is defined but no logging middleware or service implemented.

**Impact:**
- No accountability for admin actions
- Security incidents not traceable
- Compliance violations (SOX, GDPR, etc.)
- Violates OWASP A09:2021 (Logging and Monitoring Failures)

**OWASP Reference:** A09:2021 – Security Logging and Monitoring Failures

**Recommendation:**
Create audit logging service:

```python
# backend/app/services/audit_service.py
from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.audit_log import AuditLog, ActionType, EntityType
from fastapi import Request

async def log_action(
    db: AsyncSession,
    request: Request,
    user_id: UUID | None,
    action_type: ActionType,
    entity_type: EntityType,
    entity_id: UUID | None,
    description: str,
    changes: dict | None = None,
    success: bool = True,
    error_message: str | None = None
):
    audit_log = AuditLog(
        user_id=user_id,
        action_type=action_type,
        entity_type=entity_type,
        entity_id=entity_id,
        description=description,
        changes=json.dumps(changes) if changes else None,
        ip_address=request.client.host,
        user_agent=request.headers.get("user-agent"),
        request_path=str(request.url.path),
        success=success,
        error_message=error_message
    )
    db.add(audit_log)
    await db.commit()

# Usage in endpoints:
@router.post("/users")
async def create_user(
    user_in: UserCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_admin),
    request: Request
):
    user = await create_user_crud(db, user_in)
    
    # Log the action
    await log_action(
        db=db,
        request=request,
        user_id=current_user.id,
        action_type=ActionType.CREATE,
        entity_type=EntityType.USER,
        entity_id=user.id,
        description=f"Created user {user.email}"
    )
    
    return user
```

**Priority:** HIGH - Required for compliance

---

#### [HIGH-03] Weak CORS Configuration - Allow All Methods/Headers

**Location:** `/Users/prasad/Documents/projects/EvokeQOne/backend/app/main.py:28-34`

**Issue:**  
CORS middleware allows all methods and headers with wildcards.

```python
CORSMiddleware(
    allow_origins=[str(origin) for origin in settings.ALLOWED_ORIGINS],
    allow_credentials=True,
    allow_methods=["*"],  # Too permissive
    allow_headers=["*"],  # Too permissive
)
```

**Impact:**
- Unnecessary HTTP methods allowed
- Custom headers could be exploited
- Attack surface expansion
- Violates OWASP A05:2021 (Security Misconfiguration)

**OWASP Reference:** A05:2021 – Security Misconfiguration

**Recommendation:**
```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=[str(origin) for origin in settings.ALLOWED_ORIGINS],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],  # Explicit list
    allow_headers=[
        "Authorization",
        "Content-Type",
        "Accept",
        "Origin",
        "X-Requested-With",
        "X-CSRF-Token"  # If using CSRF protection
    ],
    expose_headers=["Content-Length", "X-Total-Count"],
    max_age=600  # Cache preflight for 10 minutes
)
```

**Priority:** HIGH - Fix before production

---

#### [HIGH-04] Password Reset Endpoints Not Implemented

**Location:** `/Users/prasad/Documents/projects/EvokeQOne/frontend/src/services/authService.ts:24-33`

**Issue:**  
Frontend has password reset service calls, but backend endpoints don't exist.

```typescript
// Frontend expects these endpoints:
async requestPasswordReset(email: string): Promise<void>
async resetPassword(token: string, newPassword: string): Promise<void>
```

**Impact:**
- Account recovery not possible
- Users locked out permanently
- Social engineering attacks if implemented insecurely
- Violates OWASP A07:2021 (Authentication Failures)

**OWASP Reference:** A07:2021 – Identification and Authentication Failures

**Recommendation:**
Implement secure password reset:

```python
# backend/app/api/v1/endpoints/auth.py

import secrets
from datetime import datetime, timedelta

@router.post("/password-reset")
@limiter.limit("3/hour")  # Rate limit
async def request_password_reset(
    request: Request,
    email: EmailStr,
    db: AsyncSession = Depends(get_db)
):
    user = await get_user_by_email(db, email)
    
    # Don't reveal if user exists (prevent enumeration)
    if not user:
        return {"message": "If the email exists, a reset link has been sent"}
    
    # Generate cryptographically secure token
    reset_token = secrets.token_urlsafe(32)
    reset_token_hash = get_password_hash(reset_token)
    
    # Store token with 15 minute expiry
    user.password_reset_token = reset_token_hash
    user.password_reset_expires = datetime.utcnow() + timedelta(minutes=15)
    await db.commit()
    
    # Send email (implement email service)
    # await send_password_reset_email(user.email, reset_token)
    
    # Log attempt
    await log_action(
        db, request, None, ActionType.PASSWORD_CHANGE, 
        EntityType.USER, user.id, 
        f"Password reset requested for {email}"
    )
    
    return {"message": "If the email exists, a reset link has been sent"}

@router.post("/password-reset/confirm")
async def confirm_password_reset(
    token: str,
    new_password: str,
    db: AsyncSession = Depends(get_db)
):
    # Validate new password
    is_valid, error = validate_password(new_password)
    if not is_valid:
        raise HTTPException(400, error)
    
    # Find user by token (hash and compare)
    users = await get_all_users(db)
    user = None
    for u in users:
        if u.password_reset_token and verify_password(token, u.password_reset_token):
            if u.password_reset_expires > datetime.utcnow():
                user = u
                break
    
    if not user:
        raise HTTPException(400, "Invalid or expired reset token")
    
    # Update password
    user.hashed_password = get_password_hash(new_password)
    user.password_reset_token = None
    user.password_reset_expires = None
    
    # Invalidate all existing sessions (if using token blacklist)
    # await blacklist_all_user_tokens(user.id)
    
    await db.commit()
    
    return {"message": "Password reset successfully"}
```

**Add to User model:**
```python
password_reset_token: Mapped[str | None] = mapped_column(String(255), nullable=True)
password_reset_expires: Mapped[datetime | None] = mapped_column(nullable=True)
```

**Priority:** HIGH - User experience critical

---

#### [HIGH-05] No Input Sanitization for URL Fields

**Location:** Multiple models with URL fields

**Issue:**  
URL fields (linkedin_url, external_url, photo_url) have no validation beyond type checking. Open redirect and SSRF vulnerabilities possible.

**Impact:**
- Open redirect attacks
- SSRF attacks
- Phishing via redirects
- Violates OWASP A10:2021 (SSRF) and A01:2021 (Broken Access Control)

**OWASP Reference:** A10:2021 – Server-Side Request Forgery (SSRF)

**Recommendation:**
Add URL validation:

```python
# backend/app/utils/validators.py
from urllib.parse import urlparse
from typing import List

ALLOWED_URL_SCHEMES = ["https", "http"]
ALLOWED_DOMAINS = [
    "linkedin.com",
    "youtube.com",
    "youtu.be",
    "evoketech.com",
    # Add trusted domains
]

def validate_url(url: str, require_https: bool = True) -> bool:
    try:
        parsed = urlparse(url)
        
        # Check scheme
        if require_https and parsed.scheme != "https":
            return False
        
        if parsed.scheme not in ALLOWED_URL_SCHEMES:
            return False
        
        # Check domain whitelist (for external URLs)
        if not any(parsed.netloc.endswith(domain) for domain in ALLOWED_DOMAINS):
            return False
        
        return True
    except:
        return False

# Use in Pydantic schemas:
from pydantic import field_validator

class TeamMemberCreate(BaseModel):
    linkedin_url: str | None = None
    
    @field_validator("linkedin_url")
    def validate_linkedin_url(cls, v):
        if v and not validate_url(v, require_https=True):
            raise ValueError("Invalid or untrusted URL")
        if v and not "linkedin.com" in v:
            raise ValueError("Only LinkedIn URLs allowed")
        return v
```

**Priority:** HIGH - Prevent phishing/SSRF

---

#### [HIGH-06] Database Connection String in Plain Text

**Location:** `.env` file (not tracked but production concern)

**Issue:**  
Database credentials stored in `.env` file without encryption.

**Impact:**
- Credentials leak if `.env` exposed
- No rotation mechanism
- Violates OWASP A02:2021 (Cryptographic Failures)

**OWASP Reference:** A02:2021 – Cryptographic Failures

**Recommendation:**

**Development:** Use `.env` (ensure `.gitignore` includes it)

**Production:** Use secrets management:
```python
# Option 1: AWS Secrets Manager
import boto3
import json

def get_db_credentials():
    client = boto3.client('secretsmanager', region_name='us-east-1')
    secret = client.get_secret_value(SecretId='qa-portal/db')
    return json.loads(secret['SecretString'])

# Option 2: HashiCorp Vault
# Option 3: Azure Key Vault
# Option 4: Environment variables from secure runtime

# In config.py:
if settings.ENVIRONMENT == "production":
    db_creds = get_db_credentials()
    DATABASE_URL = f"postgresql+asyncpg://{db_creds['user']}:{db_creds['password']}@..."
```

**Priority:** HIGH - Before production deployment

---

#### [HIGH-07] No Session Timeout Enforcement

**Location:** Configuration exists but not enforced

**Issue:**  
`SESSION_TIMEOUT_MINUTES: int = 30` is configured but never enforced.

**Impact:**
- Inactive sessions remain valid indefinitely
- Stolen tokens valid until 15-minute expiry
- Violates OWASP A07:2021 (Authentication Failures)

**OWASP Reference:** A07:2021 – Identification and Authentication Failures

**Recommendation:**

**Option 1: Track last activity in token**
```python
def create_access_token(data: dict[str, Any], expires_delta: timedelta | None = None) -> str:
    to_encode = data.copy()
    to_encode.update({
        "exp": expire,
        "type": "access",
        "iat": datetime.now(timezone.utc),  # Issued at time
    })
    ...

# In get_current_user:
payload = decode_token(token)
issued_at = datetime.fromtimestamp(payload["iat"], tz=timezone.utc)
if datetime.now(timezone.utc) - issued_at > timedelta(minutes=30):
    raise InvalidTokenError("Session expired due to inactivity")
```

**Option 2: Store last activity in Redis/database**

**Priority:** HIGH - Security best practice

---

#### [HIGH-08] No Password History Enforcement

**Location:** User model lacks password history

**Issue:**  
SECURITY_CHECKLIST.md requires preventing reuse of last 5 passwords, but not implemented.

**Impact:**
- Users can reuse compromised passwords
- Weak password rotation
- Compliance violations
- Violates OWASP A07:2021 (Authentication Failures)

**OWASP Reference:** A07:2021 – Identification and Authentication Failures

**Recommendation:**
```python
# Add to User model:
class PasswordHistory(Base):
    __tablename__ = "password_history"
    
    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("users.id"))
    hashed_password: Mapped[str] = mapped_column(String(255))
    created_at: Mapped[datetime] = mapped_column(default=datetime.utcnow)

# In password change/reset:
async def change_password(user: User, new_password: str, db: AsyncSession):
    # Check last 5 passwords
    history = await db.execute(
        select(PasswordHistory)
        .where(PasswordHistory.user_id == user.id)
        .order_by(PasswordHistory.created_at.desc())
        .limit(5)
    )
    
    for old_hash in history.scalars():
        if verify_password(new_password, old_hash.hashed_password):
            raise HTTPException(400, "Cannot reuse recent passwords")
    
    # Update password
    user.hashed_password = get_password_hash(new_password)
    
    # Save to history
    db.add(PasswordHistory(user_id=user.id, hashed_password=user.hashed_password))
    await db.commit()
```

**Priority:** HIGH - Compliance requirement

---

### MEDIUM SEVERITY

#### [MEDIUM-01] Datetime Uses datetime.utcnow() Instead of timezone-aware

**Location:** Multiple locations in `/Users/prasad/Documents/projects/EvokeQOne/backend/app/crud/user.py`

**Issue:**  
Using deprecated `datetime.utcnow()` instead of `datetime.now(timezone.utc)`.

```python
# Line 112, 134, 169, 185
datetime.utcnow()  # Deprecated in Python 3.12+
```

**Impact:**
- Timezone bugs in future
- Inconsistent time handling
- Compatibility issues

**Recommendation:**
```python
# Replace all occurrences:
from datetime import datetime, timezone

# Old:
datetime.utcnow()

# New:
datetime.now(timezone.utc)
```

**Priority:** MEDIUM - Maintenance concern

---

#### [MEDIUM-02] No Email Notification on Security Events

**Location:** Security events not notified

**Issue:**
SECURITY_CHECKLIST.md requires email notifications for:
- Password changes
- Multiple failed login attempts
- Account lockout
- Password reset requests

**Impact:**
- Users unaware of security events
- Delayed breach detection
- Poor user experience

**Recommendation:**
Implement email service and notifications:

```python
# backend/app/services/email_service.py
from fastapi_mail import FastMail, MessageSchema, ConnectionConfig

conf = ConnectionConfig(
    MAIL_USERNAME=settings.MAIL_USERNAME,
    MAIL_PASSWORD=settings.MAIL_PASSWORD,
    MAIL_FROM=settings.MAIL_FROM,
    MAIL_PORT=587,
    MAIL_SERVER="smtp.gmail.com",
    MAIL_STARTTLS=True,
    MAIL_SSL_TLS=False,
)

fm = FastMail(conf)

async def send_password_changed_email(email: str):
    message = MessageSchema(
        subject="Password Changed",
        recipients=[email],
        body="Your password was recently changed. If this wasn't you, contact support immediately.",
        subtype="html"
    )
    await fm.send_message(message)

async def send_account_locked_email(email: str, locked_until: datetime):
    ...
```

**Priority:** MEDIUM - User experience

---

#### [MEDIUM-03] Error Messages May Leak Information

**Location:** Exception handlers

**Issue:**
Generic exception handler may expose stack traces in development mode.

**Impact:**
- Information disclosure
- Attack surface mapping
- Violates OWASP A05:2021 (Security Misconfiguration)

**OWASP Reference:** A05:2021 – Security Misconfiguration

**Recommendation:**
Ensure production mode never shows stack traces:

```python
# backend/app/core/exceptions.py
async def general_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    logger.error(f"Unexpected error: {str(exc)}", exc_info=True)
    
    # Never expose internal errors in production
    if settings.ENVIRONMENT == "production":
        return JSONResponse(
            status_code=500,
            content={
                "error": {
                    "code": 500,
                    "message": "Internal server error",
                    "path": str(request.url.path),
                }
            },
        )
    else:
        # In development, show more details
        return JSONResponse(
            status_code=500,
            content={
                "error": {
                    "code": 500,
                    "message": str(exc),
                    "type": type(exc).__name__,
                    "path": str(request.url.path),
                }
            },
        )
```

**Priority:** MEDIUM - Information leakage risk

---

#### [MEDIUM-04] No User Agent / IP Logging in Authentication

**Location:** Authentication endpoint doesn't log client info

**Issue:**
Login endpoint should log user agent and IP for security monitoring.

**Impact:**
- Cannot detect suspicious login patterns
- Difficult to trace security incidents
- No geolocation-based anomaly detection

**Recommendation:**
```python
# In auth.py login endpoint:
from fastapi import Request

@router.post("/login")
async def login(
    login_data: LoginRequest,
    request: Request,  # Add request
    db: AsyncSession = Depends(get_db)
):
    # ... existing auth logic ...
    
    # Log successful login
    await log_action(
        db=db,
        request=request,
        user_id=user.id,
        action_type=ActionType.LOGIN,
        entity_type=EntityType.SYSTEM,
        entity_id=user.id,
        description=f"User {user.email} logged in successfully",
        success=True
    )
    
    # Also log failed attempts with IP
```

**Priority:** MEDIUM - Security monitoring

---

#### [MEDIUM-05] Frontend Password Validation Inconsistent with Backend

**Location:** `/Users/prasad/Documents/projects/EvokeQOne/frontend/src/utils/validators.ts`

**Issue:**
Frontend requires 12 characters but backend allows 8.

```typescript
// Frontend: 12 characters (line 18)
if (password.length < 12)

// Backend: 8 characters
PASSWORD_MIN_LENGTH: int = 8
```

**Impact:**
- User confusion
- Inconsistent security posture
- Validation bypasses

**Recommendation:**
Synchronize both to 12 characters minimum (already recommended in CRITICAL-06).

**Priority:** MEDIUM - Consistency issue

---

### LOW SEVERITY

#### [LOW-01] No API Versioning in Frontend Service Calls

**Location:** Frontend services reference `/api/v1` but hardcoded

**Issue:**
API version hardcoded in services, no central configuration.

**Recommendation:**
```typescript
// frontend/src/config/api.config.ts
export const API_CONFIG = {
  BASE_URL: import.meta.env.VITE_API_BASE_URL,
  VERSION: 'v1',
  ENDPOINTS: {
    AUTH: '/auth',
    USERS: '/users',
    // ...
  }
}

// Use in services:
const url = `${API_CONFIG.BASE_URL}/${API_CONFIG.VERSION}${API_CONFIG.ENDPOINTS.AUTH}/login`
```

**Priority:** LOW - Maintenance concern

---

#### [LOW-02] No Request ID Tracing

**Location:** Application-wide

**Issue:**
No request ID for distributed tracing.

**Recommendation:**
Add middleware to generate request IDs:

```python
import uuid
from starlette.middleware.base import BaseHTTPMiddleware

class RequestIDMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        request_id = str(uuid.uuid4())
        request.state.request_id = request_id
        response = await call_next(request)
        response.headers["X-Request-ID"] = request_id
        return response
```

**Priority:** LOW - Operational improvement

---

#### [LOW-03] Axios Timeout Too High

**Location:** `/Users/prasad/Documents/projects/EvokeQOne/frontend/src/services/api.ts:7`

**Issue:**
30-second timeout is very generous.

```typescript
timeout: 30000,  // 30 seconds
```

**Recommendation:**
```typescript
timeout: 10000,  // 10 seconds for most requests

// For file uploads, use separate instance:
export const uploadApi = axios.create({
  baseURL: API_BASE_URL,
  timeout: 60000,  // 60 seconds for uploads
})
```

**Priority:** LOW - UX improvement

---

### INFORMATIONAL

#### [INFO-01] Missing Dependency Vulnerability Scanning

**Recommendation:**
Add automated dependency scanning:

```yaml
# .github/workflows/security.yml
name: Security Scan
on: [push, pull_request]
jobs:
  backend:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Run safety check
        run: |
          cd backend
          uv pip install safety
          safety check
  
  frontend:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Run npm audit
        run: |
          cd frontend
          npm audit --audit-level=moderate
```

**Priority:** INFO - Best practice

---

#### [INFO-02] Consider Adding Security Tests

**Recommendation:**
Add security-specific tests:

```python
# tests/security/test_xss.py
def test_xss_in_team_member_bio():
    """Test that XSS in bio field is escaped."""
    malicious_bio = "<script>alert('XSS')</script>"
    # Create team member with malicious bio
    # Assert that script tags are escaped in response

# tests/security/test_sql_injection.py
def test_sql_injection_in_search():
    """Test that SQL injection is prevented."""
    malicious_input = "'; DROP TABLE users; --"
    # Perform search with malicious input
    # Assert that no SQL injection occurred

# tests/security/test_auth.py
def test_brute_force_protection():
    """Test that account locks after failed attempts."""
    # Attempt login 6 times with wrong password
    # Assert that account is locked
```

**Priority:** INFO - Quality assurance

---

## OWASP Top 10 2021 Compliance Matrix

| OWASP Category | Status | Findings | Severity |
|---------------|--------|----------|----------|
| **A01:2021** – Broken Access Control | PARTIAL | CRITICAL-04 (CSRF), HIGH-05 (Open Redirect) | CRITICAL |
| **A02:2021** – Cryptographic Failures | GOOD | HIGH-06 (Secrets Management) | HIGH |
| **A03:2021** – Injection | GOOD | CRITICAL-01 (XSS via localStorage), HIGH-01 (File Upload), HIGH-05 (SSRF) | CRITICAL |
| **A04:2021** – Insecure Design | PARTIAL | HIGH-01 (File Upload Design) | HIGH |
| **A05:2021** – Security Misconfiguration | POOR | CRITICAL-02 (Security Headers), HIGH-03 (CORS), MEDIUM-03 (Error Handling) | CRITICAL |
| **A06:2021** – Vulnerable Components | UNKNOWN | INFO-01 (Needs Scanning) | INFO |
| **A07:2021** – Auth Failures | PARTIAL | CRITICAL-03 (Rate Limiting), CRITICAL-05 (Token Revocation), CRITICAL-06 (Weak Passwords), HIGH-04 (Password Reset), HIGH-07 (Session Timeout), HIGH-08 (Password History) | CRITICAL |
| **A08:2021** – Data Integrity | GOOD | No findings | - |
| **A09:2021** – Logging Failures | POOR | HIGH-02 (Audit Logging), MEDIUM-04 (IP Logging) | HIGH |
| **A10:2021** – SSRF | PARTIAL | HIGH-05 (URL Validation) | HIGH |

**Overall OWASP Compliance:** 40% (Early Development Phase)

---

## Compliance Summary

### Security Checklist Status (SECURITY_CHECKLIST.md)

#### Authentication & Session Management
- [x] Password hashing with bcrypt cost 12
- [ ] **Password policy enforced (12 chars min)** - CRITICAL-06
- [x] Account lockout after 5 failed attempts
- [x] JWT token expiry (15 min / 7 days)
- [ ] **Token storage (HttpOnly cookies)** - CRITICAL-01
- [ ] **Token revocation on logout** - CRITICAL-05
- [ ] **Session timeout enforcement** - HIGH-07
- [ ] **Password history** - HIGH-08

**Status:** 37.5% Complete

#### Input Validation & Sanitization
- [x] Server-side validation with Pydantic
- [x] SQL injection prevention (SQLAlchemy ORM)
- [ ] **File upload validation** - HIGH-01
- [ ] **URL validation** - HIGH-05
- [x] XSS prevention (React auto-escaping)
- [ ] **CSP headers** - CRITICAL-02

**Status:** 50% Complete

#### API Security
- [x] JWT authentication on protected endpoints
- [x] Role-based access control (implemented)
- [ ] **Rate limiting** - CRITICAL-03
- [ ] **CSRF protection** - CRITICAL-04
- [ ] **CORS (explicit whitelist)** - HIGH-03
- [x] Error handling (no stack traces)

**Status:** 50% Complete

#### Infrastructure Security
- [ ] **Security headers** - CRITICAL-02
- [x] CORS whitelist (config exists)
- [ ] **Secrets management** - HIGH-06
- [x] Logging (structure in place)
- [ ] **Audit logging** - HIGH-02

**Status:** 40% Complete

#### Monitoring & Logging
- [x] Logging configuration
- [ ] **Audit trail** - HIGH-02
- [ ] **Security monitoring** - Not implemented
- [ ] **Email notifications** - MEDIUM-02
- [ ] **Log sensitive data protection** - Partially implemented

**Status:** 20% Complete

**Overall Checklist Compliance:** 39.5%

---

## Testing Recommendations

### Security Testing Plan

#### 1. Authentication Testing
```bash
# Test SQL injection in login
curl -X POST http://localhost:8000/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"admin@test.com'\'' OR 1=1--","password":"any"}'

# Expected: 401 Unauthorized (not 500 error)

# Test account lockout
for i in {1..6}; do
  curl -X POST http://localhost:8000/api/v1/auth/login \
    -H "Content-Type: application/json" \
    -d '{"email":"test@test.com","password":"wrong"}'
done

# Expected: 6th request returns 423 Locked

# Test weak password
curl -X POST http://localhost:8000/api/v1/users \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer TOKEN" \
  -d '{"email":"test@test.com","password":"123","full_name":"Test"}'

# Expected: 422 Validation Error (password too short)
```

#### 2. Authorization Testing
```bash
# Test accessing admin endpoint without token
curl http://localhost:8000/api/v1/admin/users

# Expected: 401 Unauthorized

# Test accessing with regular user token
curl -H "Authorization: Bearer <regular_user_token>" \
  http://localhost:8000/api/v1/admin/users

# Expected: 403 Forbidden
```

#### 3. XSS Testing
```bash
# Test XSS in team member creation
curl -X POST http://localhost:8000/api/v1/team-members \
  -H "Authorization: Bearer TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"full_name":"<script>alert(1)</script>","role":"QA"}'

# Expected: Data stored, but rendered safely (script tags escaped)
```

#### 4. File Upload Testing
```bash
# Test oversized file
curl -X POST http://localhost:8000/api/v1/upload \
  -H "Authorization: Bearer TOKEN" \
  -F "file=@large_file.bin" \
  -F "type=document"

# Expected: 400 File too large

# Test malicious file type
curl -X POST http://localhost:8000/api/v1/upload \
  -H "Authorization: Bearer TOKEN" \
  -F "file=@malicious.php" \
  -F "type=document"

# Expected: 400 File type not allowed

# Test path traversal
curl -X POST http://localhost:8000/api/v1/upload \
  -H "Authorization: Bearer TOKEN" \
  -F "file=@test.pdf;filename=../../../etc/passwd" \
  -F "type=document"

# Expected: File stored with UUID, not original name
```

#### 5. Automated Security Scanning
```bash
# OWASP ZAP scan
docker run -t owasp/zap2docker-stable zap-baseline.py \
  -t http://localhost:8000/api/v1/docs

# Bandit (Python security linter)
cd backend
uv pip install bandit
bandit -r app/

# npm audit
cd frontend
npm audit

# Safety (Python dependency checker)
cd backend
uv pip install safety
safety check
```

---

## Remediation Priority Plan

### Phase 1: Critical Fixes (Before Production) - Week 1

1. **CRITICAL-01**: Implement HttpOnly cookie storage for refresh tokens
2. **CRITICAL-02**: Add security headers middleware
3. **CRITICAL-03**: Implement rate limiting middleware
4. **CRITICAL-04**: Add CSRF protection
5. **CRITICAL-05**: Implement JWT token blacklist (Redis)
6. **CRITICAL-06**: Increase password minimum length to 12

**Estimated Effort:** 20-25 hours  
**Blockers:** Redis infrastructure for token blacklist

---

### Phase 2: High Priority (Before Feature Launch) - Week 2

1. **HIGH-01**: Implement secure file upload endpoints
2. **HIGH-02**: Complete audit logging implementation
3. **HIGH-03**: Fix CORS configuration (explicit whitelist)
4. **HIGH-04**: Implement password reset flow
5. **HIGH-05**: Add URL validation and sanitization
6. **HIGH-06**: Set up secrets management (AWS Secrets Manager)
7. **HIGH-07**: Enforce session timeout
8. **HIGH-08**: Implement password history tracking

**Estimated Effort:** 30-35 hours  
**Blockers:** Secrets management infrastructure, Email service setup

---

### Phase 3: Medium Priority (Quality) - Week 3

1. **MEDIUM-01**: Update to timezone-aware datetime
2. **MEDIUM-02**: Implement email notifications
3. **MEDIUM-03**: Improve error handling for production
4. **MEDIUM-04**: Add IP/User Agent logging
5. **MEDIUM-05**: Sync frontend/backend validation

**Estimated Effort:** 15-20 hours

---

### Phase 4: Low Priority & Info (Hardening) - Ongoing

1. **LOW-01**: API versioning configuration
2. **LOW-02**: Request ID tracing
3. **LOW-03**: Adjust Axios timeouts
4. **INFO-01**: Set up dependency scanning
5. **INFO-02**: Create security test suite

**Estimated Effort:** 10-15 hours

---

## Sign-Off Criteria

### Pre-Production Security Requirements

**MUST HAVE (Blocking):**
- [ ] All CRITICAL vulnerabilities resolved
- [ ] All HIGH vulnerabilities resolved or accepted risk documented
- [ ] Security headers implemented and verified
- [ ] Rate limiting functional on auth endpoints
- [ ] CSRF protection enabled
- [ ] Token storage secure (HttpOnly cookies or in-memory)
- [ ] Audit logging functional
- [ ] File upload security implemented (if feature enabled)
- [ ] Password policy enforced (12 chars min)
- [ ] Secrets management configured for production
- [ ] SSL/TLS certificate installed and HTTPS enforced
- [ ] Penetration test completed with no critical findings
- [ ] Security code review completed

**SHOULD HAVE (Recommended):**
- [ ] Email notifications on security events
- [ ] Session timeout enforced
- [ ] Password history tracking
- [ ] Dependency vulnerability scan clean
- [ ] Security tests passing
- [ ] Monitoring and alerting configured

**NICE TO HAVE (Optional):**
- [ ] Request ID tracing
- [ ] Advanced threat detection
- [ ] WAF (Web Application Firewall) configured
- [ ] DDoS protection
- [ ] Security training for team completed

---

## Tools & Resources

### Recommended Security Tools

**Development:**
- **Bandit**: Python static security analyzer
- **Safety**: Python dependency vulnerability scanner
- **npm audit**: JavaScript dependency checker
- **ESLint security plugins**: Frontend security linting
- **pre-commit hooks**: Automated security checks

**Testing:**
- **OWASP ZAP**: Automated security scanner
- **Burp Suite Community**: Manual penetration testing
- **Postman**: API security testing
- **pytest-security**: Python security tests
- **Playwright**: E2E security testing

**Production:**
- **AWS WAF**: Web Application Firewall
- **CloudFlare**: DDoS protection
- **Sentry**: Error tracking (sanitize sensitive data)
- **DataDog / New Relic**: Security monitoring
- **AWS GuardDuty**: Threat detection

### Security Monitoring Checklist

**Daily:**
- [ ] Review failed login attempts
- [ ] Check for unusual API access patterns
- [ ] Monitor error rates

**Weekly:**
- [ ] Review audit logs
- [ ] Check for new CVEs in dependencies
- [ ] Review security alerts

**Monthly:**
- [ ] Rotate secrets and API keys
- [ ] Update dependencies
- [ ] Review user access permissions
- [ ] Security training refresher

**Quarterly:**
- [ ] Penetration testing
- [ ] Security audit
- [ ] Disaster recovery drill
- [ ] Review and update security policies

---

## Conclusion

The QA Team Portal has a solid foundation for security with strong password hashing, SQLAlchemy ORM preventing SQL injection, and Pydantic input validation. However, several **critical security gaps** must be addressed before production deployment:

**Critical Issues:**
1. JWT tokens in localStorage expose application to XSS attacks
2. Missing security headers leave application vulnerable to various attacks
3. No rate limiting allows brute force attacks
4. No CSRF protection on state-changing operations
5. Lack of token revocation mechanism
6. Weak password policy (8 chars instead of 12)

**Immediate Action Required:**
- Implement all 6 CRITICAL fixes within 1 week
- Address HIGH-priority issues within 2 weeks
- Set up security monitoring and testing
- Schedule penetration test before production launch

**Current Security Maturity:** Development (Level 2 of 5)  
**Target Security Maturity:** Production-Ready (Level 4 of 5)

**Estimated Time to Production-Ready:** 3-4 weeks with dedicated security focus

---

**Report Generated:** 2025-11-01  
**Next Review:** After Phase 1 completion  
**Contact:** Security Team Lead

**Appendix:**
- A: OWASP Top 10 2021 Reference
- B: Security Testing Scripts
- C: Deployment Security Checklist
- D: Incident Response Plan Template

