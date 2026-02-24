#!/usr/bin/env python3
"""Debug script to list available Groq models."""

import os
from groq import Groq
from app.config import settings

print("=" * 60)
print("DEBUG: Available Groq Models")
print("=" * 60)

try:
    api_key = settings.GROQ_API_KEY or os.environ.get("GROQ_API_KEY")
    client = Groq(api_key=api_key)
    
    # List available models
    models = client.models.list()
    print("\nAvailable models:")
    for model in models.data:
        print(f"  - {model.id}")
        
except Exception as e:
    print(f"ERROR: {e}")

print("=" * 60)
