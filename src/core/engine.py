import uuid
import time
from datetime import datetime
from typing import List, Dict, Any
from src.detectors.base import DetectionResult
from src.core.correlator import CorrelationEngine 
from src.core.scorer import Scorer
from src.utils.logger import logger 
from src.core.config_loader import ConfigLoader # Added for Phase 11

class AssessmentEngine:
    def __init__(self, config_path: str = None):
        # Step 11.2.1: Initialize Configuration Loader
        self.config = ConfigLoader(config_path)
        self.detectors = []
        self.session_id = ""
        self.start_time = None
        # Initialize Phase 6 components
        self.correlator = CorrelationEngine()
        self.scorer = Scorer()

    def register_detector(self, detector):
        """Step 5.1.1: Register detector to the registry"""
        self.detectors.append(detector)
        logger.debug(f"Detector registered: {detector.__class__.__name__}")

    def _initialize_session(self):
        """Step 5.2.1: Create unique session metadata"""
        self.start_time = datetime.now()
        timestamp = self.start_time.strftime("%Y%m%d_%H%M%S")
        unique_part = str(uuid.uuid4())[:6]
        self.session_id = f"SES_{timestamp}_{unique_part}"
        logger.info(f"New session initialized", extra={'session_id': self.session_id})

    def run_all(self, target) -> Dict[str, Any]:
        """Step 5, 6, 8, 9 & 11: Orchestration with Configuration Control"""
        self._initialize_session()
        results = []
        failed_detectors = [] 
        
        total_start = time.time()
        
        for detector in self.detectors:
            # Step 11.3.1: Runtime Configuration check (Enable/Disable)
            det_key = detector.get_name().lower().replace(" ", "_")
            is_enabled = self.config.get(f"detectors.{det_key}.enabled", True)
            
            if not is_enabled:
                logger.info(f"Skipping detector (disabled in config): {detector.get_name()}")
                continue

            if hasattr(detector, 'is_enabled') and not detector.is_enabled():
                logger.warning(f"Skipping disabled detector instance: {detector.__class__.__name__}")
                continue
                
            det_start = time.time()
            try:
                res = detector.analyze(target)
                results.append(res)
                
                logger.debug(
                    f"Detector {res.detector_name} completed", 
                    extra={'duration': f"{time.time() - det_start:.4f}s"}
                )
            except Exception as e:
                error_msg = str(e)
                failed_detectors.append({
                    "detector": getattr(detector, 'get_name', lambda: 'Unknown')(),
                    "error": error_msg
                })
                logger.error(f"Detector failure: {error_msg}", extra={'session_id': self.session_id})

        # --- Phase 6: Correlation & Scoring Logic ---
        correlation_data = self.correlator.correlate(results)
        
        final_score, risk_level = self.scorer.calculate_risk(
            results, 
            correlation_data['score_multiplier']
        )

        execution_duration = time.time() - total_start
        
        logger.info(
            f"Analysis completed. Risk: {risk_level}", 
            extra={'duration': f"{execution_duration:.2f}s"}
        )

        return {
            "session_id": self.session_id,
            "timestamp": self.start_time.isoformat(),
            "execution_time": f"{execution_duration:.2f}s",
            "results": results,
            "errors": failed_detectors, 
            "target_id": getattr(target, 'id', 'N/A'),
            "status": "partial" if failed_detectors else "success",
            "analysis": {
                "score": final_score,
                "risk_level": risk_level,
                "correlations": correlation_data['applied_rules']
            }
        }
