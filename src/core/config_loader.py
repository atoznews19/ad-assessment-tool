import yaml
import os
from pathlib import Path 
from typing import Dict, Any

class ConfigLoader:
    def __init__(self, config_path: str = None):
        # Step 12.1.1: Use Path for cross-platform compatibility
        if config_path:
            self.current_path = Path(config_path)
        else:
            # Platform-independent default path
            self.current_path = Path("config") / "default_config.yaml"
            
        self.config = self._load_yaml(self.current_path)

    def _load_yaml(self, path: Path) -> Dict[str, Any]:
        # Step 13.1.1: Fallback logic for standalone distribution
        if not path.exists():
            # Providing minimal hardcoded defaults if config file is missing
            return {
                "detectors": {
                    "claims_detector": {"enabled": True}
                },
                "scoring": {
                    "weights": {"claims": 1.0},
                    "thresholds": {"critical": 80, "high": 60}
                }
            }
        
        try:
            # Step 12.2.1: Use utf-8 encoding for cross-platform safety
            with open(path, 'r', encoding='utf-8') as f:
                data = yaml.safe_load(f)
                return data if data else {}
        except Exception:
            return {}

    def get(self, key_path: str, default: Any = None):
        """Step 11.2.1: Get nested config values using dot notation"""
        keys = key_path.split('.')
        value = self.config
        try:
            for k in keys:
                value = value[k]
            return value if value is not None else default
        except (KeyError, TypeError):
            return default
