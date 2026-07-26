"""
DRISHTI Exception Hierarchy

Structured exception hierarchy for the application. Every exception carries
a machine-readable error code and a human-readable message.

Hierarchy:
    DrishtiError (base)
    ├── AuthenticationError
    │   ├── InvalidCredentialsError
    │   ├── TokenExpiredError
    │   └── InsufficientPermissionsError
    ├── NotFoundError
    │   ├── CaseNotFoundError
    │   ├── PersonNotFoundError
    │   ├── FIRNotFoundError
    │   └── HypothesisNotFoundError
    ├── ValidationError
    │   ├── InvalidInputError
    │   └── DuplicateEntityError
    ├── PipelineError
    │   ├── IngestionError
    │   ├── ExtractionError
    │   └── TranslationError
    ├── GraphError
    │   ├── GraphConnectionError
    │   └── GraphQueryError
    ├── IntegrityError
    │   ├── TamperDetectedError
    │   └── EvidenceIntegrityError
    └── ExternalServiceError
        ├── LLMServiceError
        └── EmbeddingServiceError
"""

from __future__ import annotations

from typing import Any


class DrishtiError(Exception):
    """Base exception for all DRISHTI errors."""

    error_code: str = "DRISHTI_ERROR"
    status_code: int = 500

    def __init__(
        self,
        message: str,
        *,
        error_code: str | None = None,
        status_code: int | None = None,
        details: dict[str, Any] | None = None,
    ) -> None:
        super().__init__(message)
        self.message = message
        if error_code:
            self.error_code = error_code
        if status_code:
            self.status_code = status_code
        self.details = details or {}

    def to_dict(self) -> dict[str, Any]:
        return {
            "error_code": self.error_code,
            "message": self.message,
            "details": self.details,
        }


# ── Authentication Errors ────────────────────────────────────


class AuthenticationError(DrishtiError):
    error_code = "AUTH_ERROR"
    status_code = 401


class InvalidCredentialsError(AuthenticationError):
    error_code = "INVALID_CREDENTIALS"

    def __init__(self) -> None:
        super().__init__("Invalid username or password")


class TokenExpiredError(AuthenticationError):
    error_code = "TOKEN_EXPIRED"

    def __init__(self) -> None:
        super().__init__("Authentication token has expired")


class InsufficientPermissionsError(AuthenticationError):
    error_code = "INSUFFICIENT_PERMISSIONS"
    status_code = 403

    def __init__(self, required_permission: str = "") -> None:
        msg = "Insufficient permissions"
        if required_permission:
            msg = f"Insufficient permissions: requires '{required_permission}'"
        super().__init__(msg, details={"required_permission": required_permission})


# ── Not Found Errors ─────────────────────────────────────────


class NotFoundError(DrishtiError):
    error_code = "NOT_FOUND"
    status_code = 404


class CaseNotFoundError(NotFoundError):
    error_code = "CASE_NOT_FOUND"

    def __init__(self, case_id: str) -> None:
        super().__init__(f"Case not found: {case_id}", details={"case_id": case_id})


class PersonNotFoundError(NotFoundError):
    error_code = "PERSON_NOT_FOUND"

    def __init__(self, person_id: str) -> None:
        super().__init__(f"Person not found: {person_id}", details={"person_id": person_id})


class FIRNotFoundError(NotFoundError):
    error_code = "FIR_NOT_FOUND"

    def __init__(self, fir_id: str) -> None:
        super().__init__(f"FIR not found: {fir_id}", details={"fir_id": fir_id})


class HypothesisNotFoundError(NotFoundError):
    error_code = "HYPOTHESIS_NOT_FOUND"

    def __init__(self, hypothesis_id: str) -> None:
        super().__init__(
            f"Hypothesis not found: {hypothesis_id}",
            details={"hypothesis_id": hypothesis_id},
        )


class EvidenceNotFoundError(NotFoundError):
    error_code = "EVIDENCE_NOT_FOUND"

    def __init__(self, evidence_id: str) -> None:
        super().__init__(
            f"Evidence not found: {evidence_id}",
            details={"evidence_id": evidence_id},
        )


# ── Validation Errors ────────────────────────────────────────


class DrishtiValidationError(DrishtiError):
    error_code = "VALIDATION_ERROR"
    status_code = 422


class InvalidInputError(DrishtiValidationError):
    error_code = "INVALID_INPUT"


class DuplicateEntityError(DrishtiValidationError):
    error_code = "DUPLICATE_ENTITY"
    status_code = 409

    def __init__(self, entity_type: str, identifier: str) -> None:
        super().__init__(
            f"Duplicate {entity_type}: {identifier}",
            details={"entity_type": entity_type, "identifier": identifier},
        )


# ── Pipeline Errors ──────────────────────────────────────────


class PipelineError(DrishtiError):
    error_code = "PIPELINE_ERROR"

    def __init__(self, stage: str, message: str, **kwargs: Any) -> None:
        super().__init__(
            f"Pipeline error at stage '{stage}': {message}",
            details={"stage": stage, **kwargs},
        )


class IngestionError(PipelineError):
    error_code = "INGESTION_ERROR"


class ExtractionError(PipelineError):
    error_code = "EXTRACTION_ERROR"


class TranslationError(PipelineError):
    error_code = "TRANSLATION_ERROR"


# ── Graph Errors ─────────────────────────────────────────────


class GraphError(DrishtiError):
    error_code = "GRAPH_ERROR"


class GraphConnectionError(GraphError):
    error_code = "GRAPH_CONNECTION_ERROR"

    def __init__(self) -> None:
        super().__init__("Failed to connect to Neo4j graph database")


class GraphQueryError(GraphError):
    error_code = "GRAPH_QUERY_ERROR"

    def __init__(self, query_name: str, reason: str = "") -> None:
        msg = f"Graph query failed: {query_name}"
        if reason:
            msg += f" — {reason}"
        super().__init__(msg, details={"query_name": query_name, "reason": reason})


# ── Integrity Errors ─────────────────────────────────────────


class IntegrityError(DrishtiError):
    error_code = "INTEGRITY_ERROR"


class TamperDetectedError(IntegrityError):
    error_code = "TAMPER_DETECTED"
    status_code = 409

    def __init__(self, resource_type: str, resource_id: str) -> None:
        super().__init__(
            f"Tamper detected in {resource_type}: {resource_id}",
            details={"resource_type": resource_type, "resource_id": resource_id},
        )


class EvidenceIntegrityError(IntegrityError):
    error_code = "EVIDENCE_INTEGRITY_ERROR"

    def __init__(self, evidence_id: str) -> None:
        super().__init__(
            f"Evidence integrity check failed: {evidence_id}",
            details={"evidence_id": evidence_id},
        )


# ── External Service Errors ──────────────────────────────────


class ExternalServiceError(DrishtiError):
    error_code = "EXTERNAL_SERVICE_ERROR"
    status_code = 502


class LLMServiceError(ExternalServiceError):
    error_code = "LLM_SERVICE_ERROR"

    def __init__(self, provider: str, reason: str = "") -> None:
        msg = f"LLM service error ({provider})"
        if reason:
            msg += f": {reason}"
        super().__init__(msg, details={"provider": provider, "reason": reason})


class EmbeddingServiceError(ExternalServiceError):
    error_code = "EMBEDDING_SERVICE_ERROR"

    def __init__(self, model: str, reason: str = "") -> None:
        msg = f"Embedding service error ({model})"
        if reason:
            msg += f": {reason}"
        super().__init__(msg, details={"model": model, "reason": reason})
