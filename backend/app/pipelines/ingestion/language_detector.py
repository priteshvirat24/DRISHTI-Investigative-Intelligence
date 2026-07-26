"""
DRISHTI Ingestion Pipeline Stage 2: Language Detector
"""

from __future__ import annotations

from langdetect import detect, DetectorFactory

DetectorFactory.seed = 0


class LanguageDetector:
    def detect_language(self, text: str) -> str:
        try:
            lang = detect(text)
            if lang in ("kn", "hi", "en", "ta", "te"):
                return lang
            return "en"
        except Exception:
            return "en"
