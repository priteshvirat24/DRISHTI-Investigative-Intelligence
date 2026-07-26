from fastapi import Depends
from app.core.security import get_current_user, require_roles, Role

def get_officer(user: dict = Depends(require_roles([Role.OFFICER]))):
    """Dependency for officer-level access."""
    return user

def get_supervisor(user: dict = Depends(require_roles([Role.SUPERVISOR]))):
    """Dependency for supervisor-level access."""
    return user

def get_admin(user: dict = Depends(require_roles([Role.ADMIN]))):
    """Dependency for admin-level access."""
    return user
