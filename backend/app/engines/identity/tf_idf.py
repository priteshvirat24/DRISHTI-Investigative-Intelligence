class IdentityScorer:
    """
    Scores identity matches while penalizing highly common names 
    to prevent false positives in the Graph database.
    """
    
    # Mock Document Frequency (DF) for common Indian names
    COMMON_NAMES_DF = {
        "ramesh": 0.85,
        "kumar": 0.90,
        "manjunath": 0.75,
        "mohammed": 0.88,
        "singh": 0.92,
        "patil": 0.70
    }
    
    @staticmethod
    def calculate_name_rareness_penalty(name: str) -> float:
        """
        Returns a penalty multiplier between 0.0 (very common) and 1.0 (very rare).
        """
        name_lower = name.lower()
        penalty = 1.0
        
        for common_name, df in IdentityScorer.COMMON_NAMES_DF.items():
            if common_name in name_lower:
                # If name is common, the confidence multiplier drops based on document frequency
                penalty *= (1.0 - (df * 0.5)) # Soft penalty
                
        return max(0.2, penalty) # Never penalize below 0.2

    @staticmethod
    def calculate_match_confidence(base_similarity: float, name1: str, name2: str, shared_attributes: int) -> float:
        """
        Calculates final match confidence. High base similarity on a common name
        is penalized unless there are corroborating shared attributes (like a phone number).
        """
        penalty1 = IdentityScorer.calculate_name_rareness_penalty(name1)
        penalty2 = IdentityScorer.calculate_name_rareness_penalty(name2)
        
        avg_penalty = (penalty1 + penalty2) / 2.0
        
        # Corroborating evidence (shared phone, vehicle, address) offsets the penalty
        corroboration_bonus = min(1.0, shared_attributes * 0.4)
        
        final_confidence = base_similarity * (avg_penalty + corroboration_bonus)
        return min(1.0, final_confidence)
