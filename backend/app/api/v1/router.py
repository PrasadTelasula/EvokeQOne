"""
API v1 router - aggregate all endpoint routers.
"""
from fastapi import APIRouter
from app.api.v1.endpoints import (
    audit_logs,
    auth,
    research,
    resources,
    team_members,
    tools,
    updates,
    upload,
)

api_router = APIRouter()

# Include authentication routes
api_router.include_router(auth.router, prefix="/auth", tags=["Authentication"])

# Include team members routes
api_router.include_router(team_members.router, prefix="/team-members", tags=["Team Members"])

# Include updates/announcements routes
api_router.include_router(updates.router, prefix="/updates", tags=["Updates"])

# Include tools routes
api_router.include_router(tools.router, prefix="/tools", tags=["Tools"])

# Include resources routes
api_router.include_router(resources.router, prefix="/resources", tags=["Resources"])

# Include research routes
api_router.include_router(research.router, prefix="/research", tags=["Research"])

# Include audit logs routes
api_router.include_router(audit_logs.router, prefix="/audit-logs", tags=["Audit Logs"])

# Include upload routes
api_router.include_router(upload.router, prefix="/upload", tags=["File Upload"])
