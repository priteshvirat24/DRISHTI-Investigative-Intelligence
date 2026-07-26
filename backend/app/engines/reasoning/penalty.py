from typing import Dict, Any, List

def apply_contradiction_penalties(base_confidence: float, contradictions: List[Dict[str, Any]]) -> float:
    """
    Dramatically reduces confidence if logical contradictions are found.
    """
    if not contradictions:
        return base_confidence
        
    penalty = 0.0
    for contradiction in contradictions:
        c_type = contradiction.get("type")
        if c_type == "SPATIAL_IMPOSSIBILITY":
            penalty += 0.5
        elif c_type == "TIMELINE_CONFLICT":
            penalty += 0.8
        else:
            penalty += 0.2
            
    final_score = base_confidence - penalty
    return max(0.0, final_score)
