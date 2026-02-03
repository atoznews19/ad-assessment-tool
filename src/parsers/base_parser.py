import re
import json
from typing import Optional, Dict
from src.models.target import Target

class BaseParser:
    def normalize_text(self, text: str) -> str:
        """Step 3.3: Character & Whitespace Normalization"""
        if not text: return ""
        # Remove special quotes and normalize dashes
        text = text.replace('“', '"').replace('”', '"').replace("’", "'")
        # Collapse multiple whitespaces and trim
        text = re.sub(r'\s+', ' ', text).strip()
        return text

    def extract_cta(self, text: str) -> Optional[str]:
        """Step 3.4.3: Extract Call-to-Action based on patterns"""
        patterns = [r"(?i)click here", r"(?i)learn more", r"(?i)sign up", r"(?i)buy now"]
        for pattern in patterns:
            match = re.search(pattern, text)
            if match:
                return match.group()
        return None

    def parse(self, raw_input: str, metadata: Dict = None) -> Target:
        """Main parsing method"""
        normalized = self.normalize_text(raw_input)
        
        # Simple extraction logic: First line as headline, rest as body
        lines = normalized.split('.', 1)
        headline = lines[0].strip() if len(lines) > 0 else "No Headline"
        body = lines[1].strip() if len(lines) > 1 else ""
        
        cta = self.extract_cta(normalized)

        target = Target(
            headline=headline,
            body=body,
            cta=cta,
            metadata=metadata or {},
            raw_input=raw_input
        )
        target.validate()
        return target
