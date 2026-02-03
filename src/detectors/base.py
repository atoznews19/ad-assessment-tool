from abc import ABC, abstractmethod
from datetime import datetime
from typing import List, Dict, Any
from dataclasses import dataclass, field

@dataclass
class DetectionResult:
    """Sub-step 4.1.2: Standard output for all detectors"""
    detector_name: str
    detector_version: str
    findings: List[str]
    confidence: float  # 0.0 to 1.0
    severity: str      # low/medium/high
    metadata: Dict[str, Any] = field(default_factory=dict)
    timestamp: str = field(default_factory=lambda: datetime.now().isoformat())
    execution_time: float = 0.0

class BaseDetector(ABC):
    """Sub-step 4.1.1: Detector Interface"""
    
    @abstractmethod
    def get_name(self) -> str:
        pass

    @abstractmethod
    def get_version(self) -> str:
        return "0.1.0"

    @abstractmethod
    def analyze(self, target) -> DetectionResult:
        pass

    def is_enabled(self) -> bool:
        return True
