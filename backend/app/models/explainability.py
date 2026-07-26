from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime
import uuid

class EvidenceCitation(BaseModel):
    evidence_id: str
    source_type: str # e.g., "FIR", "CCTV", "GraphPath"
    description: str
    contribution_score: float # e.g., +15.0 or -10.0

class ConfidenceAdjustment(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    old_confidence: float
    new_confidence: float
    reason: str
    citations: List[EvidenceCitation]
    human_approved: bool = False

class HypothesisExplainability(BaseModel):
    hypothesis_id: str
    current_confidence: float
    confidence_history: List[ConfidenceAdjustment]
    missing_evidence: List[str] # e.g., ["Need fingerprint from Scene 2"]
    alternative_hypotheses: List[str]
    
    def add_adjustment(self, new_conf: float, reason: str, citations: List[EvidenceCitation]):
        adj = ConfidenceAdjustment(
            old_confidence=self.current_confidence,
            new_confidence=new_conf,
            reason=reason,
            citations=citations
        )
        self.confidence_history.append(adj)
        self.current_confidence = new_conf
