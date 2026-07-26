import jellyfish
from typing import Optional
from datetime import date
import math

def jaro_winkler_similarity(s1: Optional[str], s2: Optional[str]) -> float:
    """Returns a score between 0.0 and 1.0."""
    if not s1 or not s2:
        return 0.0
    return jellyfish.jaro_winkler_similarity(s1.lower(), s2.lower())

def phonetic_similarity(s1: Optional[str], s2: Optional[str]) -> float:
    """Returns 1.0 if Soundex matches, else 0.0."""
    if not s1 or not s2:
        return 0.0
    if jellyfish.soundex(s1) == jellyfish.soundex(s2):
        return 1.0
    return 0.0

def exact_match(s1: Optional[str], s2: Optional[str]) -> float:
    if not s1 or not s2:
        return 0.0
    return 1.0 if s1.lower().strip() == s2.lower().strip() else 0.0

def date_similarity(d1: Optional[date], d2: Optional[date]) -> float:
    """Returns similarity based on how close dates are."""
    if not d1 or not d2:
        return 0.0
    diff = abs((d1 - d2).days)
    if diff == 0:
        return 1.0
    elif diff <= 7:
        return 0.8
    elif diff <= 30:
        return 0.5
    elif diff <= 365:
        return 0.2
    return 0.0

def age_similarity(age1: Optional[int], age2: Optional[int]) -> float:
    """Returns similarity based on age difference."""
    if not age1 or not age2:
        return 0.0
    diff = abs(age1 - age2)
    if diff == 0:
        return 1.0
    elif diff <= 2:
        return 0.8
    elif diff <= 5:
        return 0.5
    return 0.0
