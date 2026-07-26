"""
DRISHTI Person & Alias Models
"""

from __future__ import annotations

import uuid
from datetime import date
from typing import List, Optional

from sqlalchemy import Boolean, Date, Enum, Float, ForeignKey, Integer, String
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.enums import AliasType, Gender
from app.models.base import BaseModel


class Person(BaseModel):
    __tablename__ = "persons"

    canonical_name: Mapped[str] = mapped_column(String(500), index=True, nullable=False)
    canonical_name_local: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)

    gender: Mapped[Gender] = mapped_column(Enum(Gender), default=Gender.UNKNOWN, nullable=False)
    date_of_birth: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    approximate_age: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    age_as_of_date: Mapped[Optional[date]] = mapped_column(Date, nullable=True)

    father_name: Mapped[Optional[str]] = mapped_column(String(500), index=True, nullable=True)
    mother_name: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)

    national_id: Mapped[Optional[str]] = mapped_column(String(100), unique=True, nullable=True)
    voter_id: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    passport_number: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)

    physical_description: Mapped[dict] = mapped_column(JSONB, default=dict, nullable=False)
    photo_urls: Mapped[list] = mapped_column(JSONB, default=list, nullable=False)

    risk_score: Mapped[float] = mapped_column(Float, default=0.0, index=True, nullable=False)
    entity_resolution_cluster: Mapped[Optional[uuid.UUID]] = mapped_column(
        UUID(as_uuid=True), index=True, nullable=True
    )
    is_resolved: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    confidence_score: Mapped[float] = mapped_column(Float, default=1.0, nullable=False)
    metadata_json: Mapped[dict] = mapped_column("metadata", JSONB, default=dict, nullable=False)

    aliases: Mapped[List[Alias]] = relationship("Alias", back_populates="person", cascade="all, delete-orphan")


class Alias(BaseModel):
    __tablename__ = "aliases"

    person_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("persons.id"), nullable=False, index=True
    )
    alias_name: Mapped[str] = mapped_column(String(500), index=True, nullable=False)
    alias_name_local: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    alias_type: Mapped[AliasType] = mapped_column(
        Enum(AliasType), default=AliasType.SPELLING_VARIANT, nullable=False
    )
    source_fir_id: Mapped[Optional[uuid.UUID]] = mapped_column(UUID(as_uuid=True), nullable=True)
    confidence: Mapped[float] = mapped_column(Float, default=1.0, nullable=False)
    is_verified: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)

    person: Mapped[Person] = relationship("Person", back_populates="aliases")
