from dataclasses import dataclass, field
from datetime import datetime
import uuid
from typing import Dict, Optional

@dataclass(frozen=True) # Immutable (Frozen)
class Target:
    headline: Optional[str]
    body: Optional[str]
    cta: Optional[str] = None
    metadata: Dict = field(default_factory=dict)
    raw_input: str = ""
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    timestamp: str = field(default_factory=lambda: datetime.now().isoformat())

    def validate(self):
        if not self.headline and not self.body:
            raise ValueError("Target must have at least a headline or a body.")
