from fastapi import APIRouter, HTTPException
from models.schemas import JourneyState
from typing import Dict

router = APIRouter()

# In-memory store for demo purposes. In production, use Redis or Cloud Firestore.
journey_store: Dict[str, JourneyState] = {}

@router.get("/{session_id}", response_model=JourneyState)
async def get_journey(session_id: str):
    """
    Retrieves the current voting journey state for a session.
    """
    if session_id not in journey_store:
        journey_store[session_id] = JourneyState(
            session_id=session_id,
            current_step=0,
            completed_steps=[],
            is_first_time_voter=True
        )
    return journey_store[session_id]

@router.post("/{session_id}", response_model=JourneyState)
async def update_journey(session_id: str, state: JourneyState):
    """
    Updates the voting journey state for a session.
    """
    if state.session_id != session_id:
        raise HTTPException(status_code=400, detail="Session ID mismatch")
    journey_store[session_id] = state
    return state
