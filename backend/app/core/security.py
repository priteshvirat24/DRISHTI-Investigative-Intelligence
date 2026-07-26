from fastapi import HTTPException, Security, status
from fastapi.security import APIKeyHeader
from enum import Enum
from typing import List

api_key_header = APIKeyHeader(name="X-API-Key", auto_error=False)

class Role(str, Enum):
    OFFICER = "officer"
    SUPERVISOR = "supervisor"
    ADMIN = "admin"

import os

# Load API keys from environment (e.g., DEMO_API_KEY=key-officer-123:officer)
# Fallback for local dev if not set
DEFAULT_KEYS = {
    "key-demo-123": {"username": "demo_officer", "role": Role.OFFICER, "district": "ALL"},
    "key-admin-789": {"username": "admin_system", "role": Role.ADMIN, "district": "ALL"}
}

def get_allowed_users():
    keys_env = os.environ.get("ALLOWED_API_KEYS")
    if not keys_env:
        return DEFAULT_KEYS
    
    users = {}
    for entry in keys_env.split(","):
        if ":" in entry:
            key, role_str = entry.split(":")
            role = Role(role_str) if role_str in [r.value for r in Role] else Role.OFFICER
            users[key] = {"username": f"user_{key[:4]}", "role": role, "district": "ALL"}
    return users

ALLOWED_USERS = get_allowed_users()

def get_current_user(api_key: str = Security(api_key_header)):
    if not api_key:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Missing API Key",
        )
    user = ALLOWED_USERS.get(api_key)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid API Key",
        )
    return user

def require_roles(allowed_roles: List[Role]):
    def role_checker(user: dict = Security(get_current_user)):
        if user["role"] not in allowed_roles and user["role"] != Role.ADMIN:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Insufficient permissions for this action.",
            )
        return user
    return role_checker
