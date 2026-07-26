from typing import Dict, Any, Tuple
from app.engines.identity.comparators import (
    jaro_winkler_similarity,
    phonetic_similarity,
    exact_match,
    date_similarity,
    age_similarity
)

# Fellegi-Sunter weights (m-probabilities and u-probabilities log ratios could be used, 
# but for simplicity we use ad-hoc weights that sum to 100 for a perfect match).
WEIGHTS = {
    "canonical_name": 40.0,
    "father_name": 20.0,
    "national_id": 30.0,
    "date_of_birth": 10.0,
    "gender": 5.0  # Acts as a filter or small boost
}

def score_pair(record1: Dict[str, Any], record2: Dict[str, Any]) -> Tuple[float, Dict[str, float]]:
    """
    Scores the match probability between two records.
    Returns the total score (0 to 100) and a breakdown of field scores.
    """
    total_score = 0.0
    breakdown = {}

    # 1. Name Match
    name_score = jaro_winkler_similarity(record1.get("canonical_name"), record2.get("canonical_name"))
    breakdown["canonical_name"] = name_score * WEIGHTS["canonical_name"]
    total_score += breakdown["canonical_name"]

    # 2. Father Name Match
    fname_score = jaro_winkler_similarity(record1.get("father_name"), record2.get("father_name"))
    breakdown["father_name"] = fname_score * WEIGHTS["father_name"]
    total_score += breakdown["father_name"]

    # 3. National ID Match (High confidence if present)
    id1, id2 = record1.get("national_id"), record2.get("national_id")
    if id1 and id2:
        nid_score = exact_match(id1, id2)
        breakdown["national_id"] = nid_score * WEIGHTS["national_id"]
        total_score += breakdown["national_id"]

    # 4. Date of Birth Match
    dob_score = date_similarity(record1.get("date_of_birth"), record2.get("date_of_birth"))
    if not record1.get("date_of_birth") or not record2.get("date_of_birth"):
        # Fallback to age if DOB is missing
        dob_score = age_similarity(record1.get("approximate_age"), record2.get("approximate_age"))
        
    breakdown["date_of_birth"] = dob_score * WEIGHTS["date_of_birth"]
    total_score += breakdown["date_of_birth"]
    
    # 5. Gender Filter
    g1, g2 = record1.get("gender"), record2.get("gender")
    if g1 and g2 and str(g1) != "UNKNOWN" and str(g2) != "UNKNOWN":
        if g1 != g2:
            # Strong penalty for gender mismatch
            total_score -= 20.0
            breakdown["gender"] = -20.0
        else:
            total_score += WEIGHTS["gender"]
            breakdown["gender"] = WEIGHTS["gender"]

    return max(0.0, total_score), breakdown
