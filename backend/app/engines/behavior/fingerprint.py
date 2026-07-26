from typing import Dict, Any, List
try:
    from sentence_transformers import SentenceTransformer
    # Using a small, fast model for embeddings (384 dimensions)
    # The actual loading might be moved to a global dependency in production
    _model = None
except ImportError:
    _model = None

def get_embedding_model():
    global _model
    if _model is None:
        try:
            from sentence_transformers import SentenceTransformer
            _model = SentenceTransformer('all-MiniLM-L6-v2')
        except ImportError:
            pass
    return _model

def generate_fingerprint_vector(semantic_summary: str) -> List[float]:
    """
    Generates a 384-dimensional vector for the semantic summary of the Crime DNA.
    Requires sentence-transformers and PyTorch.
    """
    model = get_embedding_model()
    if model is None:
        # Fallback if model isn't installed during testing
        return [0.0] * 384
        
    embedding = model.encode(semantic_summary)
    return embedding.tolist()

def generate_dna_fingerprint(features: Dict[str, Any]) -> Dict[str, Any]:
    """
    Takes extracted features and returns a full Crime DNA payload including the vector.
    """
    dna = dict(features)
    dna["vector"] = generate_fingerprint_vector(features.get("semantic_summary", ""))
    return dna
