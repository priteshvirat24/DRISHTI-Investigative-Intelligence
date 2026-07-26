"""
DRISHTI Neo4j Graph Driver Management
"""

from __future__ import annotations

from typing import Optional
from neo4j import AsyncGraphDatabase, AsyncDriver
from app.core.config import get_settings

_driver: Optional[AsyncDriver] = None


async def get_graph_driver() -> AsyncDriver:
    global _driver
    if _driver is None:
        settings = get_settings()
        _driver = AsyncGraphDatabase.driver(
            settings.neo4j_uri,
            auth=(settings.neo4j_user, settings.neo4j_password.get_secret_value()),
        )
    return _driver


async def close_graph_driver() -> None:
    global _driver
    if _driver is not None:
        await _driver.close()
        _driver = None
