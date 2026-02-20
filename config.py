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

# Model configuration - Use Gemini 1.5 Flash (stable and widely available)
# Note: google.genai uses model names WITHOUT the "models/" prefix
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

# Other settings
MAX_RETRIES = 3
TIMEOUT_SECONDS = 30

# We removed the 'print' statements here so your "Signature" 
# doesn't show up in the logs on GitHub/Hugging Face.
