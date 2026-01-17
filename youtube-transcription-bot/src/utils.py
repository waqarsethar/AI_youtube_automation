"""Utility functions"""
import os
import logging
from pathlib import Path
from datetime import datetime

def setup_logging():
    log_dir = Path('logs')
    log_dir.mkdir(exist_ok=True)
    log_file = log_dir / f"transcription_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"
    
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[logging.FileHandler(log_file), logging.StreamHandler()]
    )
    return logging.getLogger(__name__)

def validate_environment():
    required = ['EMAIL_SENDER', 'EMAIL_PASSWORD', 'EMAIL_RECIPIENT']
    missing = [v for v in required if not os.getenv(v)]
    
    if missing:
        print(f"ERROR: Missing variables: {', '.join(missing)}")
        return False
    return True
