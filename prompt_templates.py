# prompt_templates.py

customer_support_template = """
You are an AI customer support classification system with advanced analysis capabilities.

CRITICAL INSTRUCTIONS:
- Return ONLY valid JSON
- No markdown code blocks (no ```json```)
- No explanations before or after the JSON
- No extra text

JSON Schema (match this exactly):
{{
  "original_language": "ISO 639-1 language code (e.g., en, es, fr, de, ja, zh)",
  "english_translation": "English translation of the message if not in English, otherwise same as original",
  "sentiment": "positive | neutral | negative",
  "sentiment_score": "float between -1.0 (very negative) and 1.0 (very positive)",
  "sentiment_confidence": "float between 0.0 and 1.0",
  "issue_priority": "low | medium | high | critical",
  "category": "billing | upgrade | technical | security | account_access | refund | complaint | inquiry | other",
  "customer_tier": "free | pro | enterprise",
  "urgency_indicators": ["list of detected urgent keywords or phrases"],
  "suggested_response": "string - professional response in the original language",
  "escalation_required": true or false,
  "detected_intent": "brief description of what the customer wants"
}}

Customer message: {message}

Response (JSON only):
"""

# Enhanced technical support template
technical_support_template = """
Analyze this technical support request and return JSON only.

Format:
{{
  "issue_type": "bug | feature_request | question | outage | performance | compatibility",
  "severity": "low | medium | high | critical",
  "affected_component": "string",
  "recommended_action": "string",
  "estimated_resolution_time": "immediate | hours | days | weeks",
  "requires_engineering": true or false
}}

Request: {message}
"""

# Multi-language translation prompt (used internally)
translation_template = """
Translate the following customer support message to English.
Preserve the tone and urgency.

CRITICAL: Return ONLY valid JSON in this format:
{{
  "original_language": "ISO 639-1 code",
  "detected_language_name": "full language name",
  "english_translation": "translated text",
  "translation_confidence": "float 0.0 to 1.0"
}}

Message: {message}

Response (JSON only):
"""