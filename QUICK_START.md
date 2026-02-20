# 🚀 Quick Start Guide

## What We Built Together 🎉

We've created an **Enhanced AI Customer Support Classification System** with these amazing features:

### ✨ New Features Added:

1. **🌍 Multi-Language Support**
   - Detects 20+ languages automatically
   - Works with English, Spanish, French, German, Japanese, Chinese, and more!

2. **😊 Advanced Sentiment Scoring**
   - Numerical scores from -1.0 (very negative) to +1.0 (very positive)
   - Confidence metrics
   - Hybrid AI + keyword-based analysis

3. **🎫 Intelligent Ticket Routing**
   - 6 specialized teams with dedicated agents
   - Automatic SLA calculation
   - Queue position estimation
   - Smart team assignment based on category and priority

4. **⚙️ Enhanced Business Rules (10+ Rules)**
   - Security auto-escalation
   - Enterprise billing priority
   - Urgency detection
   - Tier-based SLA adjustments
   - And much more!

5. **🎨 Beautiful Gradio UI**
   - Clean, modern interface
   - Real-time analysis
   - Color-coded priorities
   - Example messages for quick testing

---

## 📦 Installation (2 minutes)

```bash
# Install dependencies
pip install -r requirements.txt

# That's it! Ready to run!
```

---

## 🎮 Running the App

### **Option 1: Demo Mode (Recommended for First Try)**

```bash
python gradio_app_demo.py
```

✅ **No API key needed**  
✅ **Works immediately**  
✅ **Perfect for testing**

### **Option 2: Full AI Mode**

```bash
python gradio_app.py
```

⚠️ Requires valid Gemini API key in `.env`

### **Option 3: CLI Mode (Original)**

```bash
python main.py
```

---

## 🌐 Access the Web UI

Once running, open your browser to:

**http://localhost:7860**

---

## 🧪 Try These Examples

The UI has pre-loaded examples! Just select from the dropdown:

1. **Billing Issue (Negative)** - See how it handles angry customers
2. **Security Alert** - Watch auto-escalation in action
3. **Upgrade Request** - Sales opportunity routing
4. **Technical Problem** - Tier-based priority
5. **Positive Feedback** - Smart priority adjustment
6. **Multi-language (Spanish)** - Language detection
7. **Urgent Request** - Urgency indicator detection

---

## 📊 What Happens When You Submit?

```
Your Message
    ↓
🌍 Language Detection
    ↓
🤖 AI Analysis (Gemini or Mock)
    ↓
😊 Sentiment Scoring (Hybrid)
    ↓
🚨 Urgency Detection
    ↓
⚙️ Business Rules Applied
    ↓
🎫 Ticket Routed to Team
    ↓
📊 Results Displayed!
```

---

## 🎯 Understanding the Output

### Analysis Tab
- **Language**: Detected language and confidence
- **Sentiment**: Score (-1.0 to +1.0) with confidence
- **Classification**: Category, Priority, Tier
- **Urgency Indicators**: Detected urgent keywords
- **Intent**: What the customer wants
- **Business Rules**: Which rules were applied
- **Suggested Response**: AI-generated reply

### Ticket Routing Tab
- **Ticket ID**: Unique identifier (e.g., BIL-C-571778)
- **Team**: Assigned support team
- **Agent**: Specific agent assigned
- **SLA**: Response time guarantee
- **Queue Position**: Where in line
- **Routing Reason**: Why this assignment

### Raw JSON Tab
- Complete JSON output for developers

---

## 🔧 Customization

### Change Business Rules
Edit `utils.py` → `apply_hybrid_rules()` function

### Add Teams/Agents
Edit `ticket_router.py` → `TEAMS` dictionary

### Modify AI Prompts
Edit `prompt_templates.py` → Templates

### Adjust Sentiment Keywords
Edit `sentiment_analyzer.py` → Keyword lists

---

## 📁 Project Files Overview

| File | Purpose |
|------|---------|
| `gradio_app_demo.py` | **START HERE** - Demo UI (no API needed) |
| `gradio_app.py` | Full AI-powered UI |
| `language_utils.py` | Language detection (20+ languages) |
| `sentiment_analyzer.py` | Sentiment scoring engine |
| `ticket_router.py` | Team routing & SLA logic |
| `utils.py` | **Business rules engine** (10+ rules) |
| `gemini_client.py` | AI integration |
| `config.py` | Configuration management |
| `requirements.txt` | Dependencies |

---

## 🎨 UI Features

### Input Panel
- ✍️ Message text area
- 👤 Customer tier selector (Free/Pro/Enterprise)
- 🚀 Analyze button
- 🗑️ Clear button
- 📚 Example message dropdown

### Output Panel
- 🔍 **Analysis Tab**: Detailed classification results
- 🎫 **Routing Tab**: Ticket assignment info
- 📄 **JSON Tab**: Raw API response

### Visual Indicators
- 🟢 **Green**: Low priority, no escalation
- 🟡 **Yellow**: Medium priority
- 🟠 **Orange**: High priority
- 🔴 **Red**: Critical priority, escalated

---

## 💡 Pro Tips

1. **Test Different Tiers**: Same message + different tier = different priority!
2. **Watch the Rules**: See which business rules fire in the output
3. **Try Multiple Languages**: Type in Spanish, French, German, etc.
4. **Use Urgency Keywords**: Add "URGENT", "ASAP", "!!!" to see priority boost
5. **Mix Sentiments**: Positive + billing still gets routed to billing team

---

## 🐛 Troubleshooting

### "API Key not found" error
→ Use `gradio_app_demo.py` instead (no API needed)

### Port 7860 already in use
→ Change port in the `.launch()` call

### Module not found
→ Run `pip install -r requirements.txt`

---

## 🎓 Learning Resources

### Understand the Hybrid Approach
- **AI**: Handles nuance, context, language understanding
- **Rules**: Enforces business policies, SLAs, compliance
- **Combined**: Best of both worlds!

### Key Concepts
- **Sentiment Score**: -1.0 (very negative) to +1.0 (very positive)
- **Priority Levels**: low < medium < high < critical
- **Escalation**: Auto-routing to senior agents/managers
- **SLA**: Service Level Agreement (response time guarantee)

---

## 🚀 Next Steps

1. ✅ **Run the demo** - `python gradio_app_demo.py`
2. ✅ **Try examples** - Use the dropdown menu
3. ✅ **Test your messages** - Type your own customer messages
4. ✅ **Explore the code** - Check out `utils.py` for business rules
5. ✅ **Customize** - Adapt it to your business needs!

---

## 📞 Need Help?

- Check `README.md` for detailed documentation
- Review code comments in each file
- All files are well-documented with docstrings

---

**🎉 You're all set! Enjoy your new AI Customer Support System!**

Built with ❤️ using Gemini AI + Advanced Business Logic
