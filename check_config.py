#!/usr/bin/env python3
"""
Test script to verify AI and SMS provider configuration
"""
import os
import sys
from pathlib import Path
from dotenv import load_dotenv

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

load_dotenv()

def check_ai_providers():
    """Check AI provider configuration"""
    print("\n🤖 AI Provider Configuration")
    print("-" * 50)
    
    openai_key = os.getenv("OPENAI_API_KEY")
    gemini_key = os.getenv("GEMINI_API_KEY")
    ai_provider = os.getenv("AI_PROVIDER", "auto-detect")
    
    print(f"Preferred Provider: {ai_provider}")
    print(f"OpenAI API Key: {'✅ Set' if openai_key else '❌ Not set'}")
    print(f"Gemini API Key: {'✅ Set' if gemini_key else '❌ Not set'}")
    
    if not openai_key and not gemini_key:
        print("\n⚠️  WARNING: No AI provider configured!")
        print("   Set either OPENAI_API_KEY or GEMINI_API_KEY in your .env file")
        return False
    
    try:
        from lib.ai_providers import get_ai_provider, get_model_for_agent
        provider_name, provider = get_ai_provider()
        print(f"\n✅ Active Provider: {provider_name}")
        print(f"   Mini Model: {provider.get_model_name('mini')}")
        print(f"   Advanced Model: {provider.get_model_name('advanced')}")
        return True
    except Exception as e:
        print(f"\n❌ Error: {e}")
        return False

def check_sms_providers():
    """Check SMS provider configuration"""
    print("\n📱 SMS Provider Configuration")
    print("-" * 50)
    
    target_number = os.getenv("TARGET_PHONE_NUMBER")
    
    # Twilio
    twilio_number = os.getenv("TWILIO_PHONE_NUMBER")
    twilio_sid = os.getenv("TWILIO_ACCOUNT_SID")
    twilio_token = os.getenv("TWILIO_AUTH_TOKEN")
    
    # Bulk SMS BD
    bulksms_key = os.getenv("BULKSMSBD_API_KEY")
    bulksms_sender = os.getenv("BULKSMSBD_SENDER_ID")
    
    print(f"Target Phone: {target_number if target_number else '❌ Not set'}")
    print(f"\nTwilio Configuration:")
    print(f"  Phone Number: {'✅ Set' if twilio_number else '❌ Not set'}")
    print(f"  Account SID: {'✅ Set' if twilio_sid else '❌ Not set'}")
    print(f"  Auth Token: {'✅ Set' if twilio_token else '❌ Not set'}")
    
    print(f"\nBulk SMS BD Configuration:")
    print(f"  API Key: {'✅ Set' if bulksms_key else '❌ Not set'}")
    print(f"  Sender ID: {'✅ Set' if bulksms_sender else '❌ Not set'}")
    
    if not target_number:
        print("\n⚠️  WARNING: TARGET_PHONE_NUMBER not set!")
        return False
    
    # Determine which provider will be used
    is_bd_number = (target_number.startswith("+880") or 
                    target_number.startswith("880") or 
                    (target_number.startswith("01") and len(target_number) == 11))
    
    if is_bd_number:
        print(f"\n✅ Detected Bangladeshi number - will use Bulk SMS BD")
        if not bulksms_key or not bulksms_sender:
            print("   ⚠️  WARNING: Bulk SMS BD credentials not configured!")
            return False
    else:
        print(f"\n✅ Detected international number - will use Twilio")
        if not twilio_number or not twilio_sid or not twilio_token:
            print("   ⚠️  WARNING: Twilio credentials not configured!")
            return False
    
    return True

def check_other_config():
    """Check other configuration"""
    print("\n⚙️  Other Configuration")
    print("-" * 50)
    
    webhook_url = os.getenv("WEBHOOK_URL")
    print(f"Webhook URL: {webhook_url if webhook_url else '❌ Not set (required for Twilio)'}")
    
    return True

def main():
    print("=" * 50)
    print("Stock Tracker Agent - Configuration Check")
    print("=" * 50)
    
    ai_ok = check_ai_providers()
    sms_ok = check_sms_providers()
    other_ok = check_other_config()
    
    print("\n" + "=" * 50)
    if ai_ok and sms_ok and other_ok:
        print("✅ Configuration looks good! You're ready to run the agent.")
        print("\nNext steps:")
        print("  1. Run in test mode: python main.py -test")
        print("  2. Or start the server: uvicorn main:app --reload")
    else:
        print("⚠️  Configuration incomplete. Please check the warnings above.")
        print("\nSee the Multi-Provider Guide for help:")
        print("  docs/MULTI_PROVIDER_GUIDE.md")
    print("=" * 50)
    
    return 0 if (ai_ok and sms_ok) else 1

if __name__ == "__main__":
    exit(main())
