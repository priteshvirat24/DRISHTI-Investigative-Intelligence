import math
from typing import List, Dict, Any

def cosine_similarity(v1: List[float], v2: List[float]) -> float:
    """Computes cosine similarity between two vectors."""
    if not v1 or not v2 or len(v1) != len(v2):
        return 0.0
    
    dot_product = sum(a * b for a, b in zip(v1, v2))
    norm1 = math.sqrt(sum(a * a for a in v1))
    norm2 = math.sqrt(sum(b * b for b in v2))
    
    if norm1 == 0.0 or norm2 == 0.0:
        return 0.0
        
    return dot_product / (norm1 * norm2)

def score_dna_similarity(dna1: Dict[str, Any], dna2: Dict[str, Any]) -> float:
    """
    Scores the overall similarity between two Crime DNA objects.
    Combines exact categorical matches with semantic vector similarity.
    Returns a score between 0.0 and 1.0.
    """
    score = 0.0
    weights_total = 0.0
    
    # Semantic Similarity (50% weight)
    v1 = dna1.get("vector", [])
    v2 = dna2.get("vector", [])
    if any(v1) and any(v2):
        sim = cosine_similarity(v1, v2)
        # Re-scale to 0-1 if negative (cosine is -1 to 1)
        sim_norm = (sim + 1) / 2
        score += sim_norm * 0.5
    weights_total += 0.5
    
    # Categorical match checks (50% weight distributed)
    cat_fields = ["entry_method", "target_type", "location_type"]
    cat_weight = 0.5 / len(cat_fields)
    
    for field in cat_fields:
        val1 = dna1.get(field)
        val2 = dna2.get(field)
        
        if val1 and val2 and val1 != "UNKNOWN" and val2 != "UNKNOWN":
            if str(val1).lower() == str(val2).lower():
                score += cat_weight
        weights_total += cat_weight
        
    # Normalize score if some weights were not applied (e.g. missing vectors)
    return score / weights_total if weights_total > 0 else 0.0
