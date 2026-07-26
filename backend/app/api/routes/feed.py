"""
DRISHTI Feed API Routes — Proactive Discovery Briefing
"""

from __future__ import annotations

import uuid
from datetime import datetime
from typing import List
from fastapi import APIRouter, Depends
from pydantic import BaseModel

from app.api.dependencies import get_current_user
from app.schemas.common import APIEnvelope

router = APIRouter(prefix="/feed", tags=["Investigation Feed"])


class FeedItem(BaseModel):
    id: uuid.UUID
    title: str
    summary: str
    category: str
    confidence: float
    timestamp: datetime
    action_required: bool


@router.get("", response_model=APIEnvelope[List[FeedItem]])
async def get_investigation_feed(current_user: dict = Depends(get_current_user)):
    items = [
        FeedItem(
            id=uuid.uuid4(),
            title="Cross-District Identity Duplicate Surfaced",
            summary="Probabilistic entity resolution discovered identical suspect in Bengaluru & Mysuru cases.",
            category="IDENTITY_MATCH",
            confidence=0.88,
            timestamp=datetime.utcnow(),
            action_required=True,
        ),
        FeedItem(
            id=uuid.uuid4(),
            title="Serial MO Pattern: Nighttime ATM Gas-Cutting",
            summary="Crime DNA engine matched modus operandi across 3 cases in Hassan & Tumakuru.",
            category="SERIAL_PATTERN",
            confidence=0.91,
            timestamp=datetime.utcnow(),
            action_required=True,
        ),
    ]
    return APIEnvelope(data=items)
