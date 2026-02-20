# 🚀 Deployment Guide - Hugging Face Spaces

This guide will help you deploy your AI Customer Support System to Hugging Face Spaces.

## 📋 Prerequisites

1. **Hugging Face Account** - Sign up at [huggingface.co](https://huggingface.co/join)
2. **Git installed** on your machine
3. **Python 3.8+** for local testing

---

## 🎯 Step-by-Step Deployment

### 1️⃣ Create a New Space

1. Go to [Hugging Face Spaces](https://huggingface.co/spaces)
2. Click **"Create new Space"**
3. Fill in the details:
   - **Space name**: `ai-customer-support` (or your choice)
   - **License**: MIT or Apache 2.0
   - **SDK**: Select **Gradio**
   - **Hardware**: CPU (free tier is fine for demo)
   - **Visibility**: Public or Private

4. Click **"Create Space"**

### 2️⃣ Prepare Your Files

Make sure you have these files ready:
```
✅ app.py                    # Main entry point
✅ gradio_app_demo.py        # Demo app logic
✅ requirements.txt          # Dependencies
✅ README_HF.md             # Space description
✅ config.py                # Configuration
✅ utils.py                 # Business rules
✅ language_utils.py        # Language detection
✅ sentiment_analyzer.py    # Sentiment scoring
✅ ticket_router.py         # Ticket routing
✅ prompt_templates.py      # Prompts
✅ .gitignore              # Ignore unnecessary files
```

### 3️⃣ Deploy to Hugging Face

#### Option A: Using Git (Recommended)

```bash
# Clone your new Space
git clone https://huggingface.co/spaces/YOUR_USERNAME/ai-customer-support
cd ai-customer-support

# Copy your files
cp app.py .
cp gradio_app_demo.py .
cp requirements.txt .
cp *.py .  # Copy all Python files
cp README_HF.md README.md  # Rename for HF Spaces

# Commit and push
git add .
git commit -m "Initial deployment of AI Customer Support System"
git push
```

#### Option B: Using Web Interface

1. Go to your Space's **"Files"** tab
2. Click **"Add file"** → **"Upload files"**
3. Upload all the files listed above
4. Rename `README_HF.md` to `README.md`
5. Commit changes

### 4️⃣ Verify Deployment

1. Wait 30-60 seconds for the Space to build
2. You should see: **"Running"** status
3. The app will be available at: `https://huggingface.co/spaces/YOUR_USERNAME/ai-customer-support`

---

## 🔧 Configuration for Production

### Using Real Gemini API (Optional)

1. In your Space, go to **Settings** → **Variables and secrets**
2. Add a new secret:
   - **Name**: `GEMINI_API_KEY`
   - **Value**: Your Gemini API key
3. Update `app.py` to use the real API instead of demo mode

### Modify `app.py` for Production:
```python
# app.py
import os
from gradio_app import create_gradio_app  # Import real app instead of demo

if __name__ == "__main__":
    if os.getenv("GEMINI_API_KEY"):
        print("🤖 Running with REAL AI")
        from gradio_app import create_gradio_app
    else:
        print("📦 Running in DEMO mode")
        from gradio_app_demo import create_gradio_app
    
    app = create_gradio_app()
    app.launch(server_name="0.0.0.0", server_port=7860)
```

---

## 🎨 Customization Tips

### Update the Space Theme
Edit the README.md header:
```yaml
---
title: My Custom Support System
emoji: 🎯
colorFrom: green
colorTo: blue
---
```

### Add Custom Domain
- Available for Pro subscribers
- Go to Settings → Custom domain

### Enable GPU (if needed)
- Settings → Hardware → Upgrade to GPU
- Costs apply for GPU instances

---

## 🐛 Troubleshooting

### Build Failed
- Check `requirements.txt` for typos
- Ensure all imports are available
- View build logs in the Space

### App Not Loading
- Check for port conflicts (use 7860)
- Verify `app.py` is the entry point
- Check application logs

### Import Errors
- Add missing dependencies to `requirements.txt`
- Rebuild the Space

---

## 📊 Monitor Your Space

- **Usage Stats**: View in Space settings
- **Logs**: Check application logs for errors
- **Analytics**: See visitor count and interactions

---

## 🔄 Update Your Space

```bash
# Make changes locally
git add .
git commit -m "Update: your changes"
git push

# Space will automatically rebuild
```

---

## 💡 Next Steps

1. ✅ Share your Space link with users
2. 📝 Add more examples and documentation
3. 🎨 Customize the UI theme
4. 🔒 Add authentication (if needed)
5. 📊 Integrate analytics
6. 🚀 Scale to GPU if traffic increases

---

**Need help?** Check [Hugging Face Spaces Documentation](https://huggingface.co/docs/hub/spaces)
