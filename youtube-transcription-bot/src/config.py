"""Configuration management"""
import os
from pathlib import Path
from dataclasses import dataclass

@dataclass
class Config:
    smtp_server: str
    smtp_port: int
    email_sender: str
    email_password: str
    email_recipient: str
    channel_url: str
    transcription_model: str
    data_dir: Path
    transcriptions_dir: Path
    processed_videos_file: Path
    
    def __init__(self):
        self.smtp_server = os.getenv('SMTP_SERVER', 'smtp.gmail.com')
        self.smtp_port = int(os.getenv('SMTP_PORT', '587'))
        self.email_sender = os.getenv('EMAIL_SENDER', '')
        self.email_password = os.getenv('EMAIL_PASSWORD', '')
        self.email_recipient = os.getenv('EMAIL_RECIPIENT', '')
        self.channel_url = os.getenv('YOUTUBE_CHANNEL_URL', 'https://www.youtube.com/@NateHerkAIAutomation')
        self.transcription_model = os.getenv('TRANSCRIPTION_MODEL', 'base')
        
        self.data_dir = Path('data')
        self.transcriptions_dir = Path('transcriptions')
        self.processed_videos_file = self.data_dir / 'processed_videos.txt'
        
        self.data_dir.mkdir(exist_ok=True)
        self.transcriptions_dir.mkdir(exist_ok=True)
