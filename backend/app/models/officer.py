"""
DRISHTI District, Station, Officer Models
"""

from __future__ import annotations

import uuid
from datetime import datetime
from typing import TYPE_CHECKING, List, Optional

from sqlalchemy import Boolean, DateTime, Enum, ForeignKey, String
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.enums import OfficerRank, OfficerRole
from app.models.base import BaseModel

if TYPE_CHECKING:
    from app.models.case import Case


class District(BaseModel):
    __tablename__ = "districts"

    name: Mapped[str] = mapped_column(String(200), unique=True, index=True, nullable=False)
    code: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    state: Mapped[str] = mapped_column(String(100), default="Karnataka", nullable=False)

    stations: Mapped[List[Station]] = relationship("Station", back_populates="district")


class Station(BaseModel):
    __tablename__ = "stations"

    name: Mapped[str] = mapped_column(String(200), index=True, nullable=False)
    code: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    district_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("districts.id"), nullable=False, index=True
    )
    address: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    phone: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)

    district: Mapped[District] = relationship("District", back_populates="stations")
    officers: Mapped[List[Officer]] = relationship("Officer", back_populates="station")


class Officer(BaseModel):
    __tablename__ = "officers"

    badge_number: Mapped[str] = mapped_column(String(50), unique=True, index=True, nullable=False)
    name: Mapped[str] = mapped_column(String(200), nullable=False)
    rank: Mapped[OfficerRank] = mapped_column(Enum(OfficerRank), default=OfficerRank.CONSTABLE, nullable=False)
    role: Mapped[OfficerRole] = mapped_column(Enum(OfficerRole), default=OfficerRole.OFFICER, nullable=False)

    station_id: Mapped[Optional[uuid.UUID]] = mapped_column(
        UUID(as_uuid=True), ForeignKey("stations.id"), nullable=True, index=True
    )
    district_id: Mapped[Optional[uuid.UUID]] = mapped_column(
        UUID(as_uuid=True), ForeignKey("districts.id"), nullable=True, index=True
    )

    email: Mapped[str] = mapped_column(String(200), unique=True, index=True, nullable=False)
    phone: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)

    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    last_login: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    permissions: Mapped[dict] = mapped_column(JSONB, default=dict, nullable=False)
    notification_preferences: Mapped[dict] = mapped_column(JSONB, default=dict, nullable=False)

    station: Mapped[Optional[Station]] = relationship("Station", back_populates="officers")
