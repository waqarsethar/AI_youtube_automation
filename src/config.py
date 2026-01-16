# Configuration loader
import os
import sys

# Load environment variables
# In GitHub Actions, these are set via Secrets
EMAIL_SENDER = os.getenv('EMAIL_SENDER')
EMAIL_PASSWORD = os.getenv('EMAIL_PASSWORD') # App Password, not login password
EMAIL_RECEIVER = os.getenv('EMAIL_RECEIVER')
CHANNEL_ID = os.getenv('CHANNEL_ID') # ID of the YouTube channel to monitor

def validate_config():
    """Ensures all necessary environment variables are set."""
    required_vars = ['EMAIL_SENDER', 'EMAIL_PASSWORD', 'EMAIL_RECEIVER', 'CHANNEL_ID']
    missing = [var for var in required_vars if not os.getenv(var)]
    
    if missing:
        print(f"Error: Missing environment variables: {', '.join(missing)}")
        sys.exit(1)
