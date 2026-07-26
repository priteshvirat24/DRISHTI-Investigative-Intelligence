import hashlib
import json
from datetime import datetime

class BNSSCompliance:
    """
    Implements digital evidence chain-of-custody requirements under the 
    Bharatiya Nagarik Suraksha Sanhita (BNSS).
    """
    @staticmethod
    def generate_fir_hash(fir_data: dict) -> str:
        """
        Generates an immutable SHA-256 hash of the FIR payload upon ingestion.
        This hash acts as a tamper-proof seal for digital evidence.
        """
        # Ensure consistent ordering for hashing
        serialized_data = json.dumps(fir_data, sort_keys=True, separators=(',', ':'))
        return hashlib.sha256(serialized_data.encode('utf-8')).hexdigest()

    @staticmethod
    def verify_fir_hash(fir_data: dict, stored_hash: str) -> bool:
        """Verifies that the FIR data has not been altered since ingestion."""
        current_hash = BNSSCompliance.generate_fir_hash(fir_data)
        return current_hash == stored_hash
