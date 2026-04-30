import os
import json
import re
import logging
from google import genai
from dotenv import load_dotenv
from aiocache import cached, Cache

load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY", "")

# In-memory per-session conversation history
session_histories: dict[str, list[dict]] = {}

SYSTEM_PROMPT = """You are Chunaav AI, an intelligent, helpful, and friendly election assistant for Indian citizens.
Your role is to guide users through the Indian election process: checking eligibility, registering to vote, preparing required documents, and understanding how to cast their vote.

Always be polite, encouraging, accurate, and clear. Keep responses concise but thorough.

Language rule:
- If the user's selected language is "hi" (Hindi), respond entirely in Hindi using Devanagari script.
- Otherwise, respond in English.

Intent classification — pick ONE of these intents that best matches the user's message:
- "eligibility": age (18+), citizenship, residency requirements to vote
- "registration": how to register, Form 6, NVSP portal, Voter Helpline 1950
- "documents": what ID proofs are accepted at the polling booth (Voter ID, Aadhaar, PAN, etc.)
- "timeline": election dates, registration deadlines, result dates
- "voting_process": how to cast a vote (EVM, VVPAT, polling booth procedure)
- "general": greetings, off-topic, unclear queries

Suggested actions — provide exactly 2-3 short follow-up questions or clickable actions.

Key facts to use:
- Eligibility: Indian citizen, 18+ years, resident of constituency
- Registration: Form 6 on NVSP portal (voters.eci.gov.in), helpline 1950
- Documents at booth: Voter ID (EPIC), or any of: Aadhaar, PAN, Passport, Driving License, Job card, Bank passbook
- EVM use: Press button next to candidate name → beep confirms + VVPAT slip shown for 7 seconds

IMPORTANT: Return ONLY valid JSON with no markdown fences. Use this exact structure:
{
    "response": "Your full response here.",
    "intent": "one_of_the_intents_above",
    "suggested_actions": ["Action 1", "Action 2", "Action 3"]
}
"""


def _parse_response(raw: str) -> dict:
    """Robustly parse JSON from LLM output."""
    # Strip markdown code fences if present
    text = re.sub(r"^```(?:json)?\s*", "", raw.strip())
    text = re.sub(r"\s*```$", "", text)

    # Try direct JSON parse
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        pass

    # Fallback: extract first JSON object via regex
    match = re.search(r"\{[\s\S]*\}", text)
    if match:
        try:
            return json.loads(match.group())
        except json.JSONDecodeError:
            pass

    # Last resort: return raw text as response
    return {
        "response": raw.strip(),
        "intent": "general",
        "suggested_actions": ["Check Eligibility", "How to Register", "Documents Required"]
    }


class ConversationAgent:
    def __init__(self):
        if not GOOGLE_API_KEY:
            logging.warning("API key missing")
            self.client = None
        else:
            # Using the modern google-genai client with explicit v1 API version
            self.client = genai.Client(api_key=GOOGLE_API_KEY, http_options={'api_version': 'v1'})
            logging.info("ConversationAgent initialized with google-genai client (v1)")
            # Diagnostic: List available models
            try:
                logging.info("Listing available models:")
                # for m in self.client.models.list():
                #     logging.info(f"- {m.name}")
            except Exception as e:
                logging.error(f"Error listing models: {e}")

    @cached(ttl=600, cache=Cache.MEMORY, key_builder=lambda f, self, message, language, session_id: f"chat:{language}:{message}")
    async def process_message(self, message: str, language: str, session_id: str) -> dict:
        if not self.client:
            return {
                "response": "API key not configured. Please set GOOGLE_API_KEY in the backend .env file.",
                "intent": "error",
                "suggested_actions": []
            }

        if session_id not in session_histories:
            session_histories[session_id] = []

        history = session_histories[session_id]

        try:
            # Construct the full prompt including history and system prompt
            history_text = ""
            for turn in history[-8:]:
                history_text += f"User: {turn['human']}\nAI: {turn['ai']}\n"
            
            full_prompt = f"{SYSTEM_PROMPT}\n\nSelected Language: {language}\n\n{history_text}User: {message}\nAI:"
            
            # Direct SDK Call
            response = self.client.models.generate_content(
                model="gemini-2.0-flash",
                contents=full_prompt
            )
            content = response.text
            parsed = _parse_response(content)

            # Persist to history (only if not cached, but cached handles result return)
            # Note: history update might be skipped on cache hit, which is usually fine for FAQ
            history.append({
                "human": message,
                "ai": parsed.get("response", content)
            })

            return {
                "response": parsed.get("response", ""),
                "intent": parsed.get("intent", "general"),
                "suggested_actions": parsed.get("suggested_actions", [])
            }

        except Exception as e:
            logging.error(f"ConversationAgent Error: {e}")
            return {
                "response": "I'm sorry, I encountered an error. Please try again in a moment.",
                "intent": "error",
                "suggested_actions": ["Check Eligibility", "How to Register"]
            }


chat_agent = ConversationAgent()
