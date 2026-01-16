# Orchestrator
import sys
from src.config import validate_config, CHANNEL_ID
from src.monitor import get_latest_video, is_new_video, update_state
from src.transcriber import get_transcript
from src.notifier import send_email

def main():
    # 1. Validate Config
    validate_config()

    # 2. Check for new video
    print(f"Checking channel {CHANNEL_ID}...")
    video_id, title = get_latest_video(CHANNEL_ID)

    if not video_id:
        print("No videos found.")
        return

    if not is_new_video(video_id):
        print(f"Video '{title}' ({video_id}) already processed.")
        return

    print(f"New video detected: {title}")

    # 3. Transcribe
    transcript = get_transcript(video_id)
    
    if transcript:
        # 4. Notify
        subject = f"Transcript: {title}"
        body = f"Video URL: https://youtu.be/{video_id}\n\nTranscript:\n\n{transcript[:15000]}..." # Truncate if too long for email
        send_email(subject, body)
        print("Transcript sent.")
    else:
        print("Skipping email (no transcript found).")

    # 5. Update State
    update_state(video_id)
    print("State updated.")

if __name__ == "__main__":
    main()