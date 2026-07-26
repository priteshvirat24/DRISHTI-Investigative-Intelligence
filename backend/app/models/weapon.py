"""
DRISHTI Weapon Model
"""

from __future__ import annotations

import uuid
from typing import Optional

from sqlalchemy import Boolean, Enum, ForeignKey, String, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column

from app.core.enums import WeaponStatus, WeaponType
from app.models.base import BaseModel


class Weapon(BaseModel):
    __tablename__ = "weapons"

    weapon_type: Mapped[WeaponType] = mapped_column(
        Enum(WeaponType), default=WeaponType.FIREARM, index=True, nullable=False
    )
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    serial_number: Mapped[Optional[str]] = mapped_column(String(100), index=True, nullable=True)

    is_licensed: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    license_holder_id: Mapped[Optional[uuid.UUID]] = mapped_column(
        UUID(as_uuid=True), ForeignKey("persons.id"), nullable=True, index=True
    )
    status: Mapped[WeaponStatus] = mapped_column(
        Enum(WeaponStatus), default=WeaponStatus.AT_LARGE, nullable=False
    )
