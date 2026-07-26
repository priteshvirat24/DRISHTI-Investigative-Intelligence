def get_source_reliability_multiplier(source_type: str) -> float:
    """
    Returns a reliability multiplier based on the source type.
    """
    multipliers = {
        "FIR": 1.0,
        "CHARGE_SHEET": 1.0,
        "CCTNS_DB": 0.95,
        "WITNESS_STATEMENT": 0.8,
        "INFORMANT": 0.6,
        "MEDIA_REPORT": 0.4
    }
    return multipliers.get(source_type.upper(), 0.7)

def adjust_confidence_by_reliability(base_confidence: float, source_type: str) -> float:
    """Adjusts a base confidence score by the reliability of its source."""
    return base_confidence * get_source_reliability_multiplier(source_type)
