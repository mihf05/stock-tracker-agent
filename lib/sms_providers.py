import os
import requests
from typing import Optional
from dotenv import load_dotenv

load_dotenv()

class SMSProvider:
    """Base class for SMS providers"""
    def send_sms(self, to: str, body: str) -> bool:
        raise NotImplementedError("Subclasses must implement send_sms method")

class TwilioProvider(SMSProvider):
    """Twilio SMS Provider"""
    def __init__(self):
        from twilio.rest import Client
        self.account_sid = os.getenv("TWILIO_ACCOUNT_SID")
        self.auth_token = os.getenv("TWILIO_AUTH_TOKEN")
        self.phone_number = os.getenv("TWILIO_PHONE_NUMBER")
        self.client = Client(self.account_sid, self.auth_token)
    
    def send_sms(self, to: str, body: str) -> bool:
        try:
            self.client.messages.create(
                to=to,
                from_=self.phone_number,
                body=body
            )
            return True
        except Exception as e:
            print(f"Twilio SMS Error: {e}")
            return False

class BulkSMSBDProvider(SMSProvider):
    """Bulk SMS BD Provider for Bangladeshi numbers"""
    def __init__(self):
        self.api_key = os.getenv("BULKSMSBD_API_KEY")
        self.sender_id = os.getenv("BULKSMSBD_SENDER_ID")
        self.api_url = "http://bulksmsbd.net/api/smsapi"
    
    def send_sms(self, to: str, body: str) -> bool:
        """
        Send SMS via Bulk SMS BD API
        
        Args:
            to: Phone number in format 88017XXXXXXXX or 017XXXXXXXX
            body: Message content (URL encoded automatically)
        
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            # Ensure number is in correct format (88017XXXXXXXX)
            if not to.startswith("88"):
                to = "88" + to.lstrip("+")
            
            params = {
                "api_key": self.api_key,
                "type": "text",
                "number": to,
                "senderid": self.sender_id,
                "message": body
            }
            
            response = requests.get(self.api_url, params=params, timeout=10)
            
            # Check response code
            response_code = response.text.strip()
            
            if response_code == "202":
                print(f"SMS sent successfully to {to}")
                return True
            else:
                error_messages = {
                    "1001": "Invalid Number",
                    "1002": "Sender ID not correct/disabled",
                    "1003": "Required fields missing",
                    "1005": "Internal Error",
                    "1006": "Balance Validity Not Available",
                    "1007": "Balance Insufficient",
                    "1011": "User ID not found",
                    "1012": "Masking SMS must be sent in Bengali",
                    "1013": "Sender ID has not found Gateway",
                    "1014": "Sender Type Name not found",
                    "1015": "Sender ID has not found Valid Gateway",
                    "1016": "Sender Type Name Active Price Info not found",
                    "1017": "Sender Type Name Price Info not found",
                    "1018": "Account is disabled",
                    "1019": "Price is disabled",
                    "1020": "Parent account not found",
                    "1021": "Parent price not found",
                    "1031": "Account Not Verified",
                    "1032": "IP Not whitelisted"
                }
                error_msg = error_messages.get(response_code, f"Unknown error: {response_code}")
                print(f"Bulk SMS BD Error: {error_msg}")
                return False
                
        except Exception as e:
            print(f"Bulk SMS BD Exception: {e}")
            return False

def get_sms_provider(phone_number: str) -> SMSProvider:
    """
    Determine which SMS provider to use based on phone number
    
    Args:
        phone_number: The target phone number
    
    Returns:
        SMSProvider: Appropriate SMS provider instance
    """
    # Check if it's a Bangladeshi number
    if phone_number.startswith("+880") or phone_number.startswith("880") or \
       (phone_number.startswith("01") and len(phone_number) == 11):
        return BulkSMSBDProvider()
    else:
        return TwilioProvider()

def get_balance_bulksmsbd() -> Optional[str]:
    """
    Check Bulk SMS BD account balance
    
    Returns:
        str: Balance information or None if error
    """
    try:
        api_key = os.getenv("BULKSMSBD_API_KEY")
        api_url = "http://bulksmsbd.net/api/getBalanceApi"
        
        params = {"api_key": api_key}
        response = requests.get(api_url, params=params, timeout=10)
        
        return response.text.strip()
    except Exception as e:
        print(f"Balance check error: {e}")
        return None
