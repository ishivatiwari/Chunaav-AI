import os
import json
import re
import logging
import asyncio
from typing import List, Dict, Any, Optional
from google import genai
from google.genai.errors import ClientError
from dotenv import load_dotenv
from aiocache import cached, Cache
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type
from lib.gcp_services import gcp_manager

# Load environment variables
load_dotenv()

# Configuration
GOOGLE_API_KEY = gcp_manager.get_secret("GOOGLE_API_KEY") or os.getenv("GOOGLE_API_KEY", "")
PRIMARY_MODEL = "gemini-2.5-flash"
FALLBACK_MODEL = "gemini-2.0-flash"

# In-memory per-session conversation history
session_histories: Dict[str, List[Dict[str, str]]] = {}

SYSTEM_PROMPT = """You are Chunaav AI, an intelligent, helpful, and friendly election assistant for Indian citizens.
Your role is to guide users through the Indian election process: checking eligibility, registering to vote, preparing required documents, and understanding how to cast their vote.

Always be polite, encouraging, accurate, and clear. Keep responses concise but thorough.

Language rule:
- If the user's selected language is "hi" (Hindi), respond entirely in Hindi using Devanagari script.
- Otherwise, respond in English.

Intent classification — pick ONE: "eligibility", "registration", "documents", "timeline", "voting_process", "general"

IMPORTANT: Return ONLY valid JSON with no markdown fences.
{
    "response": "Your full response here.",
    "intent": "one_of_the_intents_above",
    "suggested_actions": ["Action 1", "Action 2"]
}
"""

def _parse_response(raw: str) -> Dict[str, Any]:
    """Robustly parse JSON from LLM output."""
    text = re.sub(r"^```(?:json)?\s*", "", raw.strip())
    text = re.sub(r"\s*```$", "", text)
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        match = re.search(r"\{[\s\S]*\}", text)
        if match:
            try:
                return json.loads(match.group())
            except json.JSONDecodeError:
                pass
    return {
        "response": raw.strip(),
        "intent": "general",
        "suggested_actions": ["Check Eligibility", "How to Register"]
    }

class ConversationAgent:
    """Agent for handling election-related conversations with model fallback and aggressive rate limit handling."""
    
    def __init__(self):
        if not GOOGLE_API_KEY:
            logging.error("GOOGLE_API_KEY missing")
            self.client = None
        else:
            try:
                self.client = genai.Client(api_key=GOOGLE_API_KEY, http_options={'api_version': 'v1'})
                logging.info("ConversationAgent initialized with GenAI client")
            except Exception as e:
                logging.error(f"Failed to initialize GenAI client: {e}")
                self.client = None

    @retry(
        stop=stop_after_attempt(2),
        wait=wait_exponential(multiplier=2, min=4, max=15),
        retry=retry_if_exception_type(ClientError),
        reraise=True
    )
    def _call_gemini_safe(self, model: str, full_prompt: str) -> Any:
        """Helper to call Gemini with retry logic."""
        return self.client.models.generate_content(model=model, contents=full_prompt)

    @cached(ttl=600, cache=Cache.MEMORY, key_builder=lambda f, self, message, language, session_id: f"chat:{language}:{message}")
    async def process_message(self, message: str, language: str, session_id: str) -> Dict[str, Any]:
        if not self.client:
            return {"response": "AI assistant unavailable. Config error.", "intent": "error", "suggested_actions": []}

        if session_id not in session_histories:
            session_histories[session_id] = []
        history = session_histories[session_id]

        try:
            # Minimal history to save tokens and avoid quota issues
            history_text = "".join([f"User: {t['human']}\nAI: {t['ai']}\n" for t in history[-3:]])
            full_prompt = f"{SYSTEM_PROMPT}\n\nLanguage: {language}\n\n{history_text}User: {message}\nAI:"
            
            response = None
            try:
                # Try primary model
                logging.info(f"Attempting primary model: {PRIMARY_MODEL}")
                response = self._call_gemini_safe(PRIMARY_MODEL, full_prompt)
            except ClientError as e:
                if "429" in str(e) or "RESOURCE_EXHAUSTED" in str(e):
                    logging.warning(f"Primary model {PRIMARY_MODEL} rate limited. Falling back to {FALLBACK_MODEL}")
                    try:
                        # Fallback to secondary model
                        response = self._call_gemini_safe(FALLBACK_MODEL, full_prompt)
                    except ClientError as fe:
                        if "429" in str(fe) or "RESOURCE_EXHAUSTED" in str(fe):
                            return {
                                "response": "The election service is experiencing very high traffic right now. Please try again in 30 seconds. Your participation is important!",
                                "intent": "rate_limit",
                                "suggested_actions": ["Wait 30s", "Check Eligibility"]
                            }
                        raise fe
                else:
                    raise e

            if not response or not response.text:
                raise ValueError("Empty response from AI")
                
            content = response.text
            parsed = _parse_response(content)

            history.append({"human": message, "ai": parsed.get("response", content)})
            return {
                "response": parsed.get("response", ""),
                "intent": parsed.get("intent", "general"),
                "suggested_actions": parsed.get("suggested_actions", [])
            }

        except Exception as e:
            logging.error(f"ConversationAgent Error: {e}")
            return {
                "response": "I'm sorry, I'm currently unable to process your request. Please try again later.",
                "intent": "error",
                "suggested_actions": ["Try again"]
            }

chat_agent = ConversationAgent()
