"""
DRISHTI Location Model
"""

from __future__ import annotations

import uuid
from typing import Optional

from geoalchemy2 import Geometry
from sqlalchemy import Enum, Float, ForeignKey, String, Text
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import Mapped, mapped_column

from app.core.enums import LocationType
from app.models.base import BaseModel


class Location(BaseModel):
    __tablename__ = "locations"

    name: Mapped[Optional[str]] = mapped_column(String(500), index=True, nullable=True)
    address: Mapped[Optional[str]] = mapped_column(Text, nullable=True)

    district_id: Mapped[Optional[uuid.UUID]] = mapped_column(
        UUID(as_uuid=True), ForeignKey("districts.id"), nullable=True, index=True
    )
    state: Mapped[str] = mapped_column(String(100), default="Karnataka", nullable=False)
    pincode: Mapped[Optional[str]] = mapped_column(String(10), index=True, nullable=True)

    coordinates: Mapped[Optional[str]] = mapped_column(
        Geometry(geometry_type="POINT", srid=4326), nullable=True
    )
    latitude: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    longitude: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    geocoding_confidence: Mapped[float] = mapped_column(Float, default=1.0, nullable=False)

    location_type: Mapped[LocationType] = mapped_column(
        Enum(LocationType), default=LocationType.CRIME_SCENE, index=True, nullable=False
    )
    metadata_json: Mapped[dict] = mapped_column("metadata", JSONB, default=dict, nullable=False)
