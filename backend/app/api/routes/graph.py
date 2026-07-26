"""
DRISHTI Graph API Routes — Neo4j Knowledge Graph Visualizer
"""

from __future__ import annotations

import uuid
from typing import List
from fastapi import APIRouter, Depends
from pydantic import BaseModel

from app.api.dependencies import get_current_user
from app.schemas.common import APIEnvelope

router = APIRouter(prefix="/graph", tags=["Knowledge Graph"])


class GraphNode(BaseModel):
    id: str
    label: str
    name: str
    type: str
    risk_score: float = 0.0


class GraphEdge(BaseModel):
    id: str
    source: str
    target: str
    relationship: str
    confidence: float = 1.0


class GraphResponse(BaseModel):
    nodes: List[GraphNode]
    edges: List[GraphEdge]


@router.get("/subgraph", response_model=APIEnvelope[GraphResponse])
async def get_subgraph(current_user: dict = Depends(get_current_user)):
    # Demo graph structure for Palantir Gotham-style visualization
    nodes = [
        GraphNode(id="p1", label="Person", name="Rajesh @ 'Blade' Kumar", type="Person", risk_score=0.88),
        GraphNode(id="p2", label="Person", name="Suresh Kumar (Father)", type="Person", risk_score=0.10),
        GraphNode(id="c1", label="Case", name="FIR 102/2024 (Bengaluru)", type="Case"),
        GraphNode(id="c2", label="Case", name="FIR 88/2024 (Mysuru)", type="Case"),
        GraphNode(id="v1", label="Vehicle", name="KA-01-MJ-9921 (pulsar)", type="Vehicle"),
        GraphNode(id="ph1", label="Phone", name="+91 98450 12345", type="PhoneNumber"),
    ]
    edges = [
        GraphEdge(id="e1", source="p1", target="c1", relationship="ACCUSED_IN", confidence=1.0),
        GraphEdge(id="e2", source="p1", target="c2", relationship="ACCUSED_IN", confidence=0.88),
        GraphEdge(id="e3", source="p1", target="v1", relationship="USES_VEHICLE", confidence=0.95),
        GraphEdge(id="e4", source="p1", target="ph1", relationship="USES_PHONE", confidence=1.0),
        GraphEdge(id="e5", source="p1", target="p2", relationship="SON_OF", confidence=1.0),
    ]
    return APIEnvelope(data=GraphResponse(nodes=nodes, edges=edges))
