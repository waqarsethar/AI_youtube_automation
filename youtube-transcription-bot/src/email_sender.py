"""Email notification module"""
import logging
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
from pathlib import Path

class EmailSender:
    def __init__(self, config):
        self.config = config
        self.logger = logging.getLogger(__name__)
    
    def send_transcription_email(self, video_title: str, video_url: str, 
                                transcription: str, transcript_file: str) -> bool:
        try:
            msg = MIMEMultipart()
            msg['From'] = self.config.email_sender
            msg['To'] = self.config.email_recipient
            msg['Subject'] = f"New YouTube Transcription: {video_title}"
            
            body = f"""
New YouTube video transcription completed!

Video Title: {video_title}
Video URL: {video_url}

Transcription Preview:
{transcription[:500]}...

Full transcription attached.
"""
            msg.attach(MIMEText(body, 'plain'))
            
            if Path(transcript_file).exists():
                with open(transcript_file, 'rb') as f:
                    part = MIMEBase('application', 'octet-stream')
                    part.set_payload(f.read())
                encoders.encode_base64(part)
                part.add_header('Content-Disposition', f'attachment; filename={Path(transcript_file).name}')
                msg.attach(part)
            
            with smtplib.SMTP(self.config.smtp_server, self.config.smtp_port) as server:
                server.starttls()
                server.login(self.config.email_sender, self.config.email_password)
                server.sendmail(self.config.email_sender, self.config.email_recipient, msg.as_string())
            
            self.logger.info("Email sent successfully")
            return True
        except Exception as e:
            self.logger.error(f"Email error: {str(e)}")
            return False
