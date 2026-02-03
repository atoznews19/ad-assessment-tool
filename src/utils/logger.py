import logging
from logging.handlers import RotatingFileHandler
import os
import json
from datetime import datetime

# Step 9.1.3: Configure Log Outputs
LOG_DIR = "logs"
if not os.path.exists(LOG_DIR):
    os.makedirs(LOG_DIR)

class JSONFormatter(logging.Formatter):
    """Sub-step 9.2.2: Structured Logging (JSON)"""
    def format(self, record):
        log_record = {
            "timestamp": datetime.fromtimestamp(record.created).isoformat(),
            "level": record.levelname,
            "module": record.module,
            "message": record.getMessage(),
            "session_id": getattr(record, 'session_id', 'N/A')
        }
        return json.dumps(log_record)

def setup_logger():
    logger = logging.getLogger("AgentAD")
    logger.setLevel(logging.DEBUG)

    # File Handler (Rotating to prevent huge files - Step 9.1.3)
    file_handler = RotatingFileHandler(
        f"{LOG_DIR}/audit.log", maxBytes=10**6, backupCount=5
    )
    file_handler.setFormatter(JSONFormatter())
    
    # Console Handler (For development)
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(logging.Formatter('%(levelname)s: %(message)s'))

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
    return logger

logger = setup_logger()
