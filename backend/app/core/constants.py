"""
DRISHTI Core Constants
"""

from __future__ import annotations

# ── System Metadata ──────────────────────────────────────────
SYSTEM_NAME = "DRISHTI"
SYSTEM_LONG_NAME = "Investigative Intelligence Operating System"
SYSTEM_VERSION = "0.1.0"
DEFAULT_DISTRICT = "Bengaluru Urban"

# ── Confidence Thresholds ────────────────────────────────────
CONFIDENCE_THRESHOLD_VERY_HIGH = 0.90
CONFIDENCE_THRESHOLD_HIGH = 0.75
CONFIDENCE_THRESHOLD_MEDIUM = 0.50
CONFIDENCE_THRESHOLD_LOW = 0.25

ENTITY_RESOLUTION_AUTO_MERGE_THRESHOLD = 0.88
ENTITY_RESOLUTION_REVIEW_THRESHOLD = 0.65

# ── Kafka Topics ─────────────────────────────────────────────
TOPIC_FIR_EVENTS = "drishti.fir.events"
TOPIC_CASE_EVENTS = "drishti.case.events"
TOPIC_PERSON_EVENTS = "drishti.person.events"
TOPIC_EVIDENCE_EVENTS = "drishti.evidence.events"
TOPIC_HYPOTHESIS_EVENTS = "drishti.hypothesis.events"
TOPIC_IDENTITY_EVENTS = "drishti.identity.events"
TOPIC_INVESTIGATION_EVENTS = "drishti.investigation.events"
TOPIC_NOTIFICATION_EVENTS = "drishti.notification.events"
TOPIC_SYSTEM_EVENTS = "drishti.system.events"

# ── Security & Auditing ──────────────────────────────────────
MAX_LOGIN_ATTEMPTS = 5
TOKEN_HEADER_NAME = "Authorization"
TOKEN_PREFIX = "Bearer "
