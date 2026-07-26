"""
DRISHTI Crime Model
"""

from __future__ import annotations

import uuid
from datetime import datetime
from typing import Optional

from sqlalchemy import DateTime, Enum, ForeignKey, Numeric, String, Text
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import Mapped, mapped_column

from app.core.enums import CrimeCategory, CrimeSeverity, CrimeStatus, TimePrecision
from app.models.base import BaseModel


class Crime(BaseModel):
    __tablename__ = "crimes"

    case_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("cases.id"), nullable=False, index=True
    )

    crime_type: Mapped[str] = mapped_column(String(100), index=True, nullable=False)
    ipc_sections: Mapped[list] = mapped_column(JSONB, default=list, nullable=False)
    crime_category: Mapped[CrimeCategory] = mapped_column(
        Enum(CrimeCategory), default=CrimeCategory.OTHER, index=True, nullable=False
    )
    severity: Mapped[CrimeSeverity] = mapped_column(
        Enum(CrimeSeverity), default=CrimeSeverity.MODERATE, index=True, nullable=False
    )

    modus_operandi: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    modus_operandi_codes: Mapped[list] = mapped_column(JSONB, default=list, nullable=False)

    occurred_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), index=True, nullable=True)
    occurred_at_precision: Mapped[TimePrecision] = mapped_column(
        Enum(TimePrecision), default=TimePrecision.EXACT, nullable=False
    )
    discovered_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)

    location_id: Mapped[Optional[uuid.UUID]] = mapped_column(
        UUID(as_uuid=True), ForeignKey("locations.id"), nullable=True, index=True
    )
    status: Mapped[CrimeStatus] = mapped_column(
        Enum(CrimeStatus), default=CrimeStatus.REPORTED, index=True, nullable=False
    )

    property_stolen_value: Mapped[Optional[float]] = mapped_column(Numeric(12, 2), nullable=True)
    property_recovered_value: Mapped[Optional[float]] = mapped_column(Numeric(12, 2), nullable=True)
    metadata_json: Mapped[dict] = mapped_column("metadata", JSONB, default=dict, nullable=False)
