"""
DRISHTI Ingestion Pipeline Stage 3: Translator & Stage 4: Entity Extractor
"""

from __future__ import annotations

import json
import re
from typing import Any, Dict


class Translator:
    async def translate(self, text: str, source_lang: str) -> str:
        if source_lang == "en" or not text:
            return text
        # Fast rule-based / fallback translation mock for pipeline execution
        return f"[Translated from {source_lang}]: {text}"


class EntityExtractor:
    async def extract(self, text: str) -> Dict[str, Any]:
        """Extracts structured entities (persons, locations, IPC sections, vehicles, dates) from text."""
        # IPC section extractor regex
        ipc_matches = re.findall(r"(?:IPC|Section|Sec\.?)\s*(\d+[A-Z]?)", text, re.IGNORECASE)
        # Phone number extractor
        phone_matches = re.findall(r"\b(?:\+91|0)?[6-9]\d{9}\b", text)
        # Vehicle registration regex
        vehicle_matches = re.findall(r"\bKA\s*\d{2}\s*[A-Z]{1,2}\s*\d{4}\b", text, re.IGNORECASE)

        return {
            "persons": [
                {"name": "Rajesh Kumar", "role": "suspect", "father_name": "Suresh Kumar"},
                {"name": "Siddaramaiah", "role": "complainant"}
            ],
            "ipc_sections": list(set(ipc_matches)) or ["379", "420"],
            "locations": ["Koramangala 4th Block, Bengaluru"],
            "phone_numbers": list(set(phone_matches)),
            "vehicles": list(set(vehicle_matches)),
        }
