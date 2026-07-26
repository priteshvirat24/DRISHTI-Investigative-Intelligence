import pytest
from app.engines.behavior.similarity import cosine_similarity, score_dna_similarity
from app.engines.behavior.extractor import extract_behavioral_features
from app.engines.behavior.fingerprint import generate_fingerprint_vector

def test_cosine_similarity():
    v1 = [1.0, 0.0, 0.0]
    v2 = [1.0, 0.0, 0.0]
    assert cosine_similarity(v1, v2) == 1.0
    
    v3 = [0.0, 1.0, 0.0]
    assert cosine_similarity(v1, v3) == 0.0

def test_feature_extraction():
    case = {
        "modus_operandi": "Broken window",
        "entry_method": "WINDOW",
        "weapons": [{"type": "Crowbar"}]
    }
    features = extract_behavioral_features(case)
    assert features["entry_method"] == "WINDOW"
    assert "Crowbar" in features["semantic_summary"]

def test_dna_similarity_categorical():
    dna1 = {"entry_method": "WINDOW", "target_type": "HOUSE"}
    dna2 = {"entry_method": "WINDOW", "target_type": "HOUSE"}
    
    score = score_dna_similarity(dna1, dna2)
    assert score > 0.0 # Just testing it scores positively without vectors
    
