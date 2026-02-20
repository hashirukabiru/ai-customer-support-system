import os
from dotenv import load_dotenv

# Load environment variables from .env file
# On Hugging Face, it will ignore this and look at 'Secrets' instead
load_dotenv(override=True)

# Get API key - try both possible names
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")

# Validate API key exists (but don't print the key itself!)
if not GEMINI_API_KEY:
    raise ValueError(
        "API key not found! Please set GEMINI_API_KEY or GOOGLE_API_KEY in your .env file"
    )

# Model configuration - Use a stable default version
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "models/gemini-2.0-flash-exp")

# Other settings
MAX_RETRIES = 3
TIMEOUT_SECONDS = 30

# We removed the 'print' statements here so your "Signature" 
# doesn't show up in the logs on GitHub/Hugging Face.
