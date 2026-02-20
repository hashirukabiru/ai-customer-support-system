# gemini_client.py
from google import genai
from config import GEMINI_API_KEY, GEMINI_MODEL
import json
import re

# Configure the Gemini API using new google.genai package
client = genai.Client(api_key=GEMINI_API_KEY)

# Generation config
generation_config = {
    "temperature": 0.1,  # Low temperature for consistent JSON output
    "top_p": 0.95,
    "max_output_tokens": 1024,
}


def clean_json_response(text: str) -> str:
    """
    Remove markdown code blocks and extra text from response.
    """
    # Remove ```json and ``` markers
    text = re.sub(r'```json\s*', '', text)
    text = re.sub(r'```\s*', '', text)
    
    # Try to extract JSON object
    json_match = re.search(r'\{.*\}', text, re.DOTALL)
    if json_match:
        return json_match.group(0)
    
    return text.strip()


def send_message_to_gemini(user_message: str, prompt_template: str, detected_language: str = "en") -> dict:
    """
    Send a message to Gemini and return structured JSON response.
    
    Args:
        user_message: The customer's message
        prompt_template: Template string with {message} placeholder
    
    Returns:
        Dictionary with structured response or error
    """
    # Format the prompt with language context
    prompt = prompt_template.format(
        message=user_message,
        language=detected_language
    )
    
    try:
        # Generate content using the new client
        response = client.models.generate_content(
            model=GEMINI_MODEL,
            contents=prompt,
            config=generation_config
        )
        
        # Get the text response
        raw_text = response.text
        
        # Clean the response
        cleaned_text = clean_json_response(raw_text)
        
        # Parse JSON
        parsed_json = json.loads(cleaned_text)
        
        return parsed_json
        
    except json.JSONDecodeError as e:
        print(f"⚠️ JSON Parse Error: {e}")
        print(f"Raw response: {raw_text if 'raw_text' in locals() else 'N/A'}")
        return {
            "error": "Model did not return valid JSON",
            "raw_response": raw_text if 'raw_text' in locals() else None
        }
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return {
            "error": str(e),
            "error_type": type(e).__name__
        }


def send_message_streaming(user_message: str, prompt_template: str):
    """
    Stream response from Gemini (optional, for real-time display).
    """
    prompt = prompt_template.format(message=user_message)
    
    try:
        response = client.models.generate_content(
            model=GEMINI_MODEL,
            contents=prompt,
            config={**generation_config, "stream": True}
        )
        
        full_text = ""
        for chunk in response:
            print(chunk.text, end='', flush=True)
            full_text += chunk.text
        
        print()  # New line after streaming
        return json.loads(clean_json_response(full_text))
        
    except Exception as e:
        return {"error": str(e)}