import os
from dotenv import load_dotenv
from lib.sms_providers import get_sms_provider

load_dotenv()

TARGET_PHONE_NUMBER = os.getenv("TARGET_PHONE_NUMBER")

def send_sms(body: str, to: str = None) -> bool:
    """
    Send SMS using the appropriate provider based on phone number
    
    Args:
        body: Message content
        to: Target phone number (defaults to TARGET_PHONE_NUMBER from env)
    
    Returns:
        bool: True if successful, False otherwise
    """
    target = to or TARGET_PHONE_NUMBER
    provider = get_sms_provider(target)
    return provider.send_sms(target, body)
