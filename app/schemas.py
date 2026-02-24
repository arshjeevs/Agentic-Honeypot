# app/schemas.py
"""
STRICT API SCHEMAS FOR HACKATHON COMPLIANCE
These schemas enforce the exact request/response format required by judges.
"""
from pydantic import BaseModel, field_validator, Field
from typing import List, Optional, Union, Literal
from enum import Enum

# ============================================================================
# SESSION STATE (INTERNAL ONLY)
# ============================================================================
class SessionState(str, Enum):
    """Internal session lifecycle states"""
    INIT = "INIT"              # Session created, no scam detected yet
    ENGAGING = "ENGAGING"      # Scam detected, agent is engaging
    DONE = "DONE"              # Engagement complete, callback sent

# ============================================================================
# PUBLIC API REQUEST (MUST MATCH HACKATHON SPEC)
# ============================================================================
class Message(BaseModel):
    """Single message in conversation"""
    sender: Literal["scammer", "user"]  # Strict values only
    text: str
    timestamp: Union[str, int]  # ISO-8601 or Unix timestamp
    
    @field_validator('timestamp')
    @classmethod
    def validate_timestamp(cls, v):
        """Convert Unix timestamp to ISO-8601 if needed"""
        if isinstance(v, int):
            from datetime import datetime
            return datetime.fromtimestamp(v / 1000).isoformat() + "Z"
        return v

class Metadata(BaseModel):
    """Optional conversation metadata"""
    channel: Optional[str] = Field(None, examples=["SMS", "WhatsApp", "Email", "Chat"])
    language: Optional[str] = Field(None, examples=["English", "Hindi"])
    locale: Optional[str] = Field(None, examples=["IN", "US"])

class HoneypotRequest(BaseModel):
    """
    PUBLIC API REQUEST FORMAT
    This is the EXACT format judges will send
    """
    sessionId: str
    message: Message
    conversationHistory: List[Message] = Field(default_factory=list)
    metadata: Optional[Metadata] = None

# ============================================================================
# PUBLIC API RESPONSE (MUST MATCH HACKATHON SPEC)
# ============================================================================
class HoneypotResponse(BaseModel):
    """
    PUBLIC API RESPONSE FORMAT
    ⚠️ CRITICAL: Only these two fields allowed
    ❌ NO intelligence, NO scam flags, NO debug info
    """
    status: Literal["success"]  # Always "success"
    reply: str  # AI-generated human-like response

# ============================================================================
# INTERNAL INTELLIGENCE STRUCTURE (NEVER EXPOSED TO API)
# ============================================================================
class ExtractedIntelligence(BaseModel):
    """Intelligence extracted from scammer (internal only)"""
    bankAccounts: List[str] = Field(default_factory=list)
    upiIds: List[str] = Field(default_factory=list)
    phishingLinks: List[str] = Field(default_factory=list)
    phoneNumbers: List[str] = Field(default_factory=list)
    suspiciousKeywords: List[str] = Field(default_factory=list)

# ============================================================================
# GUVI CALLBACK PAYLOAD (SENT ONCE AT END)
# ============================================================================
class GUVICallbackPayload(BaseModel):
    """
    MANDATORY CALLBACK FORMAT
    Sent to: POST https://hackathon.guvi.in/api/updateHoneyPotFinalResult
    """
    sessionId: str
    scamDetected: bool
    totalMessagesExchanged: int
    extractedIntelligence: ExtractedIntelligence
    agentNotes: str

# ============================================================================
# INTERNAL SESSION DATA (STORAGE ONLY)
# ============================================================================
class SessionData(BaseModel):
    """Complete session state (internal storage)"""
    sessionId: str
    state: SessionState = SessionState.INIT
    scam_detected: bool = False
    scam_reason: str = ""
    message_count: int = 0
    intelligence: ExtractedIntelligence = Field(default_factory=ExtractedIntelligence)
    callback_sent: bool = False  # Ensure callback sent only once
    
    class Config:
        use_enum_values = True