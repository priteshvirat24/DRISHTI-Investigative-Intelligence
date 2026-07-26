from .blocking import generate_blocking_keys
from .comparators import jaro_winkler_similarity, phonetic_similarity
from .scorer import score_pair
from .clusterer import cluster_identities

__all__ = [
    "generate_blocking_keys",
    "jaro_winkler_similarity",
    "phonetic_similarity",
    "score_pair",
    "cluster_identities"
]
