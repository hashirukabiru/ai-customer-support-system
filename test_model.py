# check_env.py
import os
from dotenv import load_dotenv

print("=" * 60)
print("CHECKING YOUR ENVIRONMENT SETUP")
print("=" * 60)

# Check if .env file exists
if os.path.exists('.env'):
    print("✅ .env file found!")
else:
    print("❌ .env file NOT found!")
    print("   Make sure .env is in the same folder as this script")
    exit()

# Load .env file
load_dotenv()

# Check if API key is loaded
api_key = os.getenv('GEMINI_API_KEY')
model = os.getenv('GEMINI_MODEL')

print("\n" + "=" * 60)
print("ENVIRONMENT VARIABLES")
print("=" * 60)

if api_key:
    print(f"✅ GEMINI_API_KEY found")
    print(f"   First 10 chars: {api_key[:10]}")
    print(f"   Last 4 chars: {api_key[-4:]}")
    print(f"   Total length: {len(api_key)} characters")
    
    if len(api_key) < 30:
        print("   ⚠️  WARNING: API key seems too short!")
    
    if not api_key.startswith('AIza'):
        print("   ⚠️  WARNING: API key should start with 'AIza'")
else:
    print("❌ GEMINI_API_KEY not found!")
    print("   Check your .env file")

if model:
    print(f"\n✅ GEMINI_MODEL found: {model}")
else:
    print("\n⚠️  GEMINI_MODEL not found (will use default)")

print("\n" + "=" * 60)
print("WHAT'S IN YOUR .env FILE:")
print("=" * 60)

try:
    with open('.env', 'r') as f:
        content = f.read()
        print(content)
except Exception as e:
    print(f"Error reading .env: {e}")

print("\n" + "=" * 60)