import pytest
from app.engines.identity.scorer import score_pair
from app.engines.identity.comparators import jaro_winkler_similarity, exact_match
from app.engines.identity.blocking import generate_blocking_keys

def test_jaro_winkler_exact():
    assert jaro_winkler_similarity("Ramesh", "Ramesh") == 1.0

def test_jaro_winkler_similar():
    score = jaro_winkler_similarity("Ramesh", "Ramesha")
    assert score > 0.8

def test_blocking_keys():
    record = {"canonical_name": "Ramesh Kumar", "national_id": "ID123"}
    keys = generate_blocking_keys(record)
    assert any("NID_ID123" in k for k in keys)

def test_score_pair_high_match():
    r1 = {"canonical_name": "Ramesh Kumar", "national_id": "ID123", "gender": "M"}
    r2 = {"canonical_name": "Ramesh Kumr", "national_id": "ID123", "gender": "M"}
    
    total, breakdown = score_pair(r1, r2)
    assert total > 70.0  # Should be very high because of national_id and similar name
    assert breakdown["national_id"] > 20.0

def test_score_pair_gender_mismatch():
    r1 = {"canonical_name": "Ramesh Kumar", "national_id": "ID123", "gender": "M"}
    r2 = {"canonical_name": "Ramesh Kumar", "national_id": "ID123", "gender": "F"}
    
    total, breakdown = score_pair(r1, r2)
    # Should be heavily penalized
    assert breakdown["gender"] == -20.0
