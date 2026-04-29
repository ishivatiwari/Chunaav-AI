from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

class JourneyState(BaseModel):
    session_id: str
    current_step: int
    completed_steps: list[int]
    is_first_time_voter: bool

# In-memory store for demo purposes. In production, use Redis or a DB.
journey_store = {}

@router.get("/{session_id}", response_model=JourneyState)
async def get_journey(session_id: str):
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
    journey_store[session_id] = state
    return state
