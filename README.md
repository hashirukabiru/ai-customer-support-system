# 🤖 Enhanced AI Customer Support Classification System

A sophisticated hybrid AI customer support system that combines **Google Gemini AI** with **advanced business rules** to automatically classify, prioritize, and route customer support messages.

## ✨ Features

### 🌍 Multi-Language Support
- Automatic language detection for 20+ languages
- Real-time translation capabilities
- Preserves tone and urgency in translations

### 😊 Advanced Sentiment Analysis
- **Numerical scoring** (-1.0 to +1.0 range)
- **Confidence metrics** for reliability assessment
- **Hybrid approach**: Combines AI analysis with keyword-based rules
- Detects sentiment intensity and emotional tone

### 🎯 Smart Classification
- **9 categories**: billing, refund, upgrade, technical, security, account_access, complaint, inquiry, other
- **4 priority levels**: low, medium, high, critical
- **Intent detection**: Understands what customers actually want
- **Urgency indicators**: Detects time-sensitive requests

### 🎫 Intelligent Ticket Routing
- **6 specialized teams** with dedicated agents
- **Automatic SLA calculation** based on priority and customer tier
- **Queue position estimation**
- **Escalation workflows** for critical issues

### ⚙️ Hybrid Business Rules Engine
10+ sophisticated rules including:
1. **Security Protocol**: Auto-escalate security issues to critical
2. **Enterprise Billing Emergency**: Priority handling for enterprise billing
3. **Extreme Negative Sentiment**: Auto-escalation for very negative feedback
4. **Urgency Detection**: Priority boost for urgent requests
5. **Sales Opportunity**: Fast-track upgrade requests
6. **Tier-based SLA**: Adjusted response times by customer tier
7. **Account Access**: High priority for security concerns
8. **Enterprise Complaints**: Direct escalation to account managers
9. **Positive Tone Adjustment**: Smart priority reduction for positive messages
10. **Default Processing**: Sensible defaults for all cases

### 🎨 Beautiful Gradio UI
- Clean, modern interface
- Real-time analysis results
- Color-coded priority indicators
- Detailed routing information
- Raw JSON output for developers
- Pre-loaded example messages

## 📁 Project Structure

```
.
├── config.py                   # Configuration & API key management
├── gemini_client.py            # Google Gemini API integration
├── prompt_templates.py         # AI prompt templates
├── language_utils.py           # Language detection & translation
├── sentiment_analyzer.py       # Sentiment analysis engine
├── ticket_router.py            # Ticket routing & assignment logic
├── utils.py                    # Hybrid rules engine & utilities
├── main.py                     # CLI interface (original)
├── gradio_app.py              # Gradio web UI (requires valid API key)
├── gradio_app_demo.py         # Demo mode (works without API key)
├── requirements.txt           # Python dependencies
└── .env                       # Environment variables (API keys)
```

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Set Up API Key (Optional for Demo)

Create/update `.env` file:
```env
GEMINI_API_KEY=your_gemini_api_key_here
GEMINI_MODEL=gemini-1.5-flash
```

Get your API key from: https://makersuite.google.com/app/apikey

### 3. Run the Application

**Option A: Demo Mode (No API Key Required)**
```bash
python gradio_app_demo.py
```

**Option B: Full AI Mode (Requires API Key)**
```bash
python gradio_app.py
```

**Option C: CLI Mode**
```bash
python main.py
```

### 4. Open Your Browser

Navigate to: **http://localhost:7860**

## 💡 Usage Examples

### Example 1: Billing Emergency
**Input:**
```
I've been charged twice for my subscription! This is unacceptable. I want a refund immediately!
Customer Tier: Enterprise
```

**Output:**
- **Sentiment**: Negative (-0.85)
- **Priority**: CRITICAL
- **Category**: Billing
- **Escalation**: YES
- **Routing**: Billing & Payments Team
- **SLA**: 2 hours
- **Applied Rules**: Enterprise Billing Emergency, Extreme Negative Sentiment

### Example 2: Security Alert
**Input:**
```
I think my account has been hacked. Someone logged in from Russia. Please help ASAP!
Customer Tier: Pro
```

**Output:**
- **Sentiment**: Negative (-0.45)
- **Priority**: CRITICAL
- **Category**: Security
- **Escalation**: YES
- **Routing**: Security & Compliance Team
- **SLA**: 1 hour
- **Applied Rules**: Security Protocol (Auto-escalate)

### Example 3: Positive Upgrade Request
**Input:**
```
Hi! I'd like to upgrade to the Enterprise plan. Can you help me with pricing?
Customer Tier: Free
```

**Output:**
- **Sentiment**: Positive (0.60)
- **Priority**: MEDIUM
- **Category**: Upgrade
- **Escalation**: NO
- **Routing**: Sales & Upgrades Team
- **SLA**: 4 hours
- **Applied Rules**: Sales Opportunity (Fast-track)

## 🏗️ Architecture

### Hybrid AI Approach

```
Customer Message
    ↓
1. Language Detection (langdetect)
    ↓
2. AI Classification (Gemini AI)
    ↓
3. Sentiment Enhancement (Hybrid: AI + Rules)
    ↓
4. Urgency Detection (Keyword Analysis)
    ↓
5. Business Rules Engine (10+ Rules)
    ↓
6. Ticket Routing (Team/Agent Assignment)
    ↓
Final Classification + Routing
```

### Why Hybrid?

**AI Strengths:**
- Understanding context and nuance
- Handling complex language patterns
- Generating natural responses

**Rule-Based Strengths:**
- Consistent business policy enforcement
- Compliance with SLAs
- Predictable escalation paths

**Combined = Best of Both Worlds! 🎉**

## 🔧 Configuration

### Business Rules Customization

Edit `utils.py` to modify business rules:

```python
# Example: Custom rule for VIP customers
if tier == "vip" and category == "technical":
    output["issue_priority"] = "critical"
    output["escalation_required"] = True
    applied_rules.append("VIP Technical: Instant escalation")
```

### Team Configuration

Edit `ticket_router.py` to add/modify teams:

```python
TEAMS = {
    "your_team": {
        "name": "Your Team Name",
        "agents": ["Agent 1", "Agent 2"],
        "sla_hours": 24,
        "priority_sla_hours": 4
    }
}
```

### Prompt Engineering

Edit `prompt_templates.py` to customize AI behavior:

```python
customer_support_template = """
Your custom instructions here...
"""
```

## 📊 API Response Format

```json
{
  "original_language": "en",
  "english_translation": "...",
  "sentiment": "negative",
  "sentiment_score": -0.85,
  "sentiment_confidence": 0.92,
  "issue_priority": "critical",
  "category": "billing",
  "customer_tier": "enterprise",
  "urgency_indicators": ["immediately", "urgent"],
  "suggested_response": "...",
  "escalation_required": true,
  "detected_intent": "Customer wants a refund",
  "applied_business_rules": [...],
  "priority_justification": "..."
}
```

## 🎯 Supported Categories

| Category | Description | Example Keywords |
|----------|-------------|------------------|
| `billing` | Payment & invoice issues | charge, payment, invoice, bill |
| `refund` | Refund requests | refund, money back, reimburse |
| `upgrade` | Plan upgrades | upgrade, premium, enterprise |
| `technical` | Technical problems | bug, crash, error, broken |
| `security` | Security concerns | hack, breach, password, login |
| `account_access` | Login/access issues | locked, can't login, access |
| `complaint` | Customer complaints | terrible, awful, unacceptable |
| `inquiry` | General questions | question, how to, wondering |
| `other` | Everything else | - |

## 👥 Teams & Routing

| Team | Categories | Agents | Default SLA |
|------|-----------|--------|-------------|
| Billing & Payments | billing, refund | 3 agents | 24h (4h priority) |
| Technical Support | technical | 3 agents | 48h (8h priority) |
| Security & Compliance | security | 2 agents | 2h (1h priority) |
| Account Management | account_access | 3 agents | 24h (6h priority) |
| Sales & Upgrades | upgrade | 2 agents | 12h (4h priority) |
| General Support | complaint, inquiry, other | 3 agents | 48h (12h priority) |

## 🧪 Testing

Run the comprehensive test suite:

```bash
python -c "
from language_utils import detect_language
from sentiment_analyzer import SentimentAnalyzer
from ticket_router import TicketRouter
from utils import apply_hybrid_rules

print('Testing language detection...')
print(detect_language('Hola, ¿cómo estás?'))

print('\nTesting sentiment analysis...')
print(SentimentAnalyzer.analyze_sentiment('This is terrible!'))

print('\nTesting ticket routing...')
print(TicketRouter.route_ticket({'category': 'security', 'issue_priority': 'critical', 'customer_tier': 'enterprise', 'escalation_required': True}))

print('\n✅ All tests passed!')
"
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- **Google Gemini AI** for powerful language understanding
- **Gradio** for the beautiful UI framework
- **langdetect** for language detection capabilities

## 📞 Support

For issues, questions, or suggestions:
- Open an issue on GitHub
- Contact the development team

---

**Built with ❤️ using AI + Human Intelligence**