from typing import Dict, Any, List
import uuid

def map_person_to_node(person_dict: Dict[str, Any]) -> Dict[str, Any]:
    """Maps a Person dict to a Graph Node."""
    return {
        "label": "Person",
        "properties": {
            "id": str(person_dict.get("id", uuid.uuid4())),
            "name": person_dict.get("canonical_name", ""),
            "risk_score": person_dict.get("risk_score", 0.0),
            "is_resolved": person_dict.get("is_resolved", False)
        }
    }

def map_case_to_node(case_dict: Dict[str, Any]) -> Dict[str, Any]:
    """Maps a Case dict to a Graph Node."""
    return {
        "label": "Case",
        "properties": {
            "id": str(case_dict.get("id", uuid.uuid4())),
            "fir_number": case_dict.get("fir_number", ""),
            "status": str(case_dict.get("status", "UNKNOWN"))
        }
    }

def map_location_to_node(location_dict: Dict[str, Any]) -> Dict[str, Any]:
    return {
        "label": "Location",
        "properties": {
            "id": str(location_dict.get("id", uuid.uuid4())),
            "district": location_dict.get("district", ""),
            "state": location_dict.get("state", ""),
            "type": location_dict.get("location_type", "")
        }
    }

def map_relationship(source_id: str, target_id: str, rel_type: str, properties: Dict[str, Any]) -> Dict[str, Any]:
    """Maps a standard edge."""
    # Ensure standard audit properties are present
    props = dict(properties)
    if "confidence" not in props:
        props["confidence"] = 1.0
    return {
        "source_id": source_id,
        "target_id": target_id,
        "type": rel_type,
        "properties": props
    }
