#!/usr/bin/env python3
"""Debug script to test Groq API connection."""

import os
from groq import Groq
from app.config import settings

print("=" * 60)
print("DEBUG: Groq API Connection Test")
print("=" * 60)

# Check environment
print(f"\n1. GROQ_API_KEY from os.environ: {bool(os.environ.get('GROQ_API_KEY'))}")
print(f"2. settings.GROQ_API_KEY: {bool(settings.GROQ_API_KEY)}")
print(f"3. settings.GROQ_MODEL: {settings.GROQ_MODEL}")

# Try to initialize client
print("\n4. Initializing Groq client...")
try:
    api_key = settings.GROQ_API_KEY or os.environ.get("GROQ_API_KEY")
    if not api_key:
        print("   ERROR: No API key found!")
        exit(1)
    
    client = Groq(api_key=api_key)
    print("   ✓ Client initialized successfully")
except Exception as e:
    print(f"   ERROR: {e}")
    exit(1)

# Test models
models_to_test = [
    settings.GROQ_MODEL,
    "llama-3.3-70b-versatile",
    "llama-3.1-8b-instant",
    "openai/gpt-oss-120b",
    "qwen/qwen3-32b"
]

print("\n5. Testing model availability...")
for model in models_to_test:
    if not model:
        print(f"   - Skipping empty model name")
        continue
    
    try:
        print(f"\n   Testing: {model}")
        response = client.chat.completions.create(
            messages=[
                {"role": "system", "content": "You are Edna, a 72-year-old lady."},
                {"role": "user", "content": "Hello, how are you?"}
            ],
            model=model,
            temperature=0.7,
            max_tokens=50
        )
        reply = response.choices[0].message.content
        print(f"   ✓ SUCCESS")
        print(f"   Reply: {reply[:100]}...")
        break
    except Exception as e:
        print(f"   ✗ FAILED: {str(e)[:150]}")

print("\n" + "=" * 60)
