"""
DRISHTI Common Pydantic Schemas
"""

from __future__ import annotations

from typing import Generic, List, Optional, TypeVar
from pydantic import BaseModel as PydanticBaseModel, Field

T = TypeVar("T")


class PaginationMeta(PydanticBaseModel):
    total: int = Field(..., description="Total count of matching records")
    page_size: int = Field(20, description="Items per page")
    cursor: Optional[str] = Field(None, description="Cursor for next page")
    has_more: bool = Field(False, description="Whether more records exist")


class APIEnvelope(PydanticBaseModel, Generic[T]):
    data: T
    meta: Optional[PaginationMeta] = None
    errors: List[dict] = Field(default_factory=list)


class FilterParams(PydanticBaseModel):
    limit: int = Field(20, ge=1, le=100)
    cursor: Optional[str] = None
    search: Optional[str] = None
    sort_by: Optional[str] = None
    sort_dir: str = Field("desc", regex="^(asc|desc)$")
