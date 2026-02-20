---
title: AI Customer Support System
emoji: 🤖
colorFrom: blue
colorTo: purple
sdk: gradio
sdk_version: 4.44.0
app_file: app.py
pinned: false
---

# 🤖 AI Customer Support Classification System

An intelligent customer support system that automatically classifies, prioritizes, and routes support tickets using AI and business rules.

## ✨ Features

- **🌍 Multi-Language Support** - Detects and works with 20+ languages
- **😊 Sentiment Analysis** - Advanced scoring with confidence metrics
- **🎫 Smart Ticket Routing** - Automatic team and agent assignment
- **⚙️ Hybrid AI + Rules** - Combines AI flexibility with business logic
- **📊 Priority Management** - SLA-based prioritization

## 🚀 Try It Out!

1. Enter a customer message in any language
2. See instant classification and routing
3. View sentiment scores and priority levels
4. Get suggested responses

## 📝 Example Messages

- "I can't access my account and I need help urgently!"
- "Hola, quiero actualizar mi plan" (Spanish)
- "I think my account was hacked"
- "Your service is terrible! Cancel my subscription!"

## 🎯 Demo Mode

This app runs in **demo mode** with simulated AI responses. For production use with real AI:
1. Get a Gemini API key from [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Set it in your environment: `GEMINI_API_KEY=your_key_here`
3. Run `python gradio_app.py` for full AI-powered analysis

## 🛠️ Technology Stack

- **Gradio** - Web UI framework
- **Google Gemini** - AI/LLM (optional, demo works without it)
- **Python** - Backend logic
- **langdetect** - Language detection

## 📚 Learn More

Check out the full documentation in the repository!
