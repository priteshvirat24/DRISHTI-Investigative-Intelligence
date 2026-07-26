import logging
from typing import Dict, Any, List
from neo4j import AsyncDriver

logger = logging.getLogger(__name__)

async def merge_node(driver: AsyncDriver, node: Dict[str, Any]):
    """Idempotent node creation/update."""
    label = node["label"]
    props = node["properties"]
    node_id = props.get("id")
    
    if not node_id:
        logger.warning(f"Cannot merge node without ID: {node}")
        return
        
    query = f"""
    MERGE (n:{label} {{id: $props.id}})
    SET n += $props
    RETURN n
    """
    
    async with driver.session() as session:
        await session.run(query, props=props)

async def merge_relationship(driver: AsyncDriver, source_label: str, target_label: str, edge: Dict[str, Any]):
    """Idempotent relationship creation with properties (confidence, source, time)."""
    source_id = edge["source_id"]
    target_id = edge["target_id"]
    rel_type = edge["type"]
    props = edge["properties"]
    
    query = f"""
    MATCH (a:{source_label} {{id: $source_id}})
    MATCH (b:{target_label} {{id: $target_id}})
    MERGE (a)-[r:{rel_type}]->(b)
    SET r += $props, r.updated_at = timestamp()
    RETURN r
    """
    
    async with driver.session() as session:
        result = await session.run(query, source_id=source_id, target_id=target_id, props=props)
        # Check if matched
        record = await result.single()
        if not record:
            logger.warning(f"Failed to create relationship {rel_type} between {source_id} and {target_id}. Nodes may not exist.")

async def bulk_update_graph(driver: AsyncDriver, nodes: List[Dict[str, Any]], edges: List[Dict[str, Any]]):
    """
    Updates the graph with a batch of nodes and edges.
    In production, use UNWIND for better performance.
    """
    # Create/Update nodes
    for node in nodes:
        await merge_node(driver, node)
        
    # Assume source/target labels are known or passed in edges for simplicity in this implementation
    # A complete implementation would pass source_label and target_label in the edge dict.
    for edge in edges:
        source_label = edge.get("source_label", "Person") # Defaults for illustration
        target_label = edge.get("target_label", "Case")
        await merge_relationship(driver, source_label, target_label, edge)
