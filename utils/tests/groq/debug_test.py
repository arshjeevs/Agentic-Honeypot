from app.services.scam_detection import detect_scam

test_messages = [
    "Your KYC needs to be updated urgently. Please share your Aadhar number and PAN card details to avoid account suspension.",
    "Your account has suspicious activity. Please call our verification helpline immediately at +919876543210 to resolve this."
]

for msg in test_messages:
    is_scam, reason = detect_scam(msg)
    print(f"\nMessage: {msg[:60]}...")
    print(f"Is Scam: {is_scam}")
    print(f"Reason: {reason}")
