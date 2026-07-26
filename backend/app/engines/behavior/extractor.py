from typing import Dict, Any, List

def extract_behavioral_features(case_record: Dict[str, Any]) -> Dict[str, Any]:
    """
    Extracts categorical and narrative behavioral features from a case or crime record.
    This creates the base components of the 'Crime DNA'.
    """
    features = {
        "modus_operandi": case_record.get("modus_operandi", ""),
        "entry_method": case_record.get("entry_method", "UNKNOWN"),
        "weapons_used": case_record.get("weapons", []),
        "target_type": case_record.get("target_type", "UNKNOWN"),
        "time_of_day": case_record.get("time_of_day", "UNKNOWN"),
        "day_of_week": case_record.get("day_of_week", "UNKNOWN"),
        "location_type": case_record.get("location_type", "UNKNOWN"),
    }
    
    # Generate a descriptive string for semantic embedding
    weapons_str = ", ".join([w.get("type", "unknown") for w in features["weapons_used"]]) if features["weapons_used"] else "none"
    
    narrative_summary = (
        f"Targeted {features['target_type']} at {features['location_type']} "
        f"during {features['time_of_day']}. Entry by {features['entry_method']}. "
        f"Weapons used: {weapons_str}. MO: {features['modus_operandi']}"
    )
    
    features["semantic_summary"] = narrative_summary
    
    return features
