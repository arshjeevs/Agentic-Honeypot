import re
from typing import Dict, List

class IntelligenceEngine:
    def __init__(self):
        # Compiled Regex Patterns for speed
        self.patterns = {
            # Matches: anything@bank (e.g., paytm@upi, 9876543210@ybl)
            "upiIds": re.compile(r'[a-zA-Z0-9.\-_]{2,256}@[a-zA-Z]{2,64}'),
            
            # Matches: Mobile numbers (formats: +91 98765 43210, 9876543210, 09876543210)
            # Logic: Optional +91 or 0, followed by 6-9, then 9 digits
            "phoneNumbers": re.compile(r'(?:\+91[\-\s]?|91[\-\s]?|0)?(?:[6-9]\d{9})\b'),
            
            # Matches: http:// or https:// followed by non-whitespace
            "phishingLinks": re.compile(r'https?://(?:[-\w.]|(?:%[\da-fA-F]{2}))+[^\s]*'),
            
            # Matches: 9 to 18 digits (standard Indian bank account lengths)
            # \b ensures we don't match parts of a larger number
            "bankAccounts": re.compile(r'\b\d{9,18}\b'),
            
            # Matches: High-intent keywords (case insensitive)
            "suspiciousKeywords": re.compile(r'\b(urgent|block|verify|kyc|suspended|pan card|adhaar|expired)\b', re.IGNORECASE)
        }

    def extract(self, text: str) -> Dict[str, List[str]]:
        """
        Scans text and returns a dictionary of found entities.
        """
        results = {}
        for key, pattern in self.patterns.items():
            matches = pattern.findall(text)
            # Clean up results (remove duplicates immediately from this message)
            results[key] = list(set(matches))
        return results

    def merge(self, old_intel: Dict[str, List[str]], new_intel: Dict[str, List[str]]) -> Dict[str, List[str]]:
        """
        Merges new findings into the existing session intelligence.
        Ensures no duplicates in the final lists.
        """
        merged = {}
        keys = ["upiIds", "phoneNumbers", "phishingLinks", "bankAccounts", "suspiciousKeywords"]
        
        for key in keys:
            # Get existing list (or empty) + new list (or empty)
            current_list = old_intel.get(key, [])
            new_items = new_intel.get(key, [])
            
            # Combine and remove duplicates
            merged[key] = list(set(current_list + new_items))
            
        return merged