from typing import Dict, Any, List
from pydantic import BaseModel, Field

class EvidenceCard(BaseModel):
    source_type: str
    description: str
    confidence_contribution: float
    
class ContradictionCard(BaseModel):
    description: str
    penalty_applied: float

class HypothesisCardResponse(BaseModel):
    title: str = Field(..., description="A clear, human-readable title for the hypothesis.")
    hypothesis_type: str = Field(..., description="e.g., DUPLICATE_IDENTITY, SERIAL_OFFENDER")
    aggregate_confidence: float = Field(..., description="Overall confidence (0-100)")
    reasoning_chain: str = Field(..., description="Explainable text detailing why this hypothesis was generated.")
    supporting_evidence: List[EvidenceCard] = Field(default_factory=list)
    contradictions_found: List[ContradictionCard] = Field(default_factory=list)
    recommended_actions: List[str] = Field(default_factory=list)

def create_identity_hypothesis(person1: Dict[str, Any], person2: Dict[str, Any], score: float) -> HypothesisCardResponse:
    """Factory method to construct a well-reasoned hypothesis for duplicate identities."""
    
    # Mocking the construction based on the engines we built
    evidence = [
        EvidenceCard(
            source_type="Fellegi-Sunter Model",
            description=f"High phonetic similarity and exact ID match between {person1.get('name')} and {person2.get('name')}.",
            confidence_contribution=score
        )
    ]
    
    actions = [
        "Request physical verification from local station.",
        "Merge records if verified."
    ]
    
    return HypothesisCardResponse(
        title=f"Potential Alias Detected: {person1.get('name')} may be {person2.get('name')}",
        hypothesis_type="DUPLICATE_IDENTITY",
        aggregate_confidence=score,
        reasoning_chain="The Identity Resolution Engine identified a high-confidence match based on matching National IDs and phonetic similarity of names.",
        supporting_evidence=evidence,
        contradictions_found=[],
        recommended_actions=actions
    )
