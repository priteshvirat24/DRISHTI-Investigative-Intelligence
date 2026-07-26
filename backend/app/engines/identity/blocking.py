import jellyfish
from typing import Optional, List, Dict, Any

def generate_blocking_keys(record: Dict[str, Any]) -> List[str]:
    """
    Generates blocking keys for a person record to narrow down comparison pairs.
    Returns a list of blocking keys. Records sharing at least one key will be compared.
    """
    keys = set()
    
    name = record.get("canonical_name", "")
    father_name = record.get("father_name", "")
    national_id = record.get("national_id", "")
    
    # Block 1: Phonetic first name
    if name:
        parts = name.split()
        if parts:
            first_name = parts[0]
            keys.add(f"PHONETIC_FN_{jellyfish.soundex(first_name)}")
            
    # Block 2: Phonetic father's name
    if father_name:
        parts = father_name.split()
        if parts:
            first_father_name = parts[0]
            keys.add(f"PHONETIC_FATH_{jellyfish.soundex(first_father_name)}")
            
    # Block 3: Exact National ID
    if national_id:
        keys.add(f"NID_{national_id.strip().upper()}")
        
    return list(keys)
