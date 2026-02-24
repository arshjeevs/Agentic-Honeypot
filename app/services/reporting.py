import requests
from app.config import settings

def send_callback(session_id: str, session_data: dict):
    """
    Formats the intelligence data and sends it to the GUVI evaluation endpoint.
    """
    url = settings.GUVI_CALLBACK_URL
    
    # Construct the Payload as per PRD Section 12
    payload = {
        "sessionId": session_id,
        "scamDetected": True, # We assume True if we are engaging
        "totalMessagesExchanged": session_data["message_count"],
        "extractedIntelligence": session_data["intel"],
        "agentNotes": "Scammer engaged via Agentic Honeypot. Intelligence extracted successfully."
    }

    try:
        print(f"📡 [Background] Sending Callback for {session_id}...")
        
        # Timeout is important so we don't hang processes
        response = requests.post(url, json=payload, timeout=5)
        
        if response.status_code == 200:
            print(f"✅ [Background] Callback Success for {session_id}")
        else:
            print(f"⚠️ [Background] Callback returned status: {response.status_code}")
            print(f"Response: {response.text}")
            
    except Exception as e:
        print(f"❌ [Background] Callback Failed: {e}")