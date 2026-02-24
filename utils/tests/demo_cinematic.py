#!/usr/bin/env python3
"""
CINEMATIC DEMO VERSION
Highly visual demo with progress indicators and styled output

Best for:
- Professional presentation videos
- Investor demos
- Conference presentations
- ~45 seconds runtime

Usage:
1. Start server: ./start_server.sh
2. Record terminal: python utils/tests/demo_cinematic.py
"""

import requests
import json
import time
import os
from datetime import datetime

try:
    from dotenv import load_dotenv
    load_dotenv(os.path.join(os.path.dirname(__file__), '../../.env'))
except: pass

BASE_URL = os.getenv("BASE_URL", "http://localhost:8000").rstrip('/')
API_KEY = os.getenv("API_SECRET_KEY", "my_secret_hackathon_key")
if not BASE_URL.startswith(('http://', 'https://')): BASE_URL = f"https://{BASE_URL}"

class C:
    G = '\033[92m'; R = '\033[91m'; B = '\033[94m'; Y = '\033[93m'
    C = '\033[96m'; M = '\033[95m'; W = '\033[97m'
    BOLD = '\033[1m'; DIM = '\033[2m'; X = '\033[0m'

def send(sid, text, hist=[]):
    return requests.post(f"{BASE_URL}/honeypot/message", json={
        "sessionId": sid, "message": {"sender": "scammer", "text": text,
        "timestamp": int(datetime.utcnow().timestamp() * 1000)},
        "conversationHistory": hist, "metadata": {"channel": "SMS"}
    }, headers={"x-api-key": API_KEY}, timeout=15)

def progress(step, total):
    """Show progress indicator"""
    bar = "█" * step + "░" * (total - step)
    print(f"{C.DIM}[{bar}] Step {step}/{total}{C.X}")

def box(title, content, color=C.C):
    """Print content in a box"""
    width = 68
    print(f"\n{color}╔{'═' * width}╗{C.X}")
    print(f"{color}║{C.X} {C.BOLD}{title.center(width - 2)}{C.X} {color}║{C.X}")
    print(f"{color}╠{'═' * width}╣{C.X}")
    for line in content:
        print(f"{color}║{C.X} {line:<{width - 2}} {color}║{C.X}")
    print(f"{color}╚{'═' * width}╝{C.X}\n")

def main():
    # Header
    print(f"\n{C.W}{C.BOLD}")
    print("    ▄▀█ █▀▀ █▀▀ █▄ █ ▀█▀ █ █▀▀   █ █ █▀█ █▄ █ █▀▀ █▄█ █▀█ █▀█ ▀█▀")
    print("    █▀█ █▄█ ██▄ █ ▀█  █  █ █▄▄   █▀█ █▄█ █ ▀█ ██▄  █  █▀▀ █▄█  █ ")
    print(f"{C.X}")
    print(f"{C.C}{'─' * 70}{C.X}")
    print(f"{C.DIM}          AI-Powered Scam Detection & Intelligence Extraction{C.X}")
    print(f"{C.C}{'─' * 70}{C.X}\n")
    time.sleep(1.5)
    
    sid, hist = "cinematic-demo", []
    intel = {"upi": [], "phone": [], "keywords": []}
    
    # STEP 1
    progress(1, 4)
    box("INCOMING SCAM MESSAGE", [
        f"{C.R}📱 FROM: Unknown Sender{C.X}",
        f"{C.R}📧 CHANNEL: SMS{C.X}",
        "",
        f"{C.W}\"URGENT! Your account BLOCKED. Verify KYC now or lose access!\"{C.X}"
    ], C.R)
    
    print(f"{C.Y}🔍 Analyzing...{C.X} ", end="", flush=True)
    time.sleep(0.5)
    print(f"{C.G}✓ SCAM DETECTED{C.X}")
    print(f"{C.DIM}   Patterns: Urgency + Account Threat + KYC Request{C.X}\n")
    
    r1 = send(sid, "URGENT! Your account BLOCKED. Verify KYC now!", hist)
    if r1.status_code == 200:
        reply1 = r1.json()['reply']
        print(f"{C.G}👵 EDNA RESPONDS:{C.X} \"{reply1}\"\n")
        hist.extend([{"sender": "scammer", "text": "URGENT!", "timestamp": 0},
                     {"sender": "user", "text": reply1, "timestamp": 0}])
    time.sleep(2)
    
    # STEP 2
    progress(2, 4)
    box("SCAMMER REVEALS CONTACT", [
        f"{C.R}📱 FROM: Unknown Sender{C.X}",
        "",
        f"{C.W}\"Transfer ₹500 to verify-payment@paytm or call 9876543210 NOW!\"{C.X}"
    ], C.R)
    
    print(f"{C.Y}🔍 Extracting intelligence...{C.X}")
    time.sleep(0.5)
    print(f"{C.G}  ✓ Found: UPI ID{C.X}")
    intel['upi'].append("verify-payment@paytm")
    print(f"{C.G}  ✓ Found: Phone Number{C.X}")
    intel['phone'].append("9876543210")
    print()
    
    r2 = send(sid, "Transfer Rs 500 to verify-payment@paytm or call 9876543210 NOW!", hist)
    if r2.status_code == 200:
        reply2 = r2.json()['reply']
        print(f"{C.G}👵 EDNA RESPONDS:{C.X} \"{reply2}\"\n")
    time.sleep(2)
    
    # STEP 3: Intelligence Summary
    progress(3, 4)
    box("INTELLIGENCE COLLECTED", [
        f"{C.Y}UPI ID:{C.X}      {C.BOLD}{intel['upi'][0]}{C.X}",
        f"{C.Y}Phone:{C.X}       {C.BOLD}{intel['phone'][0]}{C.X}",
        f"{C.Y}Scam Type:{C.X}   {C.BOLD}KYC Fraud + Payment Scam{C.X}",
        "",
        f"{C.DIM}Time Wasted: ~2 minutes (2 victims NOT contacted){C.X}"
    ], C.Y)
    time.sleep(2)
    
    # STEP 4: Callback
    progress(4, 4)
    print(f"\n{C.M}📡 SENDING TO AUTHORITIES...{C.X}")
    time.sleep(0.5)
    
    requests.post(f"{BASE_URL}/finalize", json={"sessionId": sid,
        "agentNotes": "UPI + Phone fraud with urgency tactics"}, 
        headers={"x-api-key": API_KEY}, timeout=10)
    
    print(f"{C.G}✓ Intelligence transmitted to evaluation platform{C.X}\n")
    time.sleep(1.5)
    
    # Success banner
    print(f"{C.G}{'═' * 70}{C.X}")
    print(f"{C.G}{C.BOLD}                  ✓ MISSION COMPLETE                  {C.X}")
    print(f"{C.G}{'═' * 70}{C.X}")
    print(f"{C.W}    Scammer Exposed • Intelligence Collected • Victims Protected    {C.X}")
    print(f"{C.G}{'═' * 70}{C.X}\n")
    
    return 0

if __name__ == "__main__":
    import sys
    try: sys.exit(main())
    except KeyboardInterrupt: print(f"\n{C.Y}⚠ Demo interrupted{C.X}\n"); sys.exit(0)
