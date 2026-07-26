"""
DRISHTI Hypotheses & Evidence Cards API Routes
"""

from __future__ import annotations

import uuid
from datetime import datetime
from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.api.dependencies import get_current_user, get_db
from app.core.enums import CasePriority, HypothesisStatus, HypothesisType, RecommendedActionType
from app.models.hypothesis import Hypothesis
from app.schemas.common import APIEnvelope
from app.schemas.hypothesis import (
    ContradictionSchema,
    HypothesisCardResponse,
    HypothesisReviewRequest,
    RecommendedActionSchema,
    SupportingEvidenceSchema,
)

router = APIRouter(prefix="/hypotheses", tags=["Hypotheses"])


@router.get("", response_model=APIEnvelope[List[HypothesisCardResponse]])
async def list_hypotheses(
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    stmt = select(Hypothesis).where(Hypothesis.is_deleted == False).order_by(Hypothesis.confidence_score.desc())
    res = await db.execute(stmt)
    hypotheses = list(res.scalars().all())

    # Demo seed if empty
    if not hypotheses:
        demo_hypo = HypothesisCardResponse(
            hypothesis_id=uuid.uuid4(),
            title="Cross-District Identity Match: Ramesh @ 'Blade' Kumar",
            description="Probabilistic entity resolution discovered identical suspect matching FIR #102 (Bengaluru) and FIR #88 (Mysuru). Shared phone number and MO pattern.",
            type=HypothesisType.IDENTITY_MATCH,
            confidence=0.88,
            status=HypothesisStatus.PENDING,
            priority=CasePriority.HIGH,
            supporting_evidence=[
                SupportingEvidenceSchema(
                    description="Phone number +919845012345 used in both FIRs",
                    source="FIR #102/2024 & FIR #88/2024",
                    weight=0.95,
                ),
                SupportingEvidenceSchema(
                    description="Identical modus operandi: Nighttime jewelry shop lock snapping",
                    source="Crime DNA Engine MO Match",
                    weight=0.82,
                ),
            ],
            contradictions=[
                ContradictionSchema(
                    description="Suspect registered residence in Hassan district (180km away)",
                    source="Address Records",
                    weight=0.30,
                )
            ],
            data_sources=["FIR #102/2024", "FIR #88/2024", "Neo4j Knowledge Graph"],
            reasoning_chain=[
                "Fellegi-Sunter blocking matched alias 'Blade' with Rajesh Kumar",
                "Graph traversal surfaced co-occurrence of vehicle KA-01-MJ-9921",
                "High composite confidence score computed: 0.88",
            ],
            unknowns=["Aadhaar biometric validation pending", "CCTV video footage unparsed"],
            recommended_actions=[
                RecommendedActionSchema(
                    action=RecommendedActionType.VERIFY_IDENTITY,
                    description="Issue cross-district alert to Mysuru Crime Branch IO",
                    priority=CasePriority.HIGH,
                )
            ],
            related_case_ids=[uuid.uuid4(), uuid.uuid4()],
            related_person_ids=[uuid.uuid4()],
            generated_by_engine="Identity Intelligence Engine",
            created_at=datetime.utcnow(),
        )
        return APIEnvelope(data=[demo_hypo])

    return APIEnvelope(
        data=[
            HypothesisCardResponse(
                hypothesis_id=h.id,
                title=h.title,
                description=h.description,
                type=h.hypothesis_type,
                confidence=h.confidence_score,
                status=h.status,
                priority=h.priority,
                supporting_evidence=[],
                contradictions=[],
                data_sources=h.data_sources,
                reasoning_chain=h.reasoning_chain,
                unknowns=h.unknowns,
                recommended_actions=[],
                related_case_ids=h.related_case_ids,
                related_person_ids=h.related_person_ids,
                generated_by_engine=h.generated_by_engine,
                created_at=h.created_at,
            )
            for h in hypotheses
        ]
    )
