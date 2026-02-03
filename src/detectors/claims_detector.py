import time
import re
from src.detectors.base import BaseDetector, DetectionResult

class ClaimsDetector(BaseDetector):
    def get_name(self) -> str:
        return "Claims Detector"

    # Yeh method missing tha jiski wajah se error aa raha hai
    def get_version(self) -> str:
        return "0.1.0"

    def analyze(self, target) -> DetectionResult:
        start_time = time.time()
        findings = []
        
        # Pattern Database
        patterns = {
            "absolute": r"(?i)(100%|guaranteed|always|never|absolute)",
            "superlative": r"(?i)(best|fastest|#1|greatest)",
            "financial": r"(?i)(risk-free|money-back|instant profit)"
        }

        full_text = f"{target.headline} {target.body}"
        
        for category, pattern in patterns.items():
            matches = re.findall(pattern, full_text)
            if matches:
                findings.append(f"Detected {category} claims: {list(set(matches))}")

        # Step 10.2.2 Fix: Change > 2 to >= 2 to pass unit tests
        severity = "high" if len(findings) >= 2 else "medium"
        confidence = 0.9 if findings else 0.0

        return DetectionResult(
            detector_name=self.get_name(),
            detector_version=self.get_version(),
            findings=findings,
            confidence=confidence,
            severity=severity if findings else "info",
            execution_time=time.time() - start_time
        )
