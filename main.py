# main.py
from gemini_client import send_message_to_gemini
from prompt_templates import customer_support_template
from utils import apply_hybrid_rules, validate_response_structure, format_response_for_display
import json


def main():
    """
    Main entry point for AI Customer Support system.
    """
    print("=" * 60)
    print("🤖 AI CUSTOMER SUPPORT CLASSIFICATION SYSTEM")
    print("=" * 60)
    print("\nType 'exit' to quit")
    print("Type 'help' for example messages\n")
    
    while True:
        # Get user input
        user_message = input("📝 Customer message: ").strip()
        
        if not user_message:
            print("⚠️ Please enter a message\n")
            continue
        
        # Handle commands
        if user_message.lower() == "exit":
            print("\n👋 Goodbye!")
            break
        
        if user_message.lower() == "help":
            show_examples()
            continue
        
        print("\n🔄 Processing...\n")
        
        # Step 1: Get AI classification
        ai_output = send_message_to_gemini(user_message, customer_support_template)
        
        # Step 2: Apply hybrid business rules
        final_output = apply_hybrid_rules(ai_output)
        
        # Step 3: Validate response
        if validate_response_structure(final_output):
            # Pretty display
            print(format_response_for_display(final_output))
            
            # Also show raw JSON
            print("\n📄 Raw JSON:")
            print(json.dumps(final_output, indent=2))
        else:
            print("⚠️ Incomplete response received")
            print(json.dumps(final_output, indent=2))
        
        print("\n" + "-" * 60 + "\n")


def show_examples():
    """
    Display example customer messages.
    """
    examples = [
        "I can't access my account and I need help urgently!",
        "Hi, I'd like to upgrade to the pro plan",
        "Your service is terrible! Cancel my subscription now!",
        "I think my account was hacked. Please help.",
        "How do I reset my password?",
        "The app keeps crashing when I try to upload files"
    ]
    
    print("\n📚 EXAMPLE MESSAGES:")
    print("-" * 60)
    for i, example in enumerate(examples, 1):
        print(f"{i}. {example}")
    print("-" * 60 + "\n")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Program interrupted. Goodbye!")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")