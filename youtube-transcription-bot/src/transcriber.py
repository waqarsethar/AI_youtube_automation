"""Audio transcription using Whisper"""
import logging
from pathlib import Path
from typing import Optional
import whisper

class Transcriber:
    def __init__(self, config):
        self.config = config
        self.logger = logging.getLogger(__name__)
        self.model = None
    
    def load_model(self):
        if self.model is None:
            self.logger.info(f"Loading Whisper model: {self.config.transcription_model}")
            self.model = whisper.load_model(self.config.transcription_model)
    
    def transcribe(self, audio_file: Path) -> Optional[str]:
        if not audio_file.exists():
            return None
        
        try:
            self.load_model()
            self.logger.info("Starting transcription...")
            result = self.model.transcribe(str(audio_file), fp16=False, verbose=False)
            return result['text'].strip()
        except Exception as e:
            self.logger.error(f"Transcription error: {str(e)}")
            return None
