"""
DRISHTI FIR API Routes
"""

from __future__ import annotations

import uuid
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.api.dependencies import get_current_user, get_db
from app.models.officer import District, Station
from app.pipelines.ingestion.fir_pipeline import FIRIngestionPipeline
from app.schemas.case import FIRCreateSchema, FIRReadSchema
from app.schemas.common import APIEnvelope

router = APIRouter(prefix="/firs", tags=["FIR Ingestion"])


@router.post("", response_model=APIEnvelope[FIRReadSchema])
async def ingest_fir(
    req: FIRCreateSchema,
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    # Fetch default district & station
    d_stmt = select(District).limit(1)
    d_res = await db.execute(d_stmt)
    district = d_res.scalar_one_or_none()

    s_stmt = select(Station).limit(1)
    s_res = await db.execute(s_stmt)
    station = s_res.scalar_one_or_none()

    if not district or not station:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="System missing district or station data.",
        )

    pipeline = FIRIngestionPipeline(db)
    fir = await pipeline.process_fir(
        fir_number=req.fir_number,
        raw_text=req.original_text,
        district_id=district.id,
        station_id=station.id,
    )

    return APIEnvelope(data=FIRReadSchema.model_validate(fir))
