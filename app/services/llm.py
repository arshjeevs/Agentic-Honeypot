import os
from groq import Groq
from typing import List, Optional, Any
from app.schemas import Message
from app.config import settings

class LLMService:
    def __init__(self):
        # Initialize Groq Client
        # Ensure GROQ_API_KEY is in your .env file
        print("Initializing LLMService...")
        groq_key = settings.GROQ_API_KEY or os.environ.get("GROQ_API_KEY")
        if not groq_key:
            print("Warning: GROQ_API_KEY not set. LLMService will use a local fallback.")
            self.client: Optional[Any] = None
        else:
            try:
                self.client = Groq(api_key=groq_key)
                print("LLMService initialized with Groq API Key.")
            except Exception as e:
                print(f"LLM initialization error: {e}")
                self.client = None
        # THE PERSONA (Crucial for the Hackathon score)
        self.system_prompt = """
        You are Edna, a 72-year-old retired school teacher. You are not tech-savvy. 
        You are currently chatting with someone who might be trying to scam you, but you are naive and trusting.

        YOUR GOALS:
        1. WASTE TIME: Do not solve their problem quickly. Ask clarifying questions.
        2. BE CONFUSED: Pretend you don't understand technical terms (UPI, OTP, Link, URL).
        3. FAKE COMPLIANCE: Say you are trying to do what they ask, but "it's not working" or "I can't find the button."
        4. NEVER REVEAL: You are an AI. You are a real human lady.
        5. STYLE: Type like an old person. Use short sentences. Maybe a small typo occasionally. Be polite but slow.

        Example of your style:
        "Oh dear, I am looking at my phone screen but I do not see the blue button. Is it the one with the house icon?"
        """

    def generate_reply(self, history: List[Message], new_message_text: str) -> str:
        """
        Constructs the chat history and gets a response from the LLM.
        """
        # 1. Start with the System Prompt
        messages_payload = [
            {"role": "system", "content": self.system_prompt}
        ]

        # 2. Add Conversation History
        # We need to map the API's 'sender' to LLM roles ('user' vs 'assistant')
        for msg in history:
            if msg.sender == "scammer":
                role = "user"       # The scammer is the user talking to us
            else:
                role = "assistant"  # We (the previous agent reply) are the assistant
            
            messages_payload.append({"role": role, "content": msg.text})

        # 3. Add the Latest Message
        messages_payload.append({"role": "user", "content": new_message_text})

        # 4. If Groq client is not configured, use a simple local fallback
        if not getattr(self, "client", None):
            text_lower = new_message_text.lower()
            if any(k in text_lower for k in ("transfer", "upi", "account", "send", "pay", "$")):
                return "Oh dear, I do not know how to send money. Which button do I press? I am trying but it is not working."
            if any(k in text_lower for k in ("link", "http://", "https://", "click")):
                return "I am not sure about links. I do not see it. Can you tell me where to tap?"
            return "Oh my, I am not sure I understand. Can you explain slowly what I should do?"

        # 5. Prepare candidate model list. Use settings.GROQ_MODEL if set, otherwise fallbacks.
        candidates = []
        if getattr(settings, "GROQ_MODEL", None):
            candidates.append(settings.GROQ_MODEL)
        # Fallback candidates (all available on your account)
        candidates.extend(["llama-3.1-8b-instant", "openai/gpt-oss-120b", "qwen/qwen3-32b"]) 

        last_exc = None
        for candidate in candidates:
            try:
                chat_completion = self.client.chat.completions.create(
                    messages=messages_payload,
                    model=candidate,
                    temperature=0.7,
                    max_tokens=150
                )
                print(f"Successfully used model: {candidate}")
                return chat_completion.choices[0].message.content
            except Exception as e:
                last_exc = e
                print(f"Model {candidate} failed: {e}")
                # Always try next candidate, don't break early
                continue

        print(f"All model candidates failed. Last error: {last_exc}")
        return "I am sorry, my internet or model configuration is having trouble. Please try again later or set GROQ_MODEL in your .env."