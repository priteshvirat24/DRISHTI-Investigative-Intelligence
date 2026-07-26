"""
DRISHTI Cases API Routes
"""

from __future__ import annotations

import uuid
from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.api.dependencies import get_current_user, get_db
from app.models.case import Case
from app.schemas.case import CaseReadSchema
from app.schemas.common import APIEnvelope

router = APIRouter(prefix="/cases", tags=["Cases"])


@router.get("", response_model=APIEnvelope[List[CaseReadSchema]])
async def list_cases(
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    stmt = select(Case).where(Case.is_deleted == False).order_by(Case.created_at.desc())
    res = await db.execute(stmt)
    cases = list(res.scalars().all())
    return APIEnvelope(data=[CaseReadSchema.model_validate(c) for c in cases])


@router.get("/{case_id}", response_model=APIEnvelope[CaseReadSchema])
async def get_case(
    case_id: uuid.UUID,
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    stmt = select(Case).where(Case.id == case_id, Case.is_deleted == False)
    res = await db.execute(stmt)
    case = res.scalar_one_or_none()
    if not case:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Case not found")
    return APIEnvelope(data=CaseReadSchema.model_validate(case))
