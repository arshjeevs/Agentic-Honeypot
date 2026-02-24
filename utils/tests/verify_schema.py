"""
Quick test to verify schema serialization matches GUVI requirements
"""
from app.schemas import GUVICallbackPayload, ExtractedIntelligence
import json

# Test data
intel = ExtractedIntelligence(
    bankAccounts=["1234-5678-9012"],
    upiIds=["scammer@paytm"],
    phishingLinks=["http://fake-bank.com"],
    phoneNumbers=["+919876543210"],
    suspiciousKeywords=["urgent", "verify now"]
)

payload = GUVICallbackPayload(
    sessionId="test-123",
    scamDetected=True,
    totalMessagesExchanged=5,
    extractedIntelligence=intel,
    agentNotes="Scammer used urgency tactics"
)

# Check serialization
serialized = payload.model_dump()
print("Serialized payload:")
print(json.dumps(serialized, indent=2))

# Verify all required fields are present
required = ["sessionId", "scamDetected", "totalMessagesExchanged", "extractedIntelligence", "agentNotes"]
for field in required:
    if field in serialized:
        print(f"✅ {field}")
    else:
        print(f"❌ MISSING: {field}")
