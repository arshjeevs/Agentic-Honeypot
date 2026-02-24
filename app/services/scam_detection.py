"""
Scam Detection Service
Determines if a message contains scam intent before engaging the agent.
"""

import re
from typing import Tuple

class ScamDetector:
    def __init__(self):
        # Scam intent patterns
        self.urgent_patterns = re.compile(
            r'\b(urgent|immediate|asap|now|quickly|hurry|right away|emergency|critical|alarming)\b',
            re.IGNORECASE
        )
        
        self.threat_patterns = re.compile(
            r'\b(block|blocked|suspend|suspended|lock|locked|freeze|frozen|close|closed|banned|cancel|cancelled|terminate|terminated|deactivat|disable|disabled)\b',
            re.IGNORECASE
        )
        
        self.verification_patterns = re.compile(
            r'\b(verify|confirm|validate|authenticate|authorize|sign in|log in|update|check|review)\b',
            re.IGNORECASE
        )
        
        self.financial_patterns = re.compile(
            r'\b(transfer|send|pay|deposit|withdraw|upi|account|bank|card|credit|debit)\b',
            re.IGNORECASE
        )

    def detect(self, text: str) -> Tuple[bool, str]:
        """
        Analyze message for scam intent.
        
        Returns:
            (is_scam: bool, reason: str)
        """
        text_lower = text.lower()
        
        # Score-based detection
        score = 0
        reasons = []
        
        # Check for urgency + threat (classic phishing)
        if self.urgent_patterns.search(text) and self.threat_patterns.search(text):
            score += 3
            reasons.append("Urgency + Account Threat Pattern")
        
        # Check for verification + financial request (classic phishing)
        if self.verification_patterns.search(text) and self.financial_patterns.search(text):
            score += 3
            reasons.append("Verification + Financial Request Pattern")
        
        # Single strong indicators
        if self.urgent_patterns.search(text):
            score += 1
            reasons.append("Urgency Detected")
        
        if self.threat_patterns.search(text):
            score += 1
            reasons.append("Account Threat Detected")
        
        if self.financial_patterns.search(text):
            score += 1
            reasons.append("Financial Action Requested")
        
        # Check for common scam keywords (HIGH VALUE)
        sensitive_keywords = ['otp', 'kyc', 'aadhar', 'pan', 'ssn', 'cvv', 'password']
        if any(kw in text_lower for kw in sensitive_keywords):
            score += 3
            reasons.append("Sensitive Information Requested (OTP/KYC/Aadhar)")
        
        # Check for phone numbers in message (social engineering)
        if self.financial_patterns.search(text) and any(c.isdigit() for c in text):
            phone_pattern = re.compile(r'\+?\d{10,}')
            if phone_pattern.search(text):
                score += 2
                reasons.append("Phone Number Present")
        
        # Threshold: score >= 4 is likely scam (lowered from 5 to catch more cases)
        is_scam = score >= 4
        reason = " | ".join(reasons) if reasons else "No scam indicators"
        
        return is_scam, reason

def detect_scam(text: str) -> Tuple[bool, str]:
    """Convenience function to detect scam."""
    detector = ScamDetector()
    return detector.detect(text)
