---
description: Generate, update, or view project documentation
argument-hint: <action> [target] [options]
allowed-tools: Read, Write, Edit, Bash, Glob, Grep
---

Generate, update, or view project documentation.

**Actions:** api | component | architecture | readme | all

**Usage:**
- `/docs api` - Generate API documentation
- `/docs component TeamCard` - Document component
- `/docs architecture` - Update architecture docs
- `/docs readme backend` - Update README
- `/docs all` - Generate all documentation

**Arguments:** $ARGUMENTS

Based on the action:

1. **api** - API documentation:
   - Generate from FastAPI OpenAPI spec
   - Export: `curl http://localhost:8000/api/v1/openapi.json > docs/api/openapi.json`
   - Create markdown documentation
   - Add usage examples with curl
   - Document authentication
   - Document error codes
   - Save to `docs/api/API_DOCUMENTATION.md`

2. **component** - Component documentation:
   - Document props and types
   - Add usage examples
   - Show variants/states
   - Add accessibility notes
   - Screenshot or code preview
   - Save to component file or storybook

3. **architecture** - Architecture documentation:
   - Update system architecture diagram
   - Document data flow
   - Explain design decisions
   - Show component relationships
   - Update `docs/technical/ARCHITECTURE.md`

4. **readme** - Update README:
   - Update project overview
   - Update setup instructions
   - Add/update features list
   - Update tech stack
   - Add badges (build, coverage, version)
   - Target: backend, frontend, or root

5. **all** - Generate all docs:
   - API documentation
   - Architecture docs
   - README files
   - Deployment guide
   - User manuals
   - Generate doc index

**Auto-generate from code:**

Backend docstrings:
```python
def get_team_members(
    db: Session = Depends(get_db),
    skip: int = 0,
    limit: int = 100
) -> List[TeamMemberResponse]:
    """
    Retrieve team members with pagination.

    Args:
        db: Database session
        skip: Number of records to skip (default: 0)
        limit: Maximum records to return (default: 100)

    Returns:
        List of team member objects

    Example:
        ```bash
        curl http://localhost:8000/api/v1/team-members?skip=0&limit=10
        ```
    """
```

Component JSDoc:
```typescript
/**
 * Displays team member information with profile photo
 *
 * @component
 * @param {TeamMember} member - Team member data
 * @param {function} onEdit - Edit callback function
 *
 * @example
 * <TeamMemberCard
 *   member={teamMember}
 *   onEdit={(id) => console.log(id)}
 * />
 */
```

Check existing docs in `docs/` directory for format.

Report what documentation was generated/updated.
