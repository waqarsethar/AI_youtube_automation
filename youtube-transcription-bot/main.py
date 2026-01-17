"""YouTube Video Transcription Automation"""
import os, sys, logging
from pathlib import Path
from datetime import datetime
from src.youtube_handler import YouTubeHandler
from src.transcriber import Transcriber
from src.email_sender import EmailSender
from src.config import Config
from src.utils import setup_logging, validate_environment

def main():
    logger = setup_logging()
    logger.info("Starting YouTube transcription automation")
    
    try:
        if not validate_environment():
            logger.error("Environment validation failed")
            sys.exit(1)
        
        config = Config()
        yt_handler = YouTubeHandler(config)
        transcriber = Transcriber(config)
        email_sender = EmailSender(config)
        
        channel_url = os.getenv('YOUTUBE_CHANNEL_URL', 'https://www.youtube.com/@NateHerkAIAutomation')
        logger.info(f"Checking channel: {channel_url}")
        
        latest_video = yt_handler.get_latest_video(channel_url)
        if not latest_video:
            logger.warning("No videos found")
            return
        
        video_id = latest_video['video_id']
        video_title = latest_video['title']
        video_url = latest_video['url']
        published_at = latest_video['published_at']
        
        logger.info(f"Latest video: {video_title}")
        
        if yt_handler.is_video_processed(video_id):
            logger.info(f"Video {video_id} already processed")
            return
        
        logger.info("Downloading audio...")
        audio_file = yt_handler.download_audio(video_url)
        if not audio_file:
            logger.error("Failed to download audio")
            return
        
        logger.info("Transcribing audio...")
        transcription = transcriber.transcribe(audio_file)
        if not transcription:
            logger.error("Transcription failed")
            return
        
        transcript_file = Path('transcriptions') / f"{video_id}.txt"
        transcript_file.parent.mkdir(exist_ok=True)
        
        with open(transcript_file, 'w', encoding='utf-8') as f:
            f.write(f"Title: {video_title}\n")
            f.write(f"URL: {video_url}\n")
            f.write(f"Published: {published_at}\n")
            f.write(f"Transcribed: {datetime.now().isoformat()}\n\n")
            f.write("="*80 + "\n\n")
            f.write(transcription)
        
        logger.info(f"Transcription saved to {transcript_file}")
        
        email_sent = email_sender.send_transcription_email(
            video_title=video_title,
            video_url=video_url,
            transcription=transcription,
            transcript_file=str(transcript_file)
        )
        
        if email_sent:
            logger.info("Email sent successfully")
            yt_handler.mark_video_processed(video_id)
        
        if audio_file.exists():
            audio_file.unlink()
        
        logger.info("Process completed successfully")
        
    except Exception as e:
        logger.error(f"Error: {str(e)}", exc_info=True)
        sys.exit(1)

if __name__ == "__main__":
    main()
