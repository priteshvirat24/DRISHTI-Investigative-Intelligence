"""
DRISHTI Hypothesis & Reasoning Engine Models
"""

from __future__ import annotations

import uuid
from datetime import datetime
from typing import List, Optional

from sqlalchemy import DateTime, Enum, Float, ForeignKey, String, Text
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.enums import (
    CasePriority,
    HypothesisStatus,
    HypothesisType,
    RecommendedActionType,
)
from app.models.base import BaseModel


class Hypothesis(BaseModel):
    __tablename__ = "hypotheses"

    hypothesis_type: Mapped[HypothesisType] = mapped_column(
        Enum(HypothesisType), index=True, nullable=False
    )
    title: Mapped[str] = mapped_column(String(500), nullable=False)
    description: Mapped[str] = mapped_column(Text, nullable=False)

    confidence_score: Mapped[float] = mapped_column(Float, index=True, nullable=False)
    reasoning_chain: Mapped[list] = mapped_column(JSONB, default=list, nullable=False)
    data_sources: Mapped[list] = mapped_column(JSONB, default=list, nullable=False)
    unknowns: Mapped[list] = mapped_column(JSONB, default=list, nullable=False)

    status: Mapped[HypothesisStatus] = mapped_column(
        Enum(HypothesisStatus), default=HypothesisStatus.PENDING, index=True, nullable=False
    )
    priority: Mapped[CasePriority] = mapped_column(
        Enum(CasePriority), default=CasePriority.MEDIUM, index=True, nullable=False
    )

    reviewed_by_id: Mapped[Optional[uuid.UUID]] = mapped_column(
        UUID(as_uuid=True), ForeignKey("officers.id"), nullable=True, index=True
    )
    reviewed_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    review_notes: Mapped[Optional[str]] = mapped_column(Text, nullable=True)

    related_case_ids: Mapped[list] = mapped_column(JSONB, default=list, nullable=False)
    related_person_ids: Mapped[list] = mapped_column(JSONB, default=list, nullable=False)

    generated_by_engine: Mapped[str] = mapped_column(String(100), nullable=False)
    generation_metadata: Mapped[dict] = mapped_column(JSONB, default=dict, nullable=False)

    supporting_evidence: Mapped[List[SupportingEvidence]] = relationship(
        "SupportingEvidence", back_populates="hypothesis", cascade="all, delete-orphan"
    )
    contradictions: Mapped[List[Contradiction]] = relationship(
        "Contradiction", back_populates="hypothesis", cascade="all, delete-orphan"
    )
    recommended_actions: Mapped[List[RecommendedAction]] = relationship(
        "RecommendedAction", back_populates="hypothesis", cascade="all, delete-orphan"
    )


class SupportingEvidence(BaseModel):
    __tablename__ = "supporting_evidence"

    hypothesis_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("hypotheses.id"), nullable=False, index=True
    )
    evidence_type: Mapped[str] = mapped_column(String(100), nullable=False)
    description: Mapped[str] = mapped_column(Text, nullable=False)
    source_entity_type: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    source_entity_id: Mapped[Optional[uuid.UUID]] = mapped_column(UUID(as_uuid=True), nullable=True)
    weight: Mapped[float] = mapped_column(Float, default=1.0, nullable=False)
    raw_data: Mapped[dict] = mapped_column(JSONB, default=dict, nullable=False)

    hypothesis: Mapped[Hypothesis] = relationship("Hypothesis", back_populates="supporting_evidence")


class Contradiction(BaseModel):
    __tablename__ = "contradictions"

    hypothesis_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("hypotheses.id"), nullable=False, index=True
    )
    description: Mapped[str] = mapped_column(Text, nullable=False)
    source_entity_type: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    source_entity_id: Mapped[Optional[uuid.UUID]] = mapped_column(UUID(as_uuid=True), nullable=True)
    weight: Mapped[float] = mapped_column(Float, default=1.0, nullable=False)
    raw_data: Mapped[dict] = mapped_column(JSONB, default=dict, nullable=False)

    hypothesis: Mapped[Hypothesis] = relationship("Hypothesis", back_populates="contradictions")


class RecommendedAction(BaseModel):
    __tablename__ = "recommended_actions"

    hypothesis_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("hypotheses.id"), nullable=False, index=True
    )
    action_type: Mapped[RecommendedActionType] = mapped_column(
        Enum(RecommendedActionType), default=RecommendedActionType.CROSS_CHECK_RECORDS, nullable=False
    )
    description: Mapped[str] = mapped_column(Text, nullable=False)
    priority: Mapped[CasePriority] = mapped_column(Enum(CasePriority), default=CasePriority.MEDIUM, nullable=False)
    estimated_effort: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)

    hypothesis: Mapped[Hypothesis] = relationship("Hypothesis", back_populates="recommended_actions")
