import networkx as nx
from typing import List, Tuple, Dict, Any, Set

def cluster_identities(scored_pairs: List[Tuple[Any, Any, float]], threshold: float = 75.0) -> List[Set[Any]]:
    """
    Takes a list of tuples (record_id_1, record_id_2, score) and a threshold.
    Returns a list of clusters (each cluster is a set of record IDs).
    """
    graph = nx.Graph()
    
    for id1, id2, score in scored_pairs:
        # Add nodes even if they don't meet threshold, to ensure singletons can be tracked if needed
        graph.add_node(id1)
        graph.add_node(id2)
        
        if score >= threshold:
            graph.add_edge(id1, id2, weight=score)
            
    # Find connected components
    clusters = list(nx.connected_components(graph))
    
    # Filter out singletons if we only want actual groups
    # grouped_clusters = [c for c in clusters if len(c) > 1]
    
    return clusters
