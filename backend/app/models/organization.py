"""
DRISHTI Organization / Gang Model
"""

from __future__ import annotations

from datetime import datetime
from typing import Optional

from sqlalchemy import Boolean, DateTime, Enum, Integer, String
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from app.core.enums import OrganizationType, ThreatLevel
from app.models.base import BaseModel


class Organization(BaseModel):
    __tablename__ = "organizations"

    name: Mapped[str] = mapped_column(String(500), index=True, nullable=False)
    aliases: Mapped[list] = mapped_column(JSONB, default=list, nullable=False)
    type: Mapped[OrganizationType] = mapped_column(
        Enum(OrganizationType), default=OrganizationType.GANG, index=True, nullable=False
    )
    district_ids: Mapped[list] = mapped_column(JSONB, default=list, nullable=False)

    estimated_members: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    threat_level: Mapped[ThreatLevel] = mapped_column(
        Enum(ThreatLevel), default=ThreatLevel.MEDIUM, index=True, nullable=False
    )
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)

    first_known_activity: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    last_known_activity: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
