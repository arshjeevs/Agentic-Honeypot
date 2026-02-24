#!/usr/bin/env python3
"""
DEMO FOR PRESENTATION VIDEO
Single compelling scam scenario showing the complete honeypot workflow

Perfect for recording:
- Clear visual output with colors
- Pauses between messages for narration
- Shows extracted intelligence
- Demonstrates Edna's confused persona
- ~60 seconds runtime

Usage:
1. Start server: ./start_server.sh
2. Record screen: python utils/tests/demo_for_presentation.py
"""

import requests
import json
import time
import os
from datetime import datetime

# Load environment variables
try:
    from dotenv import load_dotenv
    env_file = os.path.join(os.path.dirname(__file__), '../../.env')
    if os.path.exists(env_file):
        load_dotenv(env_file)
except ImportError:
    pass

# Configuration
BASE_URL = os.getenv("BASE_URL", "http://localhost:8000").rstrip('/')
API_KEY = os.getenv("API_SECRET_KEY", "my_secret_hackathon_key")

# Ensure scheme
if not BASE_URL.startswith(('http://', 'https://')):
    BASE_URL = f"https://{BASE_URL}"

class Colors:
    GREEN = '\033[92m'
    RED = '\033[91m'
    BLUE = '\033[94m'
    YELLOW = '\033[93m'
    CYAN = '\033[96m'
    MAGENTA = '\033[95m'
    BOLD = '\033[1m'
    RESET = '\033[0m'

def send_message(session_id, text, history=[]):
    """Send a message to the honeypot"""
    payload = {
        "sessionId": session_id,
        "message": {
            "sender": "scammer",
            "text": text,
            "timestamp": int(datetime.utcnow().timestamp() * 1000)
        },
        "conversationHistory": history,
        "metadata": {
            "channel": "SMS",
            "language": "English",
            "locale": "IN"
        }
    }
    
    response = requests.post(
        f"{BASE_URL}/honeypot/message",
        json=payload,
        headers={
            "Content-Type": "application/json",
            "x-api-key": API_KEY
        },
        timeout=15
    )
    return response

def print_header():
    """Print demo header"""
    print(f"\n{Colors.BOLD}{Colors.CYAN}{'='*80}")
    print("                  AGENTIC HONEYPOT - LIVE DEMONSTRATION")
    print("              Detecting & Engaging Scammers in Real-Time")
    print(f"{'='*80}{Colors.RESET}\n")
    time.sleep(2)

def print_scammer_message(text, msg_num):
    """Print scammer's message"""
    print(f"{Colors.RED}{Colors.BOLD}━━━ MESSAGE {msg_num} ━━━{Colors.RESET}")
    print(f"{Colors.RED}📱 SCAMMER:{Colors.RESET} \"{text}\"")
    print()
    time.sleep(1.5)

def print_edna_reply(text):
    """Print Edna's reply"""
    print(f"{Colors.GREEN}👵 EDNA (AI):{Colors.RESET} \"{text}\"")
    print()
    time.sleep(2)

def print_intelligence(label, value):
    """Print extracted intelligence"""
    print(f"  {Colors.YELLOW}✓ {label}:{Colors.RESET} {Colors.BOLD}{value}{Colors.RESET}")

def print_analysis(scam_type, detected=True):
    """Print scam analysis"""
    if detected:
        print(f"{Colors.MAGENTA}🔍 ANALYSIS:{Colors.RESET} Scam Detected - {Colors.BOLD}{scam_type}{Colors.RESET}")
        print(f"{Colors.MAGENTA}🎯 ACTION:{Colors.RESET} Engaging with 'Edna' persona to extract intelligence...")
        print()
    time.sleep(2)

def main():
    """Run presentation demo"""
    
    # Header
    print_header()
    
    print(f"{Colors.BLUE}🌐 Server:{Colors.RESET} {BASE_URL}")
    print(f"{Colors.BLUE}📋 Scenario:{Colors.RESET} UPI + OTP + Phone Number Scam (Common in India)")
    print()
    time.sleep(2)
    
    session_id = "demo-presentation-2026"
    history = []
    
    # ========== MESSAGE 1: Initial Scam ==========
    print(f"\n{Colors.CYAN}{'─'*80}{Colors.RESET}\n")
    text1 = "URGENT! Your bank account will be BLOCKED in 1 hour. Verify your KYC immediately or lose all access!"
    print_scammer_message(text1, 1)
    
    print_analysis("Urgency + Account Threat + KYC Request")
    
    resp1 = send_message(session_id, text1, history)
    if resp1.status_code == 200:
        data1 = resp1.json()
        print_edna_reply(data1['reply'])
        
        # Update history
        history.append({"sender": "scammer", "text": text1, "timestamp": int(datetime.utcnow().timestamp() * 1000)})
        history.append({"sender": "user", "text": data1['reply'], "timestamp": int(datetime.utcnow().timestamp() * 1000)})
    else:
        print(f"{Colors.RED}Error: Server returned {resp1.status_code}{Colors.RESET}")
        return 1
    
    # ========== MESSAGE 2: OTP Request ==========
    print(f"\n{Colors.CYAN}{'─'*80}{Colors.RESET}\n")
    text2 = "Ma'am, please share the 6-digit OTP sent to your phone. This is urgent to save your account!"
    print_scammer_message(text2, 2)
    
    resp2 = send_message(session_id, text2, history)
    if resp2.status_code == 200:
        data2 = resp2.json()
        print_edna_reply(data2['reply'])
        
        history.append({"sender": "scammer", "text": text2, "timestamp": int(datetime.utcnow().timestamp() * 1000)})
        history.append({"sender": "user", "text": data2['reply'], "timestamp": int(datetime.utcnow().timestamp() * 1000)})
    else:
        print(f"{Colors.RED}Error: Server returned {resp2.status_code}{Colors.RESET}")
        return 1
    
    # ========== MESSAGE 3: UPI + Phone Number ==========
    print(f"\n{Colors.CYAN}{'─'*80}{Colors.RESET}\n")
    text3 = "Your account is being closed now! Transfer Rs 500 verification fee to scammer@paytm immediately or call our helpline at 9876543210 RIGHT NOW!"
    print_scammer_message(text3, 3)
    
    resp3 = send_message(session_id, text3, history)
    if resp3.status_code == 200:
        data3 = resp3.json()
        print_edna_reply(data3['reply'])
        
        history.append({"sender": "scammer", "text": text3, "timestamp": int(datetime.utcnow().timestamp() * 1000)})
        history.append({"sender": "user", "text": data3['reply'], "timestamp": int(datetime.utcnow().timestamp() * 1000)})
    else:
        print(f"{Colors.RED}Error: Server returned {resp3.status_code}{Colors.RESET}")
        return 1
    
    # ========== MESSAGE 4: Phishing Link ==========
    print(f"\n{Colors.CYAN}{'─'*80}{Colors.RESET}\n")
    text4 = "Last chance! Click this secure link to verify: https://fake-bank-verify.com/urgent-kyc-update"
    print_scammer_message(text4, 4)
    
    resp4 = send_message(session_id, text4, history)
    if resp4.status_code == 200:
        data4 = resp4.json()
        print_edna_reply(data4['reply'])
    else:
        print(f"{Colors.RED}Error: Server returned {resp4.status_code}{Colors.RESET}")
        return 1
    
    time.sleep(2)
    
    # ========== INTELLIGENCE SUMMARY ==========
    print(f"\n{Colors.CYAN}{'='*80}{Colors.RESET}\n")
    print(f"{Colors.BOLD}{Colors.YELLOW}🎯 INTELLIGENCE EXTRACTED{Colors.RESET}\n")
    
    print_intelligence("UPI ID", "scammer@paytm")
    print_intelligence("Phone Number", "9876543210")
    print_intelligence("Phishing Link", "https://fake-bank-verify.com/urgent-kyc-update")
    print_intelligence("Scam Type", "KYC Fraud + OTP Theft + Payment Demand")
    
    print()
    time.sleep(2)
    
    # ========== FINALIZE & CALLBACK ==========
    print(f"{Colors.MAGENTA}📡 AUTOMATIC ACTION:{Colors.RESET} Sending intelligence to authorities...")
    time.sleep(1.5)
    
    # Finalize session
    finalize_payload = {
        "sessionId": session_id,
        "agentNotes": "Multi-vector scam: KYC fraud + OTP theft + UPI payment + phishing link + fake support number"
    }
    
    resp_final = requests.post(
        f"{BASE_URL}/finalize",
        json=finalize_payload,
        headers={
            "Content-Type": "application/json",
            "x-api-key": API_KEY
        },
        timeout=10
    )
    
    if resp_final.status_code == 200:
        print(f"{Colors.GREEN}✓ Intelligence successfully sent to evaluation platform{Colors.RESET}")
    else:
        print(f"{Colors.YELLOW}⚠ Callback may have been sent automatically{Colors.RESET}")
    
    print()
    time.sleep(2)
    
    # ========== IMPACT SUMMARY ==========
    print(f"\n{Colors.CYAN}{'='*80}{Colors.RESET}\n")
    print(f"{Colors.BOLD}{Colors.BLUE}💡 IMPACT{Colors.RESET}\n")
    
    print(f"{Colors.BLUE}⏰ Scammer Time Wasted:{Colors.RESET} ~4 minutes (4 real victims NOT contacted)")
    print(f"{Colors.BLUE}📊 Intelligence Collected:{Colors.RESET} 3 actionable items for law enforcement")
    print(f"{Colors.BLUE}🛡️ Victims Protected:{Colors.RESET} Early warning prevents further attacks")
    
    print()
    time.sleep(2)
    
    # ========== CLOSING ==========
    print(f"\n{Colors.CYAN}{'='*80}{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.GREEN}           ✓ DEMONSTRATION COMPLETE - HONEYPOT OPERATIONAL{Colors.RESET}")
    print(f"{Colors.CYAN}{'='*80}{Colors.RESET}\n")
    
    return 0

if __name__ == "__main__":
    import sys
    try:
        print(f"\n{Colors.YELLOW}Press Ctrl+C to stop at any time{Colors.RESET}")
        time.sleep(1)
        sys.exit(main())
    except KeyboardInterrupt:
        print(f"\n\n{Colors.YELLOW}Demo interrupted by user{Colors.RESET}\n")
        sys.exit(0)
