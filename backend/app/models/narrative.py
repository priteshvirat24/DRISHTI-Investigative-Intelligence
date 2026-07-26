"""
DRISHTI Narrative Model
"""

from __future__ import annotations

import uuid
from typing import Optional

from pgvector.sqlalchemy import Vector
from sqlalchemy import Enum, ForeignKey, Integer, String, Text
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import Mapped, mapped_column

from app.core.enums import NarrativeSourceType
from app.models.base import BaseModel


class Narrative(BaseModel):
    __tablename__ = "narratives"

    source_type: Mapped[NarrativeSourceType] = mapped_column(
        Enum(NarrativeSourceType), default=NarrativeSourceType.FIR, nullable=False
    )
    source_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), index=True, nullable=False)
    case_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("cases.id"), nullable=False, index=True
    )

    original_text: Mapped[str] = mapped_column(Text, nullable=False)
    original_language: Mapped[str] = mapped_column(String(10), default="en", nullable=False)
    translated_text: Mapped[Optional[str]] = mapped_column(Text, nullable=True)

    chunk_index: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    embedding: Mapped[Optional[list]] = mapped_column(Vector(384), nullable=True)
    entities_extracted: Mapped[dict] = mapped_column(JSONB, default=dict, nullable=False)
