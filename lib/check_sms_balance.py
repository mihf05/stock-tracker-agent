#!/usr/bin/env python3
"""
Utility script to check Bulk SMS BD account balance
"""
import sys
import os
from pathlib import Path

# Add parent directory to path to import lib modules
sys.path.insert(0, str(Path(__file__).parent.parent))

from lib.sms_providers import get_balance_bulksmsbd

def main():
    print("Checking Bulk SMS BD account balance...")
    print("-" * 50)
    
    balance = get_balance_bulksmsbd()
    
    if balance:
        print(f"Balance: {balance}")
    else:
        print("Error: Could not retrieve balance.")
        print("Please check your BULKSMSBD_API_KEY in .env file")
        return 1
    
    return 0

if __name__ == "__main__":
    exit(main())
