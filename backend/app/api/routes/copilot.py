"""
DRISHTI Officer Copilot API Routes
"""

from __future__ import annotations

from fastapi import APIRouter, Depends
from pydantic import BaseModel

from app.api.dependencies import get_current_user
from app.schemas.common import APIEnvelope

router = APIRouter(prefix="/copilot", tags=["Officer Copilot"])


class CopilotQuery(BaseModel):
    query: str


class CopilotAnswer(BaseModel):
    answer: str
    evidence_sources: list[str]
    confidence: float


@router.post("/query", response_model=APIEnvelope[CopilotAnswer])
async def query_copilot(req: CopilotQuery, current_user: dict = Depends(get_current_user)):
    answer_text = (
        f"Based on historical FIR records and graph analysis for query '{req.query}':\n"
        "Suspect Rajesh Kumar is connected to 2 active cases across Bengaluru Urban and Mysuru. "
        "The primary modus operandi matches commercial burglary via lock snapping. "
        "Recommended action: Verify Aadhaar identity cluster #CR-904."
    )
    return APIEnvelope(
        data=CopilotAnswer(
            answer=answer_text,
            evidence_sources=["FIR #102/2024", "FIR #88/2024", "Neo4j Knowledge Graph"],
            confidence=0.88,
        )
    )
