from fastapi import APIRouter, HTTPException
from models.schemas import ChatRequest, ChatResponse
from agents.conversation import chat_agent

router = APIRouter()

@router.post("/", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    """
    Handles incoming chat messages and returns AI-generated responses with classified intent.
    """
    try:
        result = await chat_agent.process_message(
            message=request.message,
            language=request.language,
            session_id=request.session_id
        )
        return ChatResponse(**result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
