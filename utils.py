# utils.py
import json
from typing import Dict, Any
from sentiment_analyzer import SentimentAnalyzer


def parse_json(response_text: str) -> dict:
    """
    Parse Gemini API JSON response safely.
    
    Args:
        response_text: Raw text response
    
    Returns:
        Parsed dictionary or error dict
    """
    try:
        return json.loads(response_text)
    except json.JSONDecodeError as e:
        return {
            "error": "Invalid JSON",
            "details": str(e),
            "raw_text": response_text[:200]  # First 200 chars for debugging
        }


def apply_hybrid_rules(output: Dict[str, Any]) -> Dict[str, Any]:
    """
    Apply enhanced business logic rules on top of AI classification.
    This is the "hybrid" part - AI + Rules + Advanced Analytics.
    
    Args:
        output: Dictionary from Gemini response
    
    Returns:
        Modified dictionary with adjusted priority/escalation and analytics
    """
    # Handle error responses
    if "error" in output:
        return output
    
    # Extract values with defaults
    sentiment = output.get("sentiment", "neutral")
    sentiment_score = output.get("sentiment_score", 0.0)
    category = output.get("category", "other")
    tier = output.get("customer_tier", "free")
    urgency_indicators = output.get("urgency_indicators", [])
    
    # Initialize tracking
    applied_rules = []
    
    # RULE 1: Security issues = ALWAYS critical and escalate
    if category == "security":
        output["issue_priority"] = "critical"
        output["escalation_required"] = True
        applied_rules.append("Security Protocol: Auto-escalate to Security Team")
    
    # RULE 2: Refund/Billing + Negative sentiment = High priority based on tier
    elif category in ["billing", "refund"] and (sentiment == "negative" or sentiment_score < -0.3):
        if tier == "enterprise":
            output["issue_priority"] = "critical"
            output["escalation_required"] = True
            applied_rules.append("Enterprise Billing Emergency: Critical priority")
        elif tier == "pro":
            output["issue_priority"] = "high"
            output["escalation_required"] = True
            applied_rules.append("Pro Billing Issue: High priority escalation")
        else:
            output["issue_priority"] = "medium"
            output["escalation_required"] = False
            applied_rules.append("Standard Billing: Medium priority")
    
    # RULE 3: Very negative sentiment (score < -0.7) = Auto escalate regardless
    elif sentiment_score < -0.7:
        if output.get("issue_priority") not in ["critical", "high"]:
            output["issue_priority"] = "high"
        output["escalation_required"] = True
        applied_rules.append("Extreme Negative Sentiment: Auto-escalation triggered")
    
    # RULE 4: Multiple urgency indicators = Increase priority
    elif len(urgency_indicators) >= 2:
        current_priority = output.get("issue_priority", "low")
        priority_map = {"low": "medium", "medium": "high", "high": "critical"}
        output["issue_priority"] = priority_map.get(current_priority, "high")
        applied_rules.append(f"Urgency Detected ({len(urgency_indicators)} indicators): Priority increased")
    
    # RULE 5: Upgrade requests = Medium priority, fast-track for sales
    elif category == "upgrade":
        output["issue_priority"] = "medium"
        output["escalation_required"] = False
        applied_rules.append("Sales Opportunity: Fast-track to Sales Team")
    
    # RULE 6: Technical issues - tier-based priority
    elif category == "technical":
        if tier == "enterprise":
            output["issue_priority"] = "high"
            applied_rules.append("Enterprise Technical: High priority SLA")
        elif tier == "pro":
            output["issue_priority"] = "medium"
            applied_rules.append("Pro Technical: Standard priority")
        else:
            output["issue_priority"] = "low"
            applied_rules.append("Free Technical: Community support priority")
    
    # RULE 7: Account access issues = High priority (security concern)
    elif category == "account_access":
        output["issue_priority"] = "high"
        output["escalation_required"] = True
        applied_rules.append("Account Access: Security concern - escalated")
    
    # RULE 8: Complaint category + enterprise = Always escalate
    elif category == "complaint" and tier == "enterprise":
        output["issue_priority"] = "high"
        output["escalation_required"] = True
        applied_rules.append("Enterprise Complaint: Escalated to account manager")
    
    # RULE 9: Positive sentiment on technical/billing = Lower priority
    elif sentiment == "positive" and category in ["technical", "billing"]:
        if output.get("issue_priority") == "high":
            output["issue_priority"] = "medium"
        applied_rules.append("Positive Tone: Priority adjusted down")
    
    # RULE 10: Default for everything else
    else:
        if not output.get("issue_priority"):
            output["issue_priority"] = "low"
        if "escalation_required" not in output:
            output["escalation_required"] = False
        applied_rules.append("Standard Processing: Default priority")
    
    # Add applied rules to output for transparency
    output["applied_business_rules"] = applied_rules
    
    # Add priority justification
    output["priority_justification"] = _generate_priority_justification(
        output, sentiment_score, tier, urgency_indicators
    )
    
    return output


def _generate_priority_justification(output: Dict[str, Any], sentiment_score: float, 
                                     tier: str, urgency_indicators: list) -> str:
    """
    Generate a human-readable justification for the priority level.
    
    Args:
        output: Current classification output
        sentiment_score: Numerical sentiment score
        tier: Customer tier
        urgency_indicators: List of urgency keywords
        
    Returns:
        Justification string
    """
    category = output.get("category", "other")
    priority = output.get("issue_priority", "low")
    
    justifications = []
    
    # Category factor
    if category in ["security", "account_access"]:
        justifications.append("security-critical category")
    elif category in ["billing", "refund"]:
        justifications.append("financial impact")
    
    # Tier factor
    if tier == "enterprise":
        justifications.append("enterprise customer (premium SLA)")
    elif tier == "pro":
        justifications.append("pro customer")
    
    # Sentiment factor
    if sentiment_score < -0.5:
        justifications.append("highly negative sentiment")
    elif sentiment_score > 0.5:
        justifications.append("positive sentiment")
    
    # Urgency factor
    if len(urgency_indicators) >= 2:
        justifications.append(f"high urgency ({len(urgency_indicators)} indicators)")
    
    if justifications:
        return f"Priority '{priority}' assigned due to: {', '.join(justifications)}"
    else:
        return f"Standard '{priority}' priority for {category} request"


def validate_response_structure(response: dict) -> bool:
    """
    Validate that response has required fields.
    
    Args:
        response: Dictionary to validate
    
    Returns:
        True if valid, False otherwise
    """
    required_fields = [
        "sentiment",
        "issue_priority",
        "category",
        "customer_tier",
        "suggested_response",
        "escalation_required"
    ]
    
    return all(field in response for field in required_fields)


def format_response_for_display(response: dict) -> str:
    """
    Format the response nicely for console display with enhanced information.
    
    Args:
        response: Dictionary response
    
    Returns:
        Formatted string
    """
    if "error" in response:
        return f"❌ ERROR: {response['error']}"
    
    lines = [
        "=" * 60,
        "📊 ENHANCED CUSTOMER SUPPORT ANALYSIS",
        "=" * 60,
    ]
    
    # Language info
    if response.get("original_language"):
        lang = response.get("original_language", "N/A")
        lines.append(f"🌍 Language: {lang.upper()}")
    
    # Sentiment with score
    sentiment = response.get('sentiment', 'N/A').upper()
    score = response.get('sentiment_score', 0.0)
    confidence = response.get('sentiment_confidence', 0.0)
    lines.append(f"😊 Sentiment: {sentiment} (Score: {score:.2f}, Confidence: {confidence:.0%})")
    
    # Priority and category
    lines.extend([
        f"🎯 Priority: {response.get('issue_priority', 'N/A').upper()}",
        f"📂 Category: {response.get('category', 'N/A').title()}",
        f"👤 Customer Tier: {response.get('customer_tier', 'N/A').upper()}",
        f"⚠️ Escalation Required: {'YES ✓' if response.get('escalation_required') else 'NO'}",
    ])
    
    # Urgency indicators
    urgency = response.get('urgency_indicators', [])
    if urgency:
        lines.append(f"🚨 Urgency Indicators: {', '.join(urgency)}")
    
    # Intent
    if response.get('detected_intent'):
        lines.append(f"🎯 Detected Intent: {response.get('detected_intent')}")
    
    lines.append("-" * 60)
    
    # Priority justification
    if response.get('priority_justification'):
        lines.extend([
            f"📋 Priority Justification:",
            f"   {response.get('priority_justification')}"
        ])
    
    # Applied rules
    if response.get('applied_business_rules'):
        lines.append(f"⚙️ Applied Rules:")
        for rule in response.get('applied_business_rules', []):
            lines.append(f"   • {rule}")
    
    lines.append("-" * 60)
    
    # Suggested response
    lines.extend([
        f"💬 Suggested Response:",
        f"   {response.get('suggested_response', 'N/A')}",
        "=" * 60
    ])
    
    return "\n".join(lines)