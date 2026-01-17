"""YouTube video handler"""
import logging
from pathlib import Path
from typing import Optional, Dict
import yt_dlp

class YouTubeHandler:
    def __init__(self, config):
        self.config = config
        self.logger = logging.getLogger(__name__)
    
    def get_latest_video(self, channel_url: str) -> Optional[Dict]:
        ydl_opts = {'quiet': True, 'no_warnings': True, 'extract_flat': True, 'playlistend': 1}
        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                playlist_url = f"{channel_url}/videos"
                info = ydl.extract_info(playlist_url, download=False)
                
                if not info or 'entries' not in info:
                    return None
                
                entries = list(info['entries'])
                if not entries:
                    return None
                
                latest = entries[0]
                return {
                    'video_id': latest['id'],
                    'title': latest['title'],
                    'url': f"https://www.youtube.com/watch?v={latest['id']}",
                    'published_at': latest.get('upload_date', 'Unknown')
                }
        except Exception as e:
            self.logger.error(f"Error getting latest video: {str(e)}")
            return None
    
    def download_audio(self, video_url: str) -> Optional[Path]:
        output_path = Path('data') / '%(id)s.%(ext)s'
        ydl_opts = {
            'format': 'bestaudio/best',
            'postprocessors': [{'key': 'FFmpegExtractAudio', 'preferredcodec': 'mp3', 'preferredquality': '192'}],
            'outtmpl': str(output_path),
            'quiet': True
        }
        
        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(video_url, download=True)
                audio_file = Path('data') / f"{info['id']}.mp3"
                return audio_file if audio_file.exists() else None
        except Exception as e:
            self.logger.error(f"Error downloading: {str(e)}")
            return None
    
    def is_video_processed(self, video_id: str) -> bool:
        if not self.config.processed_videos_file.exists():
            return False
        return video_id in self.config.processed_videos_file.read_text().splitlines()
    
    def mark_video_processed(self, video_id: str):
        with open(self.config.processed_videos_file, 'a') as f:
            f.write(f"{video_id}\n")
