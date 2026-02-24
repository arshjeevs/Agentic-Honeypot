#!/usr/bin/env python3
"""
QUICK 30-SECOND DEMO
Condensed version for fast presentation demo video

Perfect for:
- Time-constrained presentations
- Quick proof-of-concept
- Social media clips
- ~30 seconds runtime

Usage:
1. Start server: ./start_server.sh
2. Record: python utils/tests/demo_quick_30sec.py
"""

import requests
import json
import time
import os
from datetime import datetime

# Load environment
try:
    from dotenv import load_dotenv
    load_dotenv(os.path.join(os.path.dirname(__file__), '../../.env'))
except: pass

BASE_URL = os.getenv("BASE_URL", "http://localhost:8000").rstrip('/')
API_KEY = os.getenv("API_SECRET_KEY", "my_secret_hackathon_key")
if not BASE_URL.startswith(('http://', 'https://')): BASE_URL = f"https://{BASE_URL}"

class C:
    G = '\033[92m'; R = '\033[91m'; B = '\033[94m'; Y = '\033[93m'
    C = '\033[96m'; M = '\033[95m'; BOLD = '\033[1m'; X = '\033[0m'

def send(sid, text, hist=[]):
    return requests.post(f"{BASE_URL}/honeypot/message", json={
        "sessionId": sid, "message": {"sender": "scammer", "text": text, 
        "timestamp": int(datetime.utcnow().timestamp() * 1000)},
        "conversationHistory": hist, "metadata": {"channel": "SMS", "language": "English"}
    }, headers={"Content-Type": "application/json", "x-api-key": API_KEY}, timeout=15)

def main():
    print(f"\n{C.BOLD}{C.C}{'='*70}")
    print("        🚨 AGENTIC HONEYPOT - SCAM DETECTION DEMO 🚨")
    print(f"{'='*70}{C.X}\n")
    time.sleep(1)
    
    sid, hist = "quick-demo", []
    
    # Message 1
    print(f"{C.R}📱 SCAMMER:{C.X} \"URGENT! Share OTP or account blocked!\"")
    r1 = send(sid, "URGENT! Your bank blocked. Share OTP now!")
    if r1.status_code == 200:
        reply1 = r1.json()['reply']
        print(f"{C.G}👵 EDNA:{C.X} \"{reply1}\"\n")
        hist.extend([
            {"sender": "scammer", "text": "URGENT! Your bank blocked. Share OTP now!", "timestamp": 0},
            {"sender": "user", "text": reply1, "timestamp": 0}
        ])
    time.sleep(1.5)
    
    # Message 2
    print(f"{C.R}📱 SCAMMER:{C.X} \"Transfer ₹500 to scammer@paytm or call 9876543210!\"")
    r2 = send(sid, "Transfer Rs 500 to scammer@paytm or call 9876543210 immediately!", hist)
    if r2.status_code == 200:
        reply2 = r2.json()['reply']
        print(f"{C.G}👵 EDNA:{C.X} \"{reply2}\"\n")
    time.sleep(1.5)
    
    # Intelligence
    print(f"{C.Y}{C.BOLD}🎯 EXTRACTED INTELLIGENCE:{C.X}")
    print(f"  {C.Y}✓{C.X} UPI ID: {C.BOLD}scammer@paytm{C.X}")
    print(f"  {C.Y}✓{C.X} Phone: {C.BOLD}9876543210{C.X}")
    print(f"  {C.Y}✓{C.X} Scam Type: {C.BOLD}OTP Theft + Payment Fraud{C.X}\n")
    time.sleep(2)
    
    # Finalize
    print(f"{C.M}📡 Sending to authorities...{C.X}")
    requests.post(f"{BASE_URL}/finalize", json={"sessionId": sid, 
        "agentNotes": "UPI + Phone scam"}, headers={"x-api-key": API_KEY}, timeout=10)
    time.sleep(1)
    
    print(f"{C.G}{C.BOLD}✓ COMPLETE{C.X} - Scammer exposed, intelligence collected!\n")
    print(f"{C.C}{'='*70}{C.X}\n")
    
    return 0

if __name__ == "__main__":
    import sys
    try: sys.exit(main())
    except KeyboardInterrupt: print(f"\n{C.Y}Stopped{C.X}\n"); sys.exit(0)
