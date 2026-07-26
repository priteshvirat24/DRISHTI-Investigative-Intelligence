"""
DRISHTI Case & FIR Schemas
"""

from __future__ import annotations

from datetime import datetime
from typing import List, Optional
from uuid import UUID
from pydantic import BaseModel, Field

from app.core.enums import CaseClassification, CasePriority, CaseStatus, FIRProcessingStatus, InvolvementRole


class FIRCreateSchema(BaseModel):
    fir_number: str
    original_text: str
    original_language: str = "kn"
    registered_at: Optional[datetime] = None
    district_name: Optional[str] = "Bengaluru Urban"
    station_name: Optional[str] = "Koramangala"


class FIRReadSchema(BaseModel):
    id: UUID
    fir_number: str
    case_id: UUID
    registered_at: datetime
    original_text: str
    original_language: str
    translated_text: Optional[str] = None
    summary: Optional[str] = None
    extracted_entities: dict
    ipc_sections: list
    processing_status: FIRProcessingStatus
    content_hash: str

    class Config:
        from_attributes = True


class CaseReadSchema(BaseModel):
    id: UUID
    case_number: str
    district_id: UUID
    station_id: UUID
    title: str
    status: CaseStatus
    priority: CasePriority
    classification: CaseClassification
    assigned_officer_id: Optional[UUID] = None
    opened_at: datetime
    closed_at: Optional[datetime] = None
    is_linked: bool
    linked_case_ids: list

    class Config:
        from_attributes = True
