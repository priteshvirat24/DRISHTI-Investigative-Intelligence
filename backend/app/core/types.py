"""
DRISHTI Type Definitions

NewType wrappers and type aliases for domain concepts.
Using newtypes prevents accidental mixing of UUIDs across entity types.
"""

from __future__ import annotations

from typing import NewType
from uuid import UUID

# ── Identity Types ───────────────────────────────────────────
PersonId = NewType("PersonId", UUID)
CaseId = NewType("CaseId", UUID)
FIRId = NewType("FIRId", UUID)
OfficerId = NewType("OfficerId", UUID)
EvidenceId = NewType("EvidenceId", UUID)
HypothesisId = NewType("HypothesisId", UUID)
LocationId = NewType("LocationId", UUID)
VehicleId = NewType("VehicleId", UUID)
WeaponId = NewType("WeaponId", UUID)
OrganizationId = NewType("OrganizationId", UUID)
PhoneNumberId = NewType("PhoneNumberId", UUID)
IMEIId = NewType("IMEIId", UUID)
InvestigationId = NewType("InvestigationId", UUID)
NarrativeId = NewType("NarrativeId", UUID)
TimelineEventId = NewType("TimelineEventId", UUID)
NotificationId = NewType("NotificationId", UUID)
AuditLogId = NewType("AuditLogId", UUID)
DomainEventId = NewType("DomainEventId", UUID)

# ── Scalar Types ─────────────────────────────────────────────
ConfidenceScore = NewType("ConfidenceScore", float)  # 0.0 – 1.0
EvidenceWeight = NewType("EvidenceWeight", float)    # 0.0 – 1.0
RiskScore = NewType("RiskScore", float)              # 0.0 – 1.0

# ── Coordinates ──────────────────────────────────────────────
Latitude = NewType("Latitude", float)   # -90.0 to 90.0
Longitude = NewType("Longitude", float) # -180.0 to 180.0

# ── Text Types ───────────────────────────────────────────────
LanguageCode = NewType("LanguageCode", str)  # ISO 639-1 code, e.g. "kn", "hi", "en"
ContentHash = NewType("ContentHash", str)    # SHA-256 hex digest
PhoneE164 = NewType("PhoneE164", str)        # E.164 format, e.g. "+919876543210"

# ── Embedding ────────────────────────────────────────────────
from typing import Sequence
EmbeddingVector = Sequence[float]  # Dense embedding vector
