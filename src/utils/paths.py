from pathlib import Path
import os

class PathManager:
    @staticmethod
    def get_output_dir(custom_path: str = "output"):
        # Sub-step 12.1.1: Platform-independent paths
        path = Path(custom_path)
        if not path.exists():
            path.mkdir(parents=True, exist_ok=True)
        return path

    @staticmethod
    def normalize_line_endings(text: str) -> str:
        # Sub-step 12.1.2: Normalize line endings to \n
        return text.replace('\r\n', '\n').replace('\r', '\n')
