# Handles transcription
from youtube_transcript_api import YouTubeTranscriptApi, TranscriptsDisabled, NoTranscriptFound

def get_transcript(video_id):
    """
    Downloads and formats the transcript for a given video ID.
    Returns a string of the full text or None if failed.
    """
    try:
        transcript_list = YouTubeTranscriptApi.get_transcript(video_id)
        
        # Combine all text entries into a single readable block
        full_text = " ".join([entry['text'] for entry in transcript_list])
        return full_text
        
    except (TranscriptsDisabled, NoTranscriptFound):
        print(f"No transcript available for video {video_id}.")
        return None
    except Exception as e:
        print(f"Error transcribing video {video_id}: {e}")
        return None