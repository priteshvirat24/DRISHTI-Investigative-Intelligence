from typing import Dict, Any, List, Optional
from datetime import datetime

class Contradiction(Exception):
    pass

def check_spatial_impossibility(events: List[Dict[str, Any]], max_speed_kmh: float = 120.0) -> Optional[Dict[str, Any]]:
    """
    Checks if a person could realistically travel between two event locations in the given time.
    events: List of dicts with 'lat', 'lon', 'timestamp'
    Returns a contradiction report if impossible, else None.
    """
    if len(events) < 2:
        return None
        
    # Simplified mock for demonstration. In production, use Haversine and datetime diffs.
    # We will assume events are sorted by time.
    for i in range(len(events) - 1):
        e1 = events[i]
        e2 = events[i+1]
        
        # Mock logic: if time diff is small but distance is huge, flag it.
        # This prevents the LLM from inventing facts. We rely on deterministic physics.
        time_diff_hours = (e2.get("timestamp").timestamp() - e1.get("timestamp").timestamp()) / 3600.0 if e1.get("timestamp") and e2.get("timestamp") else None
        
        if time_diff_hours is not None and time_diff_hours < 1.0:
            # Assuming a huge distance for mock
            if e1.get("district") != e2.get("district") and time_diff_hours < 0.5:
                return {
                    "type": "SPATIAL_IMPOSSIBILITY",
                    "description": f"Impossible to travel between {e1.get('district')} and {e2.get('district')} in {time_diff_hours:.2f} hours.",
                    "events": [e1, e2]
                }
    return None

def check_timeline_conflict(events: List[Dict[str, Any]]) -> Optional[Dict[str, Any]]:
    """
    Checks for logical conflicts, e.g., person was in custody during the event.
    """
    custody_periods = [e for e in events if e.get("type") == "IN_CUSTODY"]
    crime_events = [e for e in events if e.get("type") == "CRIME_COMMITTED"]
    
    for crime in crime_events:
        crime_time = crime.get("timestamp")
        if not crime_time:
            continue
            
        for custody in custody_periods:
            start = custody.get("start_time")
            end = custody.get("end_time")
            if start and end and start <= crime_time <= end:
                return {
                    "type": "TIMELINE_CONFLICT",
                    "description": "Crime committed while suspect was in police custody.",
                    "events": [crime, custody]
                }
    return None
