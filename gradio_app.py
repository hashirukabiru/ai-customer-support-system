# gradio_app.py
"""
Gradio UI for Enhanced AI Customer Support System
"""
import gradio as gr
import json
from typing import Dict, Any, Tuple
from gemini_client import send_message_to_gemini
from prompt_templates import customer_support_template
from utils import apply_hybrid_rules, format_response_for_display
from language_utils import detect_language, get_language_name
from sentiment_analyzer import SentimentAnalyzer
from ticket_router import TicketRouter


def process_customer_message(message: str, customer_tier: str) -> Tuple[str, str, str, str]:
    """
    Process customer message and return results for Gradio UI.
    
    Args:
        message: Customer message text
        customer_tier: Selected customer tier (free/pro/enterprise)
        
    Returns:
        Tuple of (analysis_html, routing_info, raw_json, status)
    """
    if not message or not message.strip():
        return "⚠️ Please enter a customer message", "", "", "error"
    
    try:
        # Step 1: Detect language
        lang_info = detect_language(message)
        
        # Step 2: Override customer tier in the message context
        # We'll add this to the prompt
        enhanced_prompt = customer_support_template.replace(
            "Customer message: {message}",
            f"Customer Tier: {customer_tier}\nCustomer message: {{message}}"
        )
        
        # Step 3: Get AI classification
        ai_output = send_message_to_gemini(message, enhanced_prompt)
        
        # Ensure customer_tier is set correctly
        ai_output["customer_tier"] = customer_tier
        
        # Step 4: Enhance sentiment analysis
        sentiment_data = SentimentAnalyzer.analyze_sentiment(
            message,
            ai_output.get("sentiment"),
            ai_output.get("sentiment_score")
        )
        ai_output.update(sentiment_data)
        
        # Step 5: Detect urgency
        urgency_data = SentimentAnalyzer.detect_urgency(message)
        if not ai_output.get("urgency_indicators"):
            ai_output["urgency_indicators"] = urgency_data["urgency_indicators"]
        
        # Step 6: Apply hybrid business rules
        final_output = apply_hybrid_rules(ai_output)
        
        # Step 7: Route ticket
        routing_info = TicketRouter.route_ticket(final_output)
        
        # Step 8: Format outputs
        analysis_html = format_analysis_html(final_output, lang_info)
        routing_html = format_routing_html(routing_info)
        raw_json = json.dumps(final_output, indent=2)
        
        return analysis_html, routing_html, raw_json, "success"
        
    except Exception as e:
        error_msg = f"❌ Error processing message: {str(e)}"
        return error_msg, "", json.dumps({"error": str(e)}, indent=2), "error"


def format_analysis_html(output: Dict[str, Any], lang_info: Dict[str, Any]) -> str:
    """
    Format analysis results as HTML for better display.
    
    Args:
        output: Classification output
        lang_info: Language detection info
        
    Returns:
        HTML string
    """
    if "error" in output:
        return f'<div style="color: red;">❌ ERROR: {output["error"]}</div>'
    
    # Sentiment emoji
    sentiment_emoji = {
        "positive": "😊",
        "neutral": "😐",
        "negative": "😠"
    }.get(output.get("sentiment", "neutral"), "😐")
    
    # Priority color
    priority_colors = {
        "critical": "#dc3545",
        "high": "#fd7e14",
        "medium": "#ffc107",
        "low": "#28a745"
    }
    priority = output.get("issue_priority", "low")
    priority_color = priority_colors.get(priority, "#6c757d")
    
    html = f"""
    <div style="font-family: Arial, sans-serif; padding: 20px; background: #f8f9fa; border-radius: 10px;">
        <h2 style="color: #0066cc; margin-top: 0;">📊 Analysis Results</h2>
        
        <div style="background: white; padding: 15px; border-radius: 8px; margin-bottom: 15px;">
            <h3 style="margin-top: 0; color: #333;">🌍 Language Detection</h3>
            <p><strong>Detected Language:</strong> {lang_info.get('name', 'Unknown')} ({lang_info.get('code', 'N/A').upper()})</p>
            <p><strong>Confidence:</strong> {lang_info.get('confidence', 0):.0%}</p>
        </div>
        
        <div style="background: white; padding: 15px; border-radius: 8px; margin-bottom: 15px;">
            <h3 style="margin-top: 0; color: #333;">{sentiment_emoji} Sentiment Analysis</h3>
            <p><strong>Sentiment:</strong> <span style="text-transform: uppercase; font-weight: bold;">{output.get('sentiment', 'N/A')}</span></p>
            <p><strong>Score:</strong> {output.get('sentiment_score', 0.0):.2f} (Range: -1.0 to +1.0)</p>
            <p><strong>Confidence:</strong> {output.get('sentiment_confidence', 0.0):.0%}</p>
        </div>
        
        <div style="background: white; padding: 15px; border-radius: 8px; margin-bottom: 15px;">
            <h3 style="margin-top: 0; color: #333;">🎯 Classification</h3>
            <p><strong>Category:</strong> {output.get('category', 'N/A').replace('_', ' ').title()}</p>
            <p><strong>Priority:</strong> <span style="background: {priority_color}; color: white; padding: 4px 12px; border-radius: 4px; text-transform: uppercase; font-weight: bold;">{priority}</span></p>
            <p><strong>Customer Tier:</strong> {output.get('customer_tier', 'N/A').upper()}</p>
            <p><strong>Escalation Required:</strong> {'<span style="color: red; font-weight: bold;">YES ✓</span>' if output.get('escalation_required') else '<span style="color: green;">NO</span>'}</p>
        </div>
        
        {'<div style="background: #fff3cd; padding: 15px; border-radius: 8px; margin-bottom: 15px; border-left: 4px solid #ffc107;"><h3 style="margin-top: 0; color: #856404;">🚨 Urgency Indicators</h3><ul>' + ''.join([f'<li>{indicator}</li>' for indicator in output.get("urgency_indicators", [])]) + '</ul></div>' if output.get("urgency_indicators") else ''}
        
        <div style="background: white; padding: 15px; border-radius: 8px; margin-bottom: 15px;">
            <h3 style="margin-top: 0; color: #333;">🎯 Detected Intent</h3>
            <p>{output.get('detected_intent', 'N/A')}</p>
        </div>
        
        <div style="background: white; padding: 15px; border-radius: 8px; margin-bottom: 15px;">
            <h3 style="margin-top: 0; color: #333;">📋 Priority Justification</h3>
            <p>{output.get('priority_justification', 'N/A')}</p>
        </div>
        
        <div style="background: white; padding: 15px; border-radius: 8px; margin-bottom: 15px;">
            <h3 style="margin-top: 0; color: #333;">⚙️ Applied Business Rules</h3>
            <ul>
                {''.join([f'<li>{rule}</li>' for rule in output.get('applied_business_rules', [])])}
            </ul>
        </div>
        
        <div style="background: #d1ecf1; padding: 15px; border-radius: 8px; border-left: 4px solid #0c5460;">
            <h3 style="margin-top: 0; color: #0c5460;">💬 Suggested Response</h3>
            <p style="font-style: italic;">{output.get('suggested_response', 'N/A')}</p>
        </div>
    </div>
    """
    
    return html


def format_routing_html(routing: Dict[str, Any]) -> str:
    """
    Format ticket routing information as HTML.
    
    Args:
        routing: Routing information from TicketRouter
        
    Returns:
        HTML string
    """
    html = f"""
    <div style="font-family: Arial, sans-serif; padding: 20px; background: #f8f9fa; border-radius: 10px;">
        <h2 style="color: #0066cc; margin-top: 0;">🎫 Ticket Routing Information</h2>
        
        <div style="background: white; padding: 15px; border-radius: 8px; margin-bottom: 15px;">
            <h3 style="margin-top: 0; color: #333;">📋 Ticket Details</h3>
            <p><strong>Ticket ID:</strong> <span style="font-family: monospace; background: #e9ecef; padding: 4px 8px; border-radius: 4px;">{routing.get('ticket_id', 'N/A')}</span></p>
            <p><strong>Queue Position:</strong> #{routing.get('queue_position', 'N/A')}</p>
        </div>
        
        <div style="background: white; padding: 15px; border-radius: 8px; margin-bottom: 15px;">
            <h3 style="margin-top: 0; color: #333;">👥 Assignment</h3>
            <p><strong>Team:</strong> {routing.get('assigned_team', 'N/A')}</p>
            <p><strong>Assigned Agent:</strong> {routing.get('assigned_agent', 'N/A')}</p>
            <p><strong>Escalated:</strong> {'<span style="color: red; font-weight: bold;">YES</span>' if routing.get('escalated') else '<span style="color: green;">NO</span>'}</p>
        </div>
        
        <div style="background: white; padding: 15px; border-radius: 8px; margin-bottom: 15px;">
            <h3 style="margin-top: 0; color: #333;">⏱️ SLA & Timeline</h3>
            <p><strong>SLA:</strong> {routing.get('sla_hours', 'N/A')} hours</p>
            <p><strong>Expected Resolution:</strong> {routing.get('expected_resolution', 'N/A')}</p>
        </div>
        
        <div style="background: #e7f3ff; padding: 15px; border-radius: 8px; border-left: 4px solid #0066cc;">
            <h3 style="margin-top: 0; color: #004085;">📌 Routing Reason</h3>
            <p>{routing.get('routing_reason', 'N/A')}</p>
        </div>
    </div>
    """
    
    return html


# Example messages for quick testing
EXAMPLE_MESSAGES = {
    "Billing Issue (Negative)": "I've been charged twice for my subscription! This is unacceptable. I want a refund immediately!",
    "Security Alert": "I think my account has been hacked. Someone logged in from Russia. Please help ASAP!",
    "Upgrade Request": "Hi! I'd like to upgrade to the Enterprise plan. Can you help me with pricing?",
    "Technical Problem": "The app keeps crashing whenever I try to upload a large file. Can you fix this?",
    "Positive Feedback": "Thank you so much! Your support team was amazing and resolved my issue quickly.",
    "Multi-language (Spanish)": "Hola, necesito ayuda con mi factura. No puedo descargarla.",
    "Urgent Request": "URGENT!!! My website is down and I'm losing customers. Need immediate help!!!",
}


def load_example(example_name: str) -> str:
    """Load an example message."""
    return EXAMPLE_MESSAGES.get(example_name, "")


# Create Gradio Interface
def create_gradio_app():
    """
    Create and configure the Gradio interface.
    """
    with gr.Blocks(title="AI Customer Support System", theme=gr.themes.Soft()) as app:
        gr.Markdown("""
        # 🤖 Enhanced AI Customer Support Classification System
        
        This system uses **Google Gemini AI** combined with **advanced business rules** to:
        - 🌍 Detect language and translate
        - 😊 Analyze sentiment with numerical scoring
        - 🎯 Classify and prioritize support tickets
        - 🎫 Route tickets to appropriate teams
        - ⚙️ Apply intelligent business logic
        """)
        
        with gr.Row():
            with gr.Column(scale=1):
                gr.Markdown("### 📝 Input")
                
                message_input = gr.Textbox(
                    label="Customer Message",
                    placeholder="Enter customer support message here...",
                    lines=6
                )
                
                tier_selector = gr.Radio(
                    choices=["free", "pro", "enterprise"],
                    label="Customer Tier",
                    value="free",
                    info="Select the customer's subscription tier"
                )
                
                with gr.Row():
                    submit_btn = gr.Button("🚀 Analyze Message", variant="primary", size="lg")
                    clear_btn = gr.Button("🗑️ Clear", variant="secondary")
                
                gr.Markdown("### 📚 Quick Examples")
                example_dropdown = gr.Dropdown(
                    choices=list(EXAMPLE_MESSAGES.keys()),
                    label="Load Example Message",
                    info="Select an example to test the system"
                )
        
            with gr.Column(scale=2):
                gr.Markdown("### 📊 Analysis Results")
                
                with gr.Tab("🔍 Analysis"):
                    analysis_output = gr.HTML(label="Analysis")
                
                with gr.Tab("🎫 Ticket Routing"):
                    routing_output = gr.HTML(label="Routing Information")
                
                with gr.Tab("📄 Raw JSON"):
                    json_output = gr.Code(language="json", label="Raw JSON Response")
                
                status_output = gr.Textbox(label="Status", visible=False)
        
        # Event handlers
        submit_btn.click(
            fn=process_customer_message,
            inputs=[message_input, tier_selector],
            outputs=[analysis_output, routing_output, json_output, status_output]
        )
        
        clear_btn.click(
            fn=lambda: ("", "free", "", "", "", ""),
            inputs=[],
            outputs=[message_input, tier_selector, analysis_output, routing_output, json_output, status_output]
        )
        
        example_dropdown.change(
            fn=load_example,
            inputs=[example_dropdown],
            outputs=[message_input]
        )
        
        gr.Markdown("""
        ---
        ### 🔧 Features
        - **Multi-language Support**: Automatically detects and translates messages
        - **Sentiment Scoring**: Numerical sentiment analysis (-1.0 to +1.0)
        - **Smart Routing**: Assigns tickets to appropriate teams and agents
        - **Business Rules**: 10+ intelligent rules for priority adjustment
        - **SLA Management**: Automatic SLA calculation based on priority and tier
        
        ### 📖 How It Works
        1. **AI Classification**: Gemini AI analyzes the message
        2. **Hybrid Rules**: Business logic adjusts priorities
        3. **Sentiment Analysis**: Combines AI + keyword-based scoring
        4. **Ticket Routing**: Assigns to team/agent with SLA
        """)
    
    return app


if __name__ == "__main__":
    app = create_gradio_app()
    app.launch(
        server_name="0.0.0.0",
        server_port=7860,
        share=False,
        show_error=True
    )
