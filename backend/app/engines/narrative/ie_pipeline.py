import re
from typing import List, Dict, Any, Tuple
from .provenance import Fact, SourceSpan

# Simple regex patterns for common police-related entities
PATTERNS = {
    "PHONE_NUMBER": re.compile(r"\b(?:\+91|91)?[6-9]\d{9}\b"),
    "IMEI": re.compile(r"\b\d{15}\b"),
    "VEHICLE_REG": re.compile(r"\b[A-Z]{2}[ -]?\d{1,2}[ -]?[A-Z]{1,3}[ -]?\d{4}\b", re.IGNORECASE),
    "AADHAAR": re.compile(r"\b\d{4}[ -]?\d{4}[ -]?\d{4}\b")
}

def extract_entities(text: str, source_id: str) -> List[Fact]:
    """
    Extracts structured entities from text using rules/regex.
    In a full production environment, this would also include a NER model (like spaCy or transformer).
    Returns a list of Fact objects with provenance.
    """
    if not text:
        return []
        
    facts = []
    
    for entity_type, pattern in PATTERNS.items():
        for match in pattern.finditer(text):
            span = SourceSpan(
                source_id=source_id,
                start_index=match.start(),
                end_index=match.end(),
                text_snippet=match.group(0)
            )
            fact = Fact(
                entity_type=entity_type,
                value=match.group(0),
                confidence=1.0,  # Regex exact match
                provenance=[span]
            )
            facts.append(fact)
            
    return facts
