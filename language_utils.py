# language_utils.py
"""
Utilities for multi-language support and language detection.
"""
from typing import Dict, Any, Optional
import re

try:
    from langdetect import detect, DetectorFactory, LangDetectException
    # Set seed for consistent results
    DetectorFactory.seed = 0
    LANGDETECT_AVAILABLE = True
except ImportError:
    LANGDETECT_AVAILABLE = False
    print("⚠️ langdetect not installed. Language detection will be limited.")


# Language code to name mapping
LANGUAGE_NAMES = {
    "en": "English",
    "es": "Spanish",
    "fr": "French",
    "de": "German",
    "it": "Italian",
    "pt": "Portuguese",
    "ru": "Russian",
    "ja": "Japanese",
    "ko": "Korean",
    "zh-cn": "Chinese (Simplified)",
    "zh-tw": "Chinese (Traditional)",
    "ar": "Arabic",
    "hi": "Hindi",
    "nl": "Dutch",
    "sv": "Swedish",
    "pl": "Polish",
    "tr": "Turkish",
    "vi": "Vietnamese",
    "th": "Thai",
    "id": "Indonesian",
}


def detect_language(text: str) -> Dict[str, Any]:
    """
    Detect the language of the given text.
    
    Args:
        text: Input text to analyze
        
    Returns:
        Dictionary with language code, name, and confidence
    """
    if not text or not text.strip():
        return {
            "code": "unknown",
            "name": "Unknown",
            "confidence": 0.0
        }
    
    # Simple heuristic: check for non-ASCII characters
    has_non_ascii = bool(re.search(r'[^\x00-\x7F]', text))
    
    if LANGDETECT_AVAILABLE:
        try:
            lang_code = detect(text)
            return {
                "code": lang_code,
                "name": LANGUAGE_NAMES.get(lang_code, lang_code.upper()),
                "confidence": 0.9 if has_non_ascii else 0.95
            }
        except LangDetectException:
            # Fall back to simple detection
            pass
    
    # Fallback: assume English if all ASCII, unknown otherwise
    if has_non_ascii:
        return {
            "code": "unknown",
            "name": "Non-English (detection unavailable)",
            "confidence": 0.5
        }
    else:
        return {
            "code": "en",
            "name": "English",
            "confidence": 0.8
        }


def is_english(text: str) -> bool:
    """
    Quick check if text is likely in English.
    
    Args:
        text: Input text
        
    Returns:
        True if likely English, False otherwise
    """
    lang_info = detect_language(text)
    return lang_info["code"] == "en"


def get_language_name(lang_code: str) -> str:
    """
    Get the full language name from ISO 639-1 code.
    
    Args:
        lang_code: ISO 639-1 language code
        
    Returns:
        Full language name
    """
    return LANGUAGE_NAMES.get(lang_code.lower(), lang_code.upper())


def validate_language_code(lang_code: str) -> bool:
    """
    Validate if a language code is supported.
    
    Args:
        lang_code: Language code to validate
        
    Returns:
        True if valid, False otherwise
    """
    return lang_code.lower() in LANGUAGE_NAMES
