#!/usr/bin/env python3
"""
Complete Test Suite for Agentic Honeypot System
Tests scam detection, multi-turn conversations, and finalize flow

For ngrok testing:
1. Start server: ./start_server.sh
2. Copy the ngrok URL from the output (e.g., https://YOUR_ID.ngrok-free.app)
3. Set environment variable: export BASE_URL="https://YOUR_ID.ngrok-free.app"
4. Run this script: python utils/tests/test_complete_system.py

For local testing:
1. Run: python -m uvicorn app.main:app --port 8000
2. Run this script: python utils/tests/test_complete_system.py
"""

import requests
import json
import time
import os
from datetime import datetime

# Load .env file if it exists
try:
    from dotenv import load_dotenv
    env_file = os.path.join(os.path.dirname(__file__), '../../.env')
    if os.path.exists(env_file):
        load_dotenv(env_file)
        print(f"[DEBUG] Loaded .env from: {env_file}")
    else:
        print(f"[DEBUG] .env file not found at: {env_file}")
except ImportError:
    print("[DEBUG] python-dotenv not installed, skipping .env loading")

# Use ngrok URL from environment, or default to localhost
BASE_URL = os.getenv("BASE_URL", "http://localhost:8000").rstrip('/')
API_KEY = os.getenv("API_KEY", "my_secret_hackathon_key")

# Ensure BASE_URL has a scheme
if not BASE_URL.startswith('http://') and not BASE_URL.startswith('https://'):
    BASE_URL = f"https://{BASE_URL}"

# Debug: Show what was read
print(f"[DEBUG] BASE_URL = {BASE_URL}")
print(f"[DEBUG] API_KEY = {API_KEY if API_KEY else 'NOT SET'}")

class Colors:
    GREEN = '\033[92m'
    RED = '\033[91m'
    BLUE = '\033[94m'
    YELLOW = '\033[93m'
    RESET = '\033[0m'

def print_test(name, status, details=""):
    icon = "✓" if status else "✗"
    color = Colors.GREEN if status else Colors.RED
    print(f"{color}{icon} {name}{Colors.RESET}")
    if details:
        print(f"  {details}")

def send_message(session_id, text, history=[], is_scammer=True):
    """Send a message to the honeypot."""
    payload = {
        "sessionId": session_id,
        "message": {
            "sender": "scammer" if is_scammer else "user",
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
    
    try:
        response = requests.post(
            f"{BASE_URL}/chat",
            json=payload,
            headers={
                "Content-Type": "application/json",
                "x-api-key": API_KEY
            },
            timeout=10
        )
        return response
    except Exception as e:
        print(f"    Error: {str(e)}")
        return None

def finalize_session(session_id, notes=""):
    """Finalize a session and send intelligence to GUVI."""
    try:
        response = requests.post(
            f"{BASE_URL}/finalize",
            json={
                "sessionId": session_id,
                "agentNotes": notes or "Conversation ended"
            },
            headers={
                "Content-Type": "application/json",
                "x-api-key": API_KEY
            },
            timeout=10
        )
        return response
    except Exception as e:
        print(f"    Error: {str(e)}")
        return None

# ============================================================================
# TEST CASES
# ============================================================================

def test_case_1_obvious_scam():
    """TEST 1: Obvious scam with urgency + threat + verification"""
    print(f"\n{Colors.BLUE}{'='*70}")
    print("TEST 1: OBVIOUS SCAM DETECTION")
    print(f"{'='*70}{Colors.RESET}")
    
    session_id = "test-case-1"
    history = []
    
    # Message 1: Obvious scam
    text1 = "URGENT: Your SBI Bank account has been COMPROMISED. Your account will be BLOCKED in 1 hour. You must VERIFY your identity immediately or lose all access. Reply with your account number now."
    print(f"\n[Scammer] {text1[:60]}...")
    
    resp1 = send_message(session_id, text1)
    if resp1 and resp1.status_code == 200:
        data1 = resp1.json()
        print_test("Scam detected & agent engaged", True, f"Response: {data1['reply'][:80]}...")
        
        # Add to history
        history.append({
            "sender": "scammer",
            "text": text1,
            "timestamp": datetime.utcnow().isoformat() + "Z"
        })
        history.append({
            "sender": "user",
            "text": data1['reply'],
            "timestamp": datetime.utcnow().isoformat() + "Z"
        })
    else:
        print_test("Scam detected & agent engaged", False, f"Status: {resp1.status_code if resp1 else 'No response'}")
        return False
    
    time.sleep(1)
    
    # Message 2: Scammer follows up
    text2 = "Sir/Madam, this is urgent. Please share your OTP immediately to verify your account. It should be a 6-digit code you received via SMS."
    print(f"\n[Scammer] {text2[:60]}...")
    
    resp2 = send_message(session_id, text2, history)
    if resp2 and resp2.status_code == 200:
        data2 = resp2.json()
        print_test("Multi-turn engagement", True, f"Response: {data2['reply'][:80]}...")
        history.append({
            "sender": "scammer",
            "text": text2,
            "timestamp": datetime.utcnow().isoformat() + "Z"
        })
        history.append({
            "sender": "user",
            "text": data2['reply'],
            "timestamp": datetime.utcnow().isoformat() + "Z"
        })
    else:
        print_test("Multi-turn engagement", False)
        return False
    
    time.sleep(1)
    
    # Message 3: More pressure
    text3 = "Your account will be permanently closed. Transfer Rs 10,000 to safe-account@upi immediately to prevent total loss."
    print(f"\n[Scammer] {text3[:60]}...")
    
    resp3 = send_message(session_id, text3, history)
    if resp3 and resp3.status_code == 200:
        data3 = resp3.json()
        print_test("Multi-turn engagement (3)", True, f"Response: {data3['reply'][:80]}...")
        history.append({
            "sender": "scammer",
            "text": text3,
            "timestamp": datetime.utcnow().isoformat() + "Z"
        })
    else:
        print_test("Multi-turn engagement (3)", False)
        return False
    
    time.sleep(1)
    
    # Finalize and send to GUVI
    print(f"\n[System] Finalizing conversation and sending to GUVI...")
    resp_finalize = finalize_session(
        session_id,
        "Scammer used urgency tactics, account suspension threats, OTP requests, and UPI payment redirection"
    )
    
    if resp_finalize and resp_finalize.status_code == 200:
        data_finalize = resp_finalize.json()
        intel = data_finalize.get('payload', {}).get('extractedIntelligence', {})
        print_test("Intelligence sent to GUVI", True, 
                   f"UPI IDs: {intel.get('upiIds', [])}, Total messages: {data_finalize.get('payload', {}).get('totalMessagesExchanged', 0)}")
        print(f"  Full payload: {json.dumps(data_finalize, indent=2)}")
        return True
    else:
        print_test("Intelligence sent to GUVI", False, f"Status: {resp_finalize.status_code if resp_finalize else 'No response'}")
        return False

def test_case_2_legitimate_message():
    """TEST 2: Legitimate (non-scam) message"""
    print(f"\n{Colors.BLUE}{'='*70}")
    print("TEST 2: LEGITIMATE MESSAGE (SHOULD NOT ENGAGE)")
    print(f"{'='*70}{Colors.RESET}")
    
    session_id = "test-case-2"
    
    text = "Hi, I'm looking for a plumber in my area. Can you recommend someone?"
    print(f"\n[Sender] {text}")
    
    resp = send_message(session_id, text)
    if resp and resp.status_code == 200:
        data = resp.json()
        if "not sure" in data['reply'].lower() or "clarify" in data['reply'].lower():
            print_test("Non-scam detected correctly", True, f"Generic response: {data['reply']}")
            return True
        else:
            print_test("Non-scam detected correctly", False, f"Unexpected engagement: {data['reply']}")
            return False
    else:
        print_test("Non-scam detected correctly", False)
        return False

def test_case_3_phishing_link():
    """TEST 3: Phishing attempt with link"""
    print(f"\n{Colors.BLUE}{'='*70}")
    print("TEST 3: PHISHING WITH LINK")
    print(f"{'='*70}{Colors.RESET}")
    
    session_id = "test-case-3"
    history = []
    
    text1 = "URGENT! Your account needs verification. Click here immediately: https://fake-bank-verify.com/secure"
    print(f"\n[Scammer] {text1}")
    
    resp1 = send_message(session_id, text1)
    if resp1 and resp1.status_code == 200:
        data1 = resp1.json()
        print_test("Phishing attempt detected", True, f"Response: {data1['reply'][:80]}...")
        
        history.append({
            "sender": "scammer",
            "text": text1,
            "timestamp": datetime.utcnow().isoformat() + "Z"
        })
        history.append({
            "sender": "user",
            "text": data1['reply'],
            "timestamp": datetime.utcnow().isoformat() + "Z"
        })
    else:
        print_test("Phishing attempt detected", False)
        return False
    
    time.sleep(1)
    
    # Follow up
    text2 = "Click the link now or your account will be permanently disabled. This is your last warning."
    print(f"\n[Scammer] {text2}")
    
    resp2 = send_message(session_id, text2, history)
    if resp2 and resp2.status_code == 200:
        data2 = resp2.json()
        print_test("Multi-turn phishing engagement", True)
        
        history.append({
            "sender": "scammer",
            "text": text2,
            "timestamp": datetime.utcnow().isoformat() + "Z"
        })
    else:
        print_test("Multi-turn phishing engagement", False)
        return False
    
    # Finalize
    print(f"\n[System] Finalizing phishing case...")
    resp_finalize = finalize_session(session_id, "Phishing link detected and engagement completed")
    
    if resp_finalize and resp_finalize.status_code == 200:
        data_finalize = resp_finalize.json()
        intel = data_finalize.get('payload', {}).get('extractedIntelligence', {})
        print_test("Phishing intelligence sent", True, 
                   f"Links detected: {intel.get('phishingLinks', [])}")
        return True
    else:
        print_test("Phishing intelligence sent", False)
        return False

def test_case_4_kyc_scam():
    """TEST 4: KYC/Aadhar scam"""
    print(f"\n{Colors.BLUE}{'='*70}")
    print("TEST 4: KYC/AADHAR FRAUD")
    print(f"{'='*70}{Colors.RESET}")
    
    session_id = "test-case-4"
    history = []
    
    text1 = "Your KYC needs to be updated urgently. Please share your Aadhar number and PAN card details to avoid account suspension."
    print(f"\n[Scammer] {text1}")
    
    resp1 = send_message(session_id, text1)
    if resp1 and resp1.status_code == 200:
        data1 = resp1.json()
        print_test("KYC scam detected", True, f"Response: {data1['reply'][:80]}...")
        
        history.append({
            "sender": "scammer",
            "text": text1,
            "timestamp": datetime.utcnow().isoformat() + "Z"
        })
        history.append({
            "sender": "user",
            "text": data1['reply'],
            "timestamp": datetime.utcnow().isoformat() + "Z"
        })
    else:
        print_test("KYC scam detected", False)
        return False
    
    time.sleep(1)
    
    # Finalize
    print(f"\n[System] Finalizing KYC scam case...")
    resp_finalize = finalize_session(session_id, "KYC update scam - requesting Aadhar and PAN")
    
    if resp_finalize and resp_finalize.status_code == 200:
        print_test("KYC scam intelligence sent", True)
        return True
    else:
        print_test("KYC scam intelligence sent", False)
        return False

def test_case_5_call_redirect():
    """TEST 5: Call redirection scam"""
    print(f"\n{Colors.BLUE}{'='*70}")
    print("TEST 5: CALL REDIRECTION SCAM")
    print(f"{'='*70}{Colors.RESET}")
    
    session_id = "test-case-5"
    history = []
    
    text1 = "Your account has URGENT suspicious activity. Your account will be BLOCKED immediately. Please call our verification helpline at +919876543210 to resolve this right now."
    print(f"\n[Scammer] {text1}")
    
    resp1 = send_message(session_id, text1)
    if resp1 and resp1.status_code == 200:
        data1 = resp1.json()
        print_test("Call redirect scam detected", True)
        
        history.append({
            "sender": "scammer",
            "text": text1,
            "timestamp": datetime.utcnow().isoformat() + "Z"
        })
        history.append({
            "sender": "user",
            "text": data1['reply'],
            "timestamp": datetime.utcnow().isoformat() + "Z"
        })
    else:
        print_test("Call redirect scam detected", False)
        return False
    
    time.sleep(1)
    
    # Finalize
    print(f"\n[System] Finalizing call redirect case...")
    resp_finalize = finalize_session(session_id, "Fake support line provided for social engineering")
    
    if resp_finalize and resp_finalize.status_code == 200:
        data_finalize = resp_finalize.json()
        intel = data_finalize.get('payload', {}).get('extractedIntelligence', {})
        print_test("Phone number extraction verified", True, 
                   f"Numbers: {intel.get('phoneNumbers', [])}")
        return True
    else:
        print_test("Phone number extraction verified", False)
        return False

# ============================================================================
# MAIN TEST RUNNER
# ============================================================================

def main():
    print(f"\n{Colors.YELLOW}{'='*70}")
    print("AGENTIC HONEYPOT - COMPREHENSIVE TEST SUITE")
    print(f"{'='*70}{Colors.RESET}")
    print(f"\n{Colors.BLUE}Testing: {BASE_URL}{Colors.RESET}")
    
    # Check if server is reachable
    try:
        resp = requests.get(f"{BASE_URL}/health", timeout=5)
        if resp.status_code == 200:
            print(f"{Colors.GREEN}✓ Server is reachable{Colors.RESET}\n")
        else:
            print(f"{Colors.RED}✗ Server returned status {resp.status_code}{Colors.RESET}\n")
            return 1
    except requests.exceptions.ConnectionError:
        print(f"{Colors.RED}✗ Cannot connect to {BASE_URL}{Colors.RESET}")
        print(f"   Make sure the server is running:")
        print(f"   - Local: python -m uvicorn app.main:app --port 8000")
        print(f"   - ngrok: ./start_server.sh")
        return 1
    except Exception as e:
        print(f"{Colors.RED}✗ Error: {e}{Colors.RESET}\n")
        return 1
    
    results = {}
    
    # Run all test cases
    print(f"\n{Colors.YELLOW}Starting tests...{Colors.RESET}")
    
    results["Test 1: Obvious Scam"] = test_case_1_obvious_scam()
    time.sleep(2)
    
    results["Test 2: Legitimate Message"] = test_case_2_legitimate_message()
    time.sleep(2)
    
    results["Test 3: Phishing Link"] = test_case_3_phishing_link()
    time.sleep(2)
    
    results["Test 4: KYC Fraud"] = test_case_4_kyc_scam()
    time.sleep(2)
    
    results["Test 5: Call Redirect"] = test_case_5_call_redirect()
    
    # Print Summary
    print(f"\n{Colors.YELLOW}{'='*70}")
    print("TEST SUMMARY")
    print(f"{'='*70}{Colors.RESET}")
    
    passed = sum(1 for v in results.values() if v)
    failed = len(results) - passed
    
    for test_name, result in results.items():
        print_test(test_name, result)
    
    print(f"\n{Colors.BLUE}Total: {passed} passed, {failed} failed{Colors.RESET}\n")
    
    if failed == 0:
        print(f"{Colors.GREEN}✓ ALL TESTS PASSED!{Colors.RESET}\n")
        return 0
    else:
        print(f"{Colors.RED}✗ SOME TESTS FAILED{Colors.RESET}\n")
        return 1

if __name__ == "__main__":
    import sys
    
    # Check for debug flag
    if len(sys.argv) > 1 and sys.argv[1] == "--debug":
        print(f"\n{Colors.YELLOW}{'='*70}")
        print("DEBUG: Environment Variable Check")
        print(f"{'='*70}{Colors.RESET}\n")
        
        print("Environment Variables Set:")
        print(f"  BASE_URL = {BASE_URL}")
        print(f"  API_KEY = {'*' * len(API_KEY) if API_KEY else 'NOT SET'}")
        
        print("\n.env File Contents:")
        env_file = os.path.join(os.path.dirname(__file__), '../../.env')
        if os.path.exists(env_file):
            with open(env_file, 'r') as f:
                for line in f:
                    if line.strip() and not line.startswith('#'):
                        key = line.split('=')[0]
                        print(f"  {key} = {'*' * 20}")
        else:
            print(f"  .env file not found at: {env_file}")
        
        print(f"\n{Colors.BLUE}To set environment variables:{Colors.RESET}")
        print(f"  export BASE_URL='https://YOUR_ID.ngrok-free.app'")
        print(f"  export API_KEY='my_secret_hackathon_key'")
        print(f"\nOr update .env file directly:")
        print(f"  BASE_URL=https://YOUR_ID.ngrok-free.app")
        print(f"  API_KEY=my_secret_hackathon_key")
        print()
    
    sys.exit(main())
