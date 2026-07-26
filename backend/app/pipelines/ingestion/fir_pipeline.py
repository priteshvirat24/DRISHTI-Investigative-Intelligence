"""
DRISHTI Master FIR Ingestion Pipeline
Raw FIR -> Clean -> Detect Lang -> Translate -> Extract -> Structure -> Resolution -> Graph -> Vector -> Hypothesis
"""

from __future__ import annotations

import hashlib
from datetime import datetime
from typing import Any, Dict
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.enums import FIRProcessingStatus
from app.models.case import Case, FIR
from app.pipelines.ingestion.cleaner import DataCleaner
from app.pipelines.ingestion.entity_extractor import EntityExtractor, Translator
from app.pipelines.ingestion.language_detector import LanguageDetector


class FIRIngestionPipeline:
    def __init__(self, db_session: AsyncSession) -> None:
        self.db = db_session
        self.cleaner = DataCleaner()
        self.lang_detector = LanguageDetector()
        self.translator = Translator()
        self.extractor = EntityExtractor()

    async def process_fir(self, fir_number: str, raw_text: str, district_id: Any, station_id: Any) -> FIR:
        # Stage 1: Cleaning
        cleaned_text = self.cleaner.clean(raw_text)

        # Content hash calculation for tamper-evidence
        content_hash = hashlib.sha256(cleaned_text.encode("utf-8")).hexdigest()

        # Stage 2: Language Detection
        detected_lang = self.lang_detector.detect_language(cleaned_text)

        # Stage 3: Translation
        translated_text = await self.translator.translate(cleaned_text, detected_lang)

        # Stage 4: Entity Extraction
        entities = await self.extractor.extract(translated_text or cleaned_text)

        # Stage 5: Structured Object Creation (Case & FIR)
        case = Case(
            case_number=f"CASE/{fir_number}",
            district_id=district_id,
            station_id=station_id,
            title=f"Investigation for FIR {fir_number}",
            opened_at=datetime.utcnow(),
        )
        self.db.add(case)
        await self.db.flush()

        fir = FIR(
            fir_number=fir_number,
            case_id=case.id,
            registered_at=datetime.utcnow(),
            original_text=raw_text,
            original_language=detected_lang,
            translated_text=translated_text,
            summary=f"Automated summary for FIR {fir_number}",
            extracted_entities=entities,
            ipc_sections=entities.get("ipc_sections", []),
            processing_status=FIRProcessingStatus.INDEXED,
            content_hash=content_hash,
        )
        self.db.add(fir)
        await self.db.commit()
        await self.db.refresh(fir)

        # Trigger background intelligence tasks (Phase 2 Integration)
        from app.workers.intelligence_tasks import (
            run_identity_resolution_task,
            run_crime_dna_task,
            run_narrative_intelligence_task,
            run_graph_update_task
        )
        
        fir_id_str = str(fir.id) if hasattr(fir, "id") and fir.id else fir_number
        case_id_str = str(case.id) if hasattr(case, "id") and case.id else case.case_number
        text_to_process = translated_text or cleaned_text
        
        run_narrative_intelligence_task.delay(fir_id_str, text_to_process)
        run_identity_resolution_task.delay(fir_id_str)
        run_crime_dna_task.delay(fir_id_str, case_id_str)
        run_graph_update_task.delay(fir_id_str)

        return fir

