from typing import List, Optional
from pydantic import BaseModel, Field

class SourceSpan(BaseModel):
    """Represents a specific span of text in a source document."""
    source_id: str = Field(..., description="ID of the source document (e.g., FIR ID)")
    start_index: int = Field(..., description="Start character index")
    end_index: int = Field(..., description="End character index")
    text_snippet: str = Field(..., description="The actual text of the span")
    
class Fact(BaseModel):
    """
    A structured fact extracted from unstructured data.
    Maintains a strict pointer back to the exact source (provenance) for explainability.
    """
    entity_type: str = Field(..., description="Type of entity (e.g., PHONE_NUMBER, PERSON)")
    value: str = Field(..., description="The normalized value of the entity")
    confidence: float = Field(..., description="Extraction confidence score (0.0 to 1.0)")
    provenance: List[SourceSpan] = Field(default_factory=list, description="Where this fact was found")
    
    def merge_provenance(self, other_fact: 'Fact'):
        """Merges provenance if the same fact is found multiple times."""
        if self.entity_type == other_fact.entity_type and self.value == other_fact.value:
            self.provenance.extend(other_fact.provenance)
            # Take the max confidence
            self.confidence = max(self.confidence, other_fact.confidence)
