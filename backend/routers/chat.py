from fastapi import APIRouter, Depends
from pydantic import BaseModel
from agents.conversation import chat_agent

router = APIRouter()

class ChatRequest(BaseModel):
    message: str
    language: str = "en"
    session_id: str = "default_session"

class ChatResponse(BaseModel):
    response: str
    intent: str
    suggested_actions: list[str] = []

@router.post("/", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    result = await chat_agent.process_message(
        message=request.message,
        language=request.language,
        session_id=request.session_id
    )
    return result
