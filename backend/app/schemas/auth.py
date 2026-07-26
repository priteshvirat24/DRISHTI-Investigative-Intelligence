"""
DRISHTI Auth Schemas
"""

from __future__ import annotations

from typing import Optional
from uuid import UUID
from pydantic import BaseModel, EmailStr, Field

from app.core.enums import OfficerRank, OfficerRole


class LoginRequest(BaseModel):
    badge_number: str = Field(..., example="KSP-10492")
    password: str = Field(..., example="secure_pass")


class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "Bearer"
    expires_in: int


class OfficerProfile(BaseModel):
    id: UUID
    badge_number: str
    name: str
    rank: OfficerRank
    role: OfficerRole
    email: EmailStr
    station_id: Optional[UUID] = None
    district_id: Optional[UUID] = None

    class Config:
        from_attributes = True
