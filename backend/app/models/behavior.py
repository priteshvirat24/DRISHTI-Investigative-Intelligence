"""
DRISHTI Behavior Signature Model
"""

from __future__ import annotations

import uuid
from datetime import datetime
from typing import Optional

from pgvector.sqlalchemy import Vector
from sqlalchemy import DateTime, Enum, Float, ForeignKey, Text
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import Mapped, mapped_column

from app.core.enums import BehaviorSignatureType
from app.models.base import BaseModel


class BehaviorSignature(BaseModel):
    __tablename__ = "behavior_signatures"

    person_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("persons.id"), nullable=False, index=True
    )
    signature_type: Mapped[BehaviorSignatureType] = mapped_column(
        Enum(BehaviorSignatureType), nullable=False
    )
    description: Mapped[str] = mapped_column(Text, nullable=False)

    coded_features: Mapped[dict] = mapped_column(JSONB, default=dict, nullable=False)
    embedding: Mapped[Optional[list]] = mapped_column(Vector(384), nullable=True)

    cases_observed: Mapped[list] = mapped_column(JSONB, default=list, nullable=False)
    first_observed: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=datetime.utcnow, nullable=False)
    last_observed: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=datetime.utcnow, nullable=False)
    confidence: Mapped[float] = mapped_column(Float, default=1.0, nullable=False)
