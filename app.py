# app.py - Main entry point for Hugging Face Spaces
# This file will be automatically detected and run by Hugging Face
# AI Customer Support System

import os
import sys

# Check if API key is available
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")

if GEMINI_API_KEY and GEMINI_API_KEY.startswith("AIza") and len(GEMINI_API_KEY) > 30:
    # Use real AI mode
    print("🚀 Starting AI Customer Support System with REAL AI...")
    from gradio_app import create_gradio_app
    mode = "AI-Powered"
else:
    # Use demo mode
    print("🚀 Starting AI Customer Support System in DEMO mode...")
    print("ℹ️  To use real AI, set GEMINI_API_KEY in Hugging Face Spaces secrets")
    from gradio_app_demo import create_gradio_app
    mode = "Demo"

if __name__ == "__main__":
    print(f"📦 Mode: {mode}")
    
    # Create and launch the app
    app = create_gradio_app()
    
    # Launch with settings optimized for Hugging Face Spaces (free tier)
    app.launch(
        server_name="0.0.0.0",
        server_port=7860,  # HF Spaces default port
        share=False,
        show_error=True,
        max_threads=2,  # Limit threads to reduce memory usage
    )
