from typing import List, Dict, Any
from src.detectors.base import DetectionResult

class CorrelationEngine:
    def __init__(self):
        # Step 6.1.1: Define Correlation Rules
        self.rules = [
            {"trigger": ["Urgency Detector", "Claims Detector"], "impact": 1.5, "label": "Deceptive Pressure"},
            {"trigger": ["Authority Misuse Detector", "Urgency Detector"], "impact": 2.0, "label": "Scam Indicator"}
        ]

    def correlate(self, results: List[DetectionResult]) -> Dict[str, Any]:
        active_detectors = [res.detector_name for res in results if res.severity != "info"]
        correlations = []
        multiplier = 1.0

        for rule in self.rules:
            # Check if all triggers for a rule are present in findings
            if all(det in active_detectors for det in rule['trigger']):
                correlations.append(rule['label'])
                multiplier *= rule['impact']

        return {
            "applied_rules": correlations,
            "score_multiplier": multiplier
        }
