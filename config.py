import os
from dotenv import load_dotenv

# Load environment variables from .env file
# On Hugging Face, it will ignore this and look at 'Secrets' instead
load_dotenv(override=True)

# Get API key - try both possible names
# On HF Spaces, allow running without API key (demo mode)
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")

# Don't raise error if no key - allow demo mode on HF Spaces
if not GEMINI_API_KEY:
    print("⚠️  No API key found - running in DEMO mode")

# Model configuration - Use Gemini 2.5 Flash (latest and best performance)
# Note: google.genai client needs the FULL model name with "models/" prefix
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "models/gemini-2.5-flash")

# Other settings
MAX_RETRIES = 3
TIMEOUT_SECONDS = 30

# We removed the 'print' statements here so your "Signature" 
# doesn't show up in the logs on GitHub/Hugging Face.
