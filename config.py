# config.py
from dotenv import load_dotenv
import os

# Load environment variables from .env file (override=True ensures latest values)
load_dotenv(override=True)

# Get API key - try both possible names
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")

# Validate API key exists
if not GEMINI_API_KEY:
    raise ValueError(
        "API key not found! Please set GEMINI_API_KEY or GOOGLE_API_KEY in your .env file"
    )

# Model configuration
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "models/gemini-2.5-flash")  # Default fallback

# Other settings
MAX_RETRIES = 3
TIMEOUT_SECONDS = 30

print(f"✅ Config loaded successfully")
print(f"📦 Using model: {GEMINI_MODEL}")