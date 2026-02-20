# 🚀 Step-by-Step Deployment to Hugging Face Spaces

## ✅ Your Project is Ready!

Everything is configured and tested. Follow these simple steps to deploy:

---

## 📋 **Step 1: Create Hugging Face Account**

1. Go to https://huggingface.co/join
2. Sign up (free account is fine)
3. Verify your email

---

## 📦 **Step 2: Create a New Space**

1. Go to https://huggingface.co/spaces
2. Click **"Create new Space"**
3. Fill in the details:
   - **Space name**: `ai-customer-support` (or your preferred name)
   - **License**: `MIT` (or your choice)
   - **Select SDK**: Choose **Gradio**
   - **Python version**: Select **3.10** or **3.11**
   - **Space hardware**: **CPU basic** (free tier)
   - **Visibility**: **Public** (or Private if you prefer)
4. Click **"Create Space"**

---

## 📁 **Step 3: Upload Files**

You need to upload these files to your Space:

### **Required Files:**
```
✅ app.py                      (main entry point)
✅ requirements.txt            (dependencies)
✅ config.py                   (configuration)
✅ gemini_client.py            (AI client)
✅ prompt_templates.py         (prompts)
✅ utils.py                    (business logic)
✅ language_utils.py           (multi-language support)
✅ sentiment_analyzer.py       (sentiment analysis)
✅ ticket_router.py            (ticket routing)
✅ gradio_app.py               (real AI interface)
✅ gradio_app_demo.py          (demo interface)
✅ README_HF.md                (rename to README.md when uploading)
```

### **How to Upload:**

**Option A: Web Interface (Easiest)**
1. Click **"Files"** tab in your Space
2. Click **"Add file"** → **"Upload files"**
3. Drag and drop all the files above
4. Rename `README_HF.md` to `README.md`
5. Click **"Commit changes to main"**

**Option B: Git (Advanced)**
```bash
# Clone your space
git clone https://huggingface.co/spaces/YOUR_USERNAME/ai-customer-support
cd ai-customer-support

# Copy all required files
cp /path/to/your/project/*.py .
cp /path/to/your/project/requirements.txt .
cp /path/to/your/project/README_HF.md README.md

# Commit and push
git add .
git commit -m "Initial deployment"
git push
```

---

## 🔑 **Step 4: Add API Key (Optional - for Real AI)**

If you want to use **real Gemini AI** instead of demo mode:

1. Get a valid Gemini API key from: https://aistudio.google.com/app/apikey
2. In your Hugging Face Space, go to **Settings** tab
3. Scroll to **"Repository secrets"**
4. Click **"New secret"**
5. Add:
   - **Name**: `GEMINI_API_KEY`
   - **Value**: Your Gemini API key (starts with `AIza...`)
6. Click **"Add secret"**
7. Restart your Space (it will auto-restart)

**Note:** If you skip this step, the app will run in **demo mode** (which still works great!).

---

## ✅ **Step 5: Wait for Build**

1. After uploading, Hugging Face will automatically build your app
2. Watch the **"Logs"** tab to see progress
3. Build usually takes 2-5 minutes
4. Once complete, you'll see: **"Running on public URL: https://..."**

---

## 🎉 **Step 6: Test Your App!**

1. Your app will be live at: `https://huggingface.co/spaces/YOUR_USERNAME/ai-customer-support`
2. Try the example messages
3. Test multi-language support (Spanish, French, etc.)
4. Check sentiment analysis and ticket routing

---

## 🔧 **Troubleshooting**

### Build Fails
- Check **Logs** tab for error messages
- Ensure all files are uploaded
- Verify `requirements.txt` is correct

### App Doesn't Start
- Make sure `app.py` is in the root directory
- Check Python version is 3.10+
- Review logs for missing dependencies

### API Errors (if using real AI)
- Verify your Gemini API key is valid
- Check the secret name is exactly `GEMINI_API_KEY`
- Restart the Space after adding secrets

---

## 🎨 **Customization**

After deployment, you can:
- Edit files directly in Hugging Face (Files tab → Edit file)
- Customize colors and branding in `gradio_app.py`
- Add your company logo
- Modify business rules in `utils.py`
- Add more teams in `ticket_router.py`

---

## 📊 **Monitoring**

- View usage stats in your Space's **Analytics** tab
- Check logs for errors or issues
- Monitor API quota if using Gemini API

---

## 🆘 **Need Help?**

- Hugging Face Docs: https://huggingface.co/docs/hub/spaces
- Gradio Docs: https://gradio.app/docs
- Community Forum: https://discuss.huggingface.co

---

## 🎊 **You're All Set!**

Your AI Customer Support System is ready to deploy! 🚀

Questions? Just ask!
