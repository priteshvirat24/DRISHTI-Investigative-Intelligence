"""
DRISHTI Case, FIR, and CaseInvolvement Models
"""

from __future__ import annotations

import uuid
from datetime import datetime
from typing import TYPE_CHECKING, List, Optional

from sqlalchemy import Boolean, DateTime, Enum, ForeignKey, String, Text
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.enums import (
    CaseClassification,
    CasePriority,
    CaseStatus,
    FIRProcessingStatus,
    InvolvementRole,
)
from app.models.base import BaseModel

if TYPE_CHECKING:
    from app.models.officer import District, Officer, Station
    from app.models.person import Person


class Case(BaseModel):
    __tablename__ = "cases"

    case_number: Mapped[str] = mapped_column(String(100), unique=True, index=True, nullable=False)
    district_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("districts.id"), nullable=False, index=True
    )
    station_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("stations.id"), nullable=False, index=True
    )

    title: Mapped[str] = mapped_column(String(1000), nullable=False)
    status: Mapped[CaseStatus] = mapped_column(Enum(CaseStatus), default=CaseStatus.OPEN, index=True, nullable=False)
    priority: Mapped[CasePriority] = mapped_column(
        Enum(CasePriority), default=CasePriority.MEDIUM, index=True, nullable=False
    )
    classification: Mapped[CaseClassification] = mapped_column(
        Enum(CaseClassification), default=CaseClassification.NORMAL, nullable=False
    )

    assigned_officer_id: Mapped[Optional[uuid.UUID]] = mapped_column(
        UUID(as_uuid=True), ForeignKey("officers.id"), nullable=True, index=True
    )

    opened_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=datetime.utcnow, index=True, nullable=False
    )
    closed_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)

    is_linked: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    linked_case_ids: Mapped[list] = mapped_column(JSONB, default=list, nullable=False)
    metadata_json: Mapped[dict] = mapped_column("metadata", JSONB, default=dict, nullable=False)

    firs: Mapped[List[FIR]] = relationship("FIR", back_populates="case", cascade="all, delete-orphan")
    involvements: Mapped[List[CaseInvolvement]] = relationship("CaseInvolvement", back_populates="case")


class FIR(BaseModel):
    __tablename__ = "firs"

    fir_number: Mapped[str] = mapped_column(String(100), index=True, nullable=False)
    case_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("cases.id"), nullable=False, index=True)

    registered_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=datetime.utcnow, index=True, nullable=False
    )
    registered_by_id: Mapped[Optional[uuid.UUID]] = mapped_column(
        UUID(as_uuid=True), ForeignKey("officers.id"), nullable=True
    )
    complainant_id: Mapped[Optional[uuid.UUID]] = mapped_column(
        UUID(as_uuid=True), ForeignKey("persons.id"), nullable=True
    )

    original_text: Mapped[str] = mapped_column(Text, nullable=False)
    original_language: Mapped[str] = mapped_column(String(10), default="en", nullable=False)
    translated_text: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    summary: Mapped[Optional[str]] = mapped_column(Text, nullable=True)

    extracted_entities: Mapped[dict] = mapped_column(JSONB, default=dict, nullable=False)
    ipc_sections: Mapped[list] = mapped_column(JSONB, default=list, nullable=False)

    processing_status: Mapped[FIRProcessingStatus] = mapped_column(
        Enum(FIRProcessingStatus), default=FIRProcessingStatus.RAW, index=True, nullable=False
    )
    processing_errors: Mapped[list] = mapped_column(JSONB, default=list, nullable=False)
    content_hash: Mapped[str] = mapped_column(String(64), index=True, nullable=False)
    metadata_json: Mapped[dict] = mapped_column("metadata", JSONB, default=dict, nullable=False)

    case: Mapped[Case] = relationship("Case", back_populates="firs")


class CaseInvolvement(BaseModel):
    __tablename__ = "case_involvements"

    case_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("cases.id"), nullable=False, index=True
    )
    person_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("persons.id"), nullable=False, index=True
    )

    role: Mapped[InvolvementRole] = mapped_column(
        Enum(InvolvementRole), default=InvolvementRole.SUSPECT, index=True, nullable=False
    )
    involvement_date: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=datetime.utcnow, nullable=False)
    source_fir_id: Mapped[Optional[uuid.UUID]] = mapped_column(UUID(as_uuid=True), nullable=True)
    notes: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    is_primary: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)

    case: Mapped[Case] = relationship("Case", back_populates="involvements")
    person: Mapped[Person] = relationship("Person")
