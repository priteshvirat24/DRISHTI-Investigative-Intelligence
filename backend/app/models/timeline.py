"""
DRISHTI Timeline Event Model
"""

from __future__ import annotations

import uuid
from datetime import datetime
from typing import Optional

from sqlalchemy import Boolean, DateTime, Enum, ForeignKey, String, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column

from app.core.enums import TimePrecision, TimelineEventType
from app.models.base import BaseModel


class TimelineEvent(BaseModel):
    __tablename__ = "timeline_events"

    case_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("cases.id"), nullable=False, index=True
    )
    event_type: Mapped[TimelineEventType] = mapped_column(
        Enum(TimelineEventType), default=TimelineEventType.CRIME, index=True, nullable=False
    )
    title: Mapped[str] = mapped_column(String(500), nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)

    occurred_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), index=True, nullable=False
    )
    precision: Mapped[TimePrecision] = mapped_column(
        Enum(TimePrecision), default=TimePrecision.EXACT, nullable=False
    )

    source_entity_type: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    source_entity_id: Mapped[Optional[uuid.UUID]] = mapped_column(UUID(as_uuid=True), nullable=True)

    is_anomalous: Mapped[bool] = mapped_column(Boolean, default=False, index=True, nullable=False)
    anomaly_reason: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
