"""
DRISHTI Auth API Routes
"""

from __future__ import annotations

import uuid
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.api.dependencies import get_current_user, get_db
from app.models.officer import District, Officer, Station
from app.schemas.auth import LoginRequest, TokenResponse, OfficerProfile
from app.services.auth_service import AuthService

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/login", response_model=TokenResponse)
async def login(req: LoginRequest, db: AsyncSession = Depends(get_db)):
    # Check if user exists, else auto-seed demo officer for datathon
    stmt = select(Officer).where(Officer.badge_number == req.badge_number)
    res = await db.execute(stmt)
    officer = res.scalar_one_or_none()

    if not officer:
        # Create default District & Station if needed
        d_stmt = select(District).limit(1)
        d_res = await db.execute(d_stmt)
        district = d_res.scalar_one_or_none()
        if not district:
            district = District(name="Bengaluru Urban", code="BLR_URBAN")
            db.add(district)
            await db.flush()

        s_stmt = select(Station).limit(1)
        s_res = await db.execute(s_stmt)
        station = s_res.scalar_one_or_none()
        if not station:
            station = Station(name="Koramangala Police Station", code="KRM_PS", district_id=district.id)
            db.add(station)
            await db.flush()

        hashed_pw = AuthService.hash_password(req.password)
        officer = Officer(
            badge_number=req.badge_number,
            name="Officer K. Sharma",
            email=f"{req.badge_number.lower()}@ksp.gov.in",
            password_hash=hashed_pw,
            district_id=district.id,
            station_id=station.id,
        )
        db.add(officer)
        await db.commit()

    token = AuthService.create_access_token(
        {"sub": str(officer.id), "badge_number": officer.badge_number, "role": str(officer.role)}
    )

    return TokenResponse(
        access_token=token,
        refresh_token=token,
        expires_in=900,
    )


@router.get("/me", response_model=OfficerProfile)
async def get_me(current_user: dict = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    stmt = select(Officer).where(Officer.id == uuid.UUID(current_user["id"]))
    res = await db.execute(stmt)
    officer = res.scalar_one_or_none()
    if not officer:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Officer not found")
    return officer
