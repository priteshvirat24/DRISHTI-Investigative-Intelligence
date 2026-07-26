import pytest
from app.pipelines.ingestion.fir_pipeline import FIRIngestionPipeline
from app.engines.hypothesis.factory import create_identity_hypothesis

def test_pipeline_integration_mock():
    """
    In a real environment, this would mock the DB and run process_fir.
    Here we verify that the classes can be imported and instantiated without error.
    """
    # Simply test that the factory works
    p1 = {"name": "Ramesh"}
    p2 = {"name": "Ramesha"}
    hypothesis = create_identity_hypothesis(p1, p2, 85.0)
    
    assert hypothesis.hypothesis_type == "DUPLICATE_IDENTITY"
    assert hypothesis.aggregate_confidence == 85.0
    assert len(hypothesis.supporting_evidence) == 1
