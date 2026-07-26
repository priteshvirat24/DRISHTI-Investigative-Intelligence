"""
DRISHTI Ingestion Pipeline Stage 1: Cleaner
"""

from __future__ import annotations

import re
import unicodedata


class DataCleaner:
    def clean(self, text: str) -> str:
        if not text:
            return ""
        # Unicode normalization (NFC)
        text = unicodedata.normalize("NFC", text)
        # Remove control characters
        text = "".join(ch for ch in text if unicodedata.category(ch)[0] != "C" or ch in ("\n", "\r", "\t"))
        # Collapse multiple blank lines
        text = re.sub(r"\n\s*\n+", "\n\n", text)
        # Collapse multiple spaces
        text = re.sub(r"[ \t]+", " ", text)
        return text.strip()
