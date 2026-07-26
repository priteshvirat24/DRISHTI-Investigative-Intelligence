from typing import Dict, Any

def calculate_aggregate_confidence(dimensions: Dict[str, float], weights: Dict[str, float] = None) -> float:
    """
    Calculates an aggregate confidence score for a hypothesis.
    Dimensions might include: 'identity_match', 'crime_dna_match', 'spatial_proximity', 'temporal_proximity'.
    """
    if weights is None:
        weights = {
            "identity_match": 0.4,
            "crime_dna_match": 0.3,
            "spatial_proximity": 0.15,
            "temporal_proximity": 0.15
        }
        
    total_score = 0.0
    total_weight = 0.0
    
    for dim, score in dimensions.items():
        if dim in weights:
            total_score += score * weights[dim]
            total_weight += weights[dim]
            
    if total_weight == 0.0:
        return 0.0
        
    return total_score / total_weight
