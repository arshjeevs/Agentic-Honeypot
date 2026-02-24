"""
AGENTIC HONEYPOT - HACKATHON COMPLIANT API
Refactored for strict compliance with judge requirements.

KEY PRINCIPLES:
1. Public API exposes ONLY {"status": "success", "reply": "..."}
2. All intelligence, detection, state is INTERNAL
3. Callback sent automatically when engagement completes
4. Session state properly managed (INIT -> ENGAGING -> DONE)
"""
from fastapi import FastAPI, Header, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
import requests
from typing import Dict
from apscheduler.schedulers.background import BackgroundScheduler
import logging
import atexit
from app.schemas import (
    HoneypotRequest, HoneypotResponse, SessionData,
    SessionState, GUVICallbackPayload, ExtractedIntelligence
)
from app.config import settings
from app.services.intelligence import IntelligenceEngine
from app.services.llm import LLMService
from app.services.scam_detection import detect_scam

app = FastAPI(
    title="Agentic Honeypot",
    description="AI-powered scam detection and intelligence extraction system",
    version="2.0.0"
)

# ============================================================================
# SELF-PING SCHEDULER (Keep Render Service Alive)
# ============================================================================
logger = logging.getLogger(__name__)

def self_ping():
    """Ping own health endpoint to keep service alive"""
    try:
        base_url = settings.BASE_URL if hasattr(settings, 'BASE_URL') and settings.BASE_URL else "https://agentic-honeypot-by0t.onrender.com"
        response = requests.get(f"{base_url}/health", timeout=10)
        logger.info(f"Self-ping: {response.status_code}")
    except Exception as e:
        logger.warning(f"Self-ping failed: {e}")

# Initialize scheduler
scheduler = BackgroundScheduler()
scheduler.add_job(func=self_ping, trigger="interval", minutes=10)
scheduler.start()

# Shut down scheduler on app exit
atexit.register(lambda: scheduler.shutdown())

# ============================================================================
# MIDDLEWARE
# ============================================================================
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow GUVI platform
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    """Log validation errors for debugging"""
    body = await request.body()
    print(f"[ERROR] Validation failed: {exc.errors()}")
    print(f"[ERROR] Body: {body.decode('utf-8')}")
    return JSONResponse(
        status_code=422,
        content={"detail": exc.errors()}
    )

# ============================================================================
# SERVICES & STORAGE
# ============================================================================
intelligence_engine = IntelligenceEngine()
llm_service = LLMService()

# In-memory session storage (use Redis in production)
sessions: Dict[str, SessionData] = {}

# ============================================================================
# TERMINATION LOGIC
# ============================================================================
def should_terminate_session(session: SessionData, new_message: str) -> bool:
    """
    Decide if engagement should end
    Triggers automatic GUVI callback
    
    Termination conditions:
    - Extracted sufficient intelligence (3+ items)
    - Conversation exceeded 15 exchanges
    
    NOTE: End-signal detection removed as it was too simplistic and caused
    premature termination on casual phrases like "thanks for letting me know"
    """
    # Check message count - raised threshold to 15 for better engagement
    if session.message_count >= 15:
        return True
    
    # Check intelligence extraction success
    intel = session.intelligence
    total_intel = (
        len(intel.upiIds) + len(intel.phoneNumbers) + 
        len(intel.phishingLinks) + len(intel.bankAccounts)
    )
    if total_intel >= 3:
        return True
    
    return False

# ============================================================================
# GUVI CALLBACK
# ============================================================================
def send_guvi_callback(session: SessionData) -> bool:
    """
    Send final intelligence to GUVI evaluation endpoint
    ⚠️ CRITICAL: Called exactly once per session
    """
    if session.callback_sent:
        print(f"[CALLBACK] Already sent for {session.sessionId}")
        return True
    
    payload = GUVICallbackPayload(
        sessionId=session.sessionId,
        scamDetected=session.scam_detected,
        totalMessagesExchanged=session.message_count,
        extractedIntelligence=session.intelligence,
        agentNotes=session.scam_reason or "Scam engagement completed successfully"
    )
    
    try:
        response = requests.post(
            settings.GUVI_CALLBACK_URL,
            json=payload.model_dump(),
            timeout=5,
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 200:
            print(f"✅ [GUVI] Callback success: {session.sessionId}")
            session.callback_sent = True
            session.state = SessionState.DONE
            return True
        else:
            print(f"⚠️ [GUVI] Status {response.status_code}: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ [GUVI] Callback failed: {e}")
        return False

# ============================================================================
# PUBLIC API ENDPOINT (HACKATHON SPEC)
# ============================================================================
@app.post("/honeypot/message", response_model=HoneypotResponse)
async def honeypot_message(
    request: HoneypotRequest,
    x_api_key: str = Header(None, alias="x-api-key")
):
    """
    PUBLIC HACKATHON ENDPOINT
    
    This endpoint:
    1. Accepts incoming messages (from judges)
    2. Detects scam intent (internal)
    3. Generates human-like replies
    4. Extracts intelligence (internal)
    5. Automatically sends callback when done
    
    ⚠️ Response contains ONLY status and reply
    """
    # ========== DEBUG: Print full request ==========
    print("\n" + "="*80)
    print("📥 INCOMING REQUEST")
    print("="*80)
    print(f"Headers: x-api-key = {x_api_key[:10]}..." if x_api_key else "No API key")
    print(f"Request Body:\n{request.model_dump_json(indent=2)}")
    print("="*80 + "\n")
    
    # ========== AUTHENTICATION ==========
    if x_api_key != settings.API_SECRET_KEY:
        raise HTTPException(status_code=401, detail="Invalid API Key")
    
    sid = request.sessionId
    incoming_text = request.message.text
    
    print(f"\n[{sid}] New message: {incoming_text[:50]}...")
    
    # ========== SESSION INITIALIZATION ==========
    if sid not in sessions:
        sessions[sid] = SessionData(
            sessionId=sid,
            state=SessionState.INIT,
            intelligence=ExtractedIntelligence()
        )
        print(f"[{sid}] Session created")
    
    session = sessions[sid]
    
    # ========== CHECK IF SESSION ALREADY DONE ==========
    if session.state == SessionState.DONE:
        return HoneypotResponse(
            status="success",
            reply="Sorry, I can't continue this conversation."
        )
    
    # ========== SCAM DETECTION (First Message) ==========
    if session.state == SessionState.INIT:
        is_scam, reason = detect_scam(incoming_text)
        
        if is_scam:
            # Scam detected - engage
            session.scam_detected = True
            session.scam_reason = reason
            session.state = SessionState.ENGAGING
            session.message_count = 1
            print(f"[{sid}] 🚨 SCAM DETECTED: {reason}")
        else:
            # Not a scam - give neutral response
            print(f"[{sid}] ✅ No scam detected")
            return HoneypotResponse(
                status="success",
                reply="I'm not sure what you're asking. Could you clarify?"
            )
    
    # ========== INTELLIGENCE EXTRACTION ==========
    if session.scam_detected:
        new_intel = intelligence_engine.extract(incoming_text)
        session.intelligence = ExtractedIntelligence(**intelligence_engine.merge(
            session.intelligence.model_dump(),
            new_intel
        ))
        
        # Increment message count
        if session.message_count > 0:
            session.message_count += 1
        
        print(f"[{sid}] Intelligence: UPI={len(session.intelligence.upiIds)}, "
              f"Phone={len(session.intelligence.phoneNumbers)}, "
              f"Links={len(session.intelligence.phishingLinks)}")
    
    # ========== AI RESPONSE GENERATION ==========
    if session.scam_detected:
        reply_text = llm_service.generate_reply(
            request.conversationHistory,
            incoming_text
        )
    else:
        reply_text = "I don't think I can help with that."
    
    # ========== TERMINATION CHECK ==========
    if session.scam_detected and should_terminate_session(session, incoming_text):
        print(f"[{sid}] 🏁 Termination criteria met")
        
        # Send callback asynchronously (don't block response)
        # In production, use background tasks
        send_guvi_callback(session)
        
        # Final reply
        reply_text = "Okay, I understand. Thanks for letting me know."
    
    # ========== PUBLIC RESPONSE (SPEC COMPLIANT) ==========
    return HoneypotResponse(
        status="success",
        reply=reply_text
    )

# ============================================================================
# MANUAL FINALIZE ENDPOINT (OPTIONAL/BACKUP)
# ============================================================================
@app.post("/finalize")
async def manual_finalize(
    body: dict,
    x_api_key: str = Header(None, alias="x-api-key")
):
    """
    MANUAL FINALIZATION (Optional)
    Used if automatic termination doesn't trigger
    or for testing purposes
    """
    if x_api_key != settings.API_SECRET_KEY:
        raise HTTPException(status_code=401, detail="Invalid API Key")
    
    sid = body.get("sessionId")
    if not sid or sid not in sessions:
        raise HTTPException(status_code=404, detail="Session not found")
    
    session = sessions[sid]
    
    if not session.scam_detected:
        raise HTTPException(status_code=400, detail="No scam detected")
    
    # Override agent notes if provided
    if body.get("agentNotes"):
        session.scam_reason = body["agentNotes"]
    
    # Send callback
    success = send_guvi_callback(session)
    
    if success:
        return {
            "status": "success",
            "message": "Intelligence sent to GUVI",
            "sessionId": sid,
            "totalMessages": session.message_count
        }
    else:
        return {
            "status": "error",
            "message": "Failed to send callback",
            "sessionId": sid
        }

# ============================================================================
# HEALTH & DEBUG ENDPOINTS
# ============================================================================
@app.get("/health")
async def health():
    """Health check for judges/monitoring"""
    return {
        "status": "healthy",
        "service": "Agentic Honeypot",
        "sessions_active": len([s for s in sessions.values() if s.state == SessionState.ENGAGING])
    }

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "service": "Agentic Honeypot API",
        "version": "2.0.0",
        "endpoints": {
            "main": "POST /honeypot/message",
            "health": "GET /health",
            "finalize": "POST /finalize (optional)"
        }
    }

# ============================================================================
# DEBUG ENDPOINT (Remove in production)
# ============================================================================
@app.get("/debug/sessions")
async def debug_sessions(x_api_key: str = Header(None, alias="x-api-key")):
    """View all session states (debugging only)"""
    if x_api_key != settings.API_SECRET_KEY:
        raise HTTPException(status_code=401)
    
    return {
        "total_sessions": len(sessions),
        "sessions": {
            sid: {
                "state": s.state,
                "scam_detected": s.scam_detected,
                "messages": s.message_count,
                "callback_sent": s.callback_sent
            }
            for sid, s in sessions.items()
        }
    }
