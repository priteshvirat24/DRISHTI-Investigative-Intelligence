"""
DRISHTI Neo4j Schema Initializer
"""

from __future__ import annotations

from app.graph.driver import get_graph_driver

CONSTRAINTS_AND_INDEXES = [
    "CREATE CONSTRAINT person_uuid IF NOT EXISTS FOR (p:Person) REQUIRE p.uuid IS UNIQUE",
    "CREATE CONSTRAINT case_uuid IF NOT EXISTS FOR (c:Case) REQUIRE c.uuid IS UNIQUE",
    "CREATE CONSTRAINT crime_uuid IF NOT EXISTS FOR (cr:Crime) REQUIRE cr.uuid IS UNIQUE",
    "CREATE CONSTRAINT fir_uuid IF NOT EXISTS FOR (f:FIR) REQUIRE f.uuid IS UNIQUE",
    "CREATE CONSTRAINT phone_uuid IF NOT EXISTS FOR (ph:PhoneNumber) REQUIRE ph.uuid IS UNIQUE",
    "CREATE INDEX person_name IF NOT EXISTS FOR (p:Person) ON (p.name)",
    "CREATE INDEX case_status IF NOT EXISTS FOR (c:Case) ON (c.status)",
]


async def init_graph_schema() -> None:
    driver = await get_graph_driver()
    async with driver.session() as session:
        for stmt in CONSTRAINTS_AND_INDEXES:
            try:
                await session.run(stmt)
            except Exception as e:
                # Log or pass if already exists/unsupported
                pass
