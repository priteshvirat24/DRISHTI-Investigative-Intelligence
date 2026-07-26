"""
DRISHTI Enumerations

All enumerations used across the application. Centralized here to avoid
circular imports and ensure consistency. Every enum value is a string
for JSON serialization compatibility.
"""

from __future__ import annotations

from enum import StrEnum, unique


# ── Person ───────────────────────────────────────────────────


@unique
class Gender(StrEnum):
    MALE = "male"
    FEMALE = "female"
    OTHER = "other"
    UNKNOWN = "unknown"


@unique
class AliasType(StrEnum):
    SPELLING_VARIANT = "spelling_variant"
    NICKNAME = "nickname"
    FALSE_IDENTITY = "false_identity"
    TRANSLITERATION = "transliteration"
    ABBREVIATION = "abbreviation"


# ── Crime ────────────────────────────────────────────────────


@unique
class CrimeCategory(StrEnum):
    PERSON = "person"
    PROPERTY = "property"
    FINANCIAL = "financial"
    CYBER = "cyber"
    NARCOTIC = "narcotic"
    SEXUAL = "sexual"
    ORGANIZED = "organized"
    TERRORISM = "terrorism"
    DOMESTIC = "domestic"
    JUVENILE = "juvenile"
    TRAFFIC = "traffic"
    OTHER = "other"


@unique
class CrimeSeverity(StrEnum):
    PETTY = "petty"
    MODERATE = "moderate"
    SERIOUS = "serious"
    HEINOUS = "heinous"


@unique
class CrimeStatus(StrEnum):
    REPORTED = "reported"
    UNDER_INVESTIGATION = "under_investigation"
    CHARGESHEET_FILED = "chargesheet_filed"
    CONVICTED = "convicted"
    ACQUITTED = "acquitted"
    CLOSED = "closed"


@unique
class TimePrecision(StrEnum):
    EXACT = "exact"
    HOUR = "hour"
    DAY = "day"
    WEEK = "week"
    MONTH = "month"
    APPROXIMATE = "approximate"


# ── Case ─────────────────────────────────────────────────────


@unique
class CaseStatus(StrEnum):
    OPEN = "open"
    ACTIVE = "active"
    PENDING = "pending"
    CHARGESHEETED = "chargesheeted"
    CLOSED = "closed"
    REOPENED = "reopened"


@unique
class CasePriority(StrEnum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


@unique
class CaseClassification(StrEnum):
    NORMAL = "normal"
    SENSITIVE = "sensitive"
    CONFIDENTIAL = "confidential"


# ── FIR ──────────────────────────────────────────────────────


@unique
class FIRProcessingStatus(StrEnum):
    RAW = "raw"
    CLEANING = "cleaning"
    DETECTING_LANGUAGE = "detecting_language"
    TRANSLATING = "translating"
    EXTRACTING = "extracting"
    STRUCTURING = "structuring"
    RESOLVING = "resolving"
    GRAPH_UPDATING = "graph_updating"
    INDEXING = "indexing"
    TRIGGERING_HYPOTHESES = "triggering_hypotheses"
    INDEXED = "indexed"
    FAILED = "failed"


# ── Officer ──────────────────────────────────────────────────


@unique
class OfficerRank(StrEnum):
    CONSTABLE = "constable"
    HEAD_CONSTABLE = "head_constable"
    ASI = "asi"
    SI = "si"
    PI = "pi"
    DSP = "dsp"
    SP = "sp"
    DIG = "dig"
    IG = "ig"
    DGP = "dgp"


@unique
class OfficerRole(StrEnum):
    OFFICER = "officer"
    SUPERVISOR = "supervisor"
    ANALYST = "analyst"
    ADMIN = "admin"
    SYSTEM = "system"


# ── Involvement ──────────────────────────────────────────────


@unique
class InvolvementRole(StrEnum):
    ACCUSED = "accused"
    SUSPECT = "suspect"
    WITNESS = "witness"
    VICTIM = "victim"
    COMPLAINANT = "complainant"
    INFORMANT = "informant"
    PERSON_OF_INTEREST = "person_of_interest"


# ── Evidence ─────────────────────────────────────────────────


@unique
class EvidenceType(StrEnum):
    PHYSICAL = "physical"
    DIGITAL = "digital"
    TESTIMONIAL = "testimonial"
    DOCUMENTARY = "documentary"
    FORENSIC = "forensic"


# ── Vehicle ──────────────────────────────────────────────────


@unique
class VehicleType(StrEnum):
    TWO_WHEELER = "two_wheeler"
    THREE_WHEELER = "three_wheeler"
    FOUR_WHEELER = "four_wheeler"
    HEAVY = "heavy"
    OTHER = "other"


@unique
class VehicleStatus(StrEnum):
    ACTIVE = "active"
    STOLEN = "stolen"
    RECOVERED = "recovered"
    SEIZED = "seized"


# ── Weapon ───────────────────────────────────────────────────


@unique
class WeaponType(StrEnum):
    FIREARM = "firearm"
    KNIFE = "knife"
    BLUNT = "blunt"
    EXPLOSIVE = "explosive"
    CHEMICAL = "chemical"
    VEHICLE = "vehicle"
    OTHER = "other"


@unique
class WeaponStatus(StrEnum):
    AT_LARGE = "at_large"
    SEIZED = "seized"
    DESTROYED = "destroyed"


# ── Organization ─────────────────────────────────────────────


@unique
class OrganizationType(StrEnum):
    GANG = "gang"
    ORGANIZED_CRIME = "organized_crime"
    POLITICAL = "political"
    RELIGIOUS = "religious"
    BUSINESS = "business"
    OTHER = "other"


@unique
class ThreatLevel(StrEnum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


# ── Location ─────────────────────────────────────────────────


@unique
class LocationType(StrEnum):
    CRIME_SCENE = "crime_scene"
    RESIDENCE = "residence"
    WORKPLACE = "workplace"
    POLICE_STATION = "police_station"
    COURT = "court"
    PUBLIC_SPACE = "public_space"
    OTHER = "other"


# ── Hypothesis ───────────────────────────────────────────────


@unique
class HypothesisType(StrEnum):
    IDENTITY_MATCH = "identity_match"
    LINKED_CASES = "linked_cases"
    SERIAL_PATTERN = "serial_pattern"
    GANG_CONNECTION = "gang_connection"
    CROSS_DISTRICT = "cross_district"
    TIMELINE_ANOMALY = "timeline_anomaly"
    MO_SIMILARITY = "mo_similarity"
    WITNESS_OVERLAP = "witness_overlap"
    SPATIAL_CLUSTER = "spatial_cluster"
    BEHAVIORAL_MATCH = "behavioral_match"
    NETWORK_ANOMALY = "network_anomaly"


@unique
class HypothesisStatus(StrEnum):
    PENDING = "pending"
    REVIEWING = "reviewing"
    APPROVED = "approved"
    REJECTED = "rejected"
    INVESTIGATING = "investigating"
    CONFIRMED = "confirmed"
    DISPROVEN = "disproven"


@unique
class RecommendedActionType(StrEnum):
    VERIFY_IDENTITY = "verify_identity"
    CROSS_CHECK_RECORDS = "cross_check_records"
    INTERVIEW = "interview"
    SURVEILLANCE = "surveillance"
    LAB_ANALYSIS = "lab_analysis"
    FIELD_VISIT = "field_visit"
    QUERY_DATABASE = "query_database"


# ── Timeline ─────────────────────────────────────────────────


@unique
class TimelineEventType(StrEnum):
    CRIME = "crime"
    ARREST = "arrest"
    FIR_FILED = "fir_filed"
    EVIDENCE_COLLECTED = "evidence_collected"
    WITNESS_STATEMENT = "witness_statement"
    COURT_DATE = "court_date"
    BAIL = "bail"
    CHARGESHEET = "chargesheet"
    INVESTIGATION_ACTION = "investigation_action"
    IDENTITY_RESOLVED = "identity_resolved"
    HYPOTHESIS_GENERATED = "hypothesis_generated"


# ── Narrative ────────────────────────────────────────────────


@unique
class NarrativeSourceType(StrEnum):
    FIR = "fir"
    WITNESS_STATEMENT = "witness_statement"
    INVESTIGATION_NOTE = "investigation_note"
    CHARGESHEET = "chargesheet"


# ── Behavior ─────────────────────────────────────────────────


@unique
class BehaviorSignatureType(StrEnum):
    ENTRY_METHOD = "entry_method"
    TARGET_SELECTION = "target_selection"
    WEAPON_CHOICE = "weapon_choice"
    TIME_PREFERENCE = "time_preference"
    ESCAPE_PATTERN = "escape_pattern"
    COMMUNICATION_PATTERN = "communication_pattern"


# ── Investigation ────────────────────────────────────────────


@unique
class InvestigationStatus(StrEnum):
    ACTIVE = "active"
    PAUSED = "paused"
    COMPLETED = "completed"


# ── Notification ─────────────────────────────────────────────


@unique
class NotificationChannel(StrEnum):
    WEBSOCKET = "websocket"
    EMAIL = "email"
    SMS = "sms"
    IN_APP = "in_app"


@unique
class NotificationPriority(StrEnum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    URGENT = "urgent"


# ── Domain Events ────────────────────────────────────────────


@unique
class DomainEventType(StrEnum):
    # FIR
    FIR_CREATED = "fir.created"
    FIR_PROCESSED = "fir.processed"
    FIR_FAILED = "fir.failed"

    # Case
    CASE_CREATED = "case.created"
    CASE_UPDATED = "case.updated"
    CASE_LINKED = "case.linked"
    CASE_CLOSED = "case.closed"
    CASE_REOPENED = "case.reopened"

    # Person
    PERSON_CREATED = "person.created"
    PERSON_UPDATED = "person.updated"
    PERSON_MERGED = "person.merged"
    PERSON_ALIAS_ADDED = "person.alias_added"

    # Evidence
    EVIDENCE_ADDED = "evidence.added"
    EVIDENCE_VERIFIED = "evidence.verified"

    # Identity
    IDENTITY_MATCH_FOUND = "identity.match_found"
    IDENTITY_MERGE_APPROVED = "identity.merge_approved"
    IDENTITY_MERGE_REJECTED = "identity.merge_rejected"

    # Hypothesis
    HYPOTHESIS_GENERATED = "hypothesis.generated"
    HYPOTHESIS_APPROVED = "hypothesis.approved"
    HYPOTHESIS_REJECTED = "hypothesis.rejected"

    # Investigation
    INVESTIGATION_STARTED = "investigation.started"
    INVESTIGATION_NOTE_ADDED = "investigation.note_added"

    # Intelligence
    TIMELINE_ANOMALY_DETECTED = "timeline.anomaly_detected"
    SPATIAL_CLUSTER_DETECTED = "spatial.cluster_detected"
    NETWORK_COMMUNITY_DETECTED = "network.community_detected"

    # Officer
    OFFICER_LOGIN = "officer.login"
    OFFICER_ACTION = "officer.action"
