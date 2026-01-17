# YouTube Video Transcription Automation

Automated YouTube video transcription with email delivery using GitHub Actions.

## Setup

1. Get Gmail App Password from Google Account Settings
2. Configure GitHub Secrets in repository settings
3. Enable GitHub Actions
4. Done!

## Required Secrets

- EMAIL_SENDER
- EMAIL_PASSWORD
- EMAIL_RECIPIENT
- YOUTUBE_CHANNEL_URL

## Local Testing

```bash
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your credentials
python main.py
```

See full documentation for details.
