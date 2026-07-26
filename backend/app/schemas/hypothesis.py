"""
DRISHTI Hypothesis & Explainability Schemas
"""

from __future__ import annotations

from datetime import datetime
from typing import List, Optional
from uuid import UUID
from pydantic import BaseModel, Field

from app.core.enums import (
    CasePriority,
    HypothesisStatus,
    HypothesisType,
    RecommendedActionType,
)


class SupportingEvidenceSchema(BaseModel):
    description: str
    source: str
    weight: float = Field(..., ge=0.0, le=1.0)


class ContradictionSchema(BaseModel):
    description: str
    source: str
    weight: float = Field(..., ge=0.0, le=1.0)


class RecommendedActionSchema(BaseModel):
    action: RecommendedActionType
    description: str
    priority: CasePriority = CasePriority.MEDIUM


class HypothesisCardResponse(BaseModel):
    hypothesis_id: UUID
    title: str
    description: str
    type: HypothesisType
    confidence: float
    status: HypothesisStatus
    priority: CasePriority

    supporting_evidence: List[SupportingEvidenceSchema]
    contradictions: List[ContradictionSchema]
    data_sources: List[str]
    reasoning_chain: List[str]
    unknowns: List[str]
    recommended_actions: List[RecommendedActionSchema]

    related_case_ids: List[UUID]
    related_person_ids: List[UUID]

    generated_by_engine: str
    created_at: datetime

    class Config:
        from_attributes = True


class HypothesisReviewRequest(BaseModel):
    status: HypothesisStatus = Field(..., example=HypothesisStatus.APPROVED)
    review_notes: Optional[str] = None
