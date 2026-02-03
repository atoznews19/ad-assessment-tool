from typing import List, Tuple
from src.detectors.base import DetectionResult

class Scorer:
    def calculate_risk(self, results: List[DetectionResult], correlation_multiplier: float) -> Tuple[float, str]:
        # Step 6.2.2: Base Scoring
        if not results: return 0.0, "Low"
        
        base_score = sum([res.confidence for res in results if res.severity != "info"]) / len(results)
        final_score = min(base_score * correlation_multiplier, 1.0) # Normalize to 1.0

        # Step 6.3.1: Define Risk Levels
        if final_score >= 0.8:
            level = "CRITICAL"
        elif final_score >= 0.6:
            level = "HIGH"
        elif final_score >= 0.3:
            level = "MEDIUM"
        else:
            level = "LOW"

        return round(final_score, 2), level
