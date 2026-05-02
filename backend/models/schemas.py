from pydantic import BaseModel, Field
from typing import List, Optional

class ChatRequest(BaseModel):
    """Request model for chat endpoint."""
    message: str = Field(..., min_length=1, max_length=500, description="User's input message")
    language: str = Field("en", pattern="^(en|hi)$", description="Preferred language code (en or hi)")
    session_id: str = Field("default_session", description="Session identifier for conversation tracking")

class ChatResponse(BaseModel):
    """Response model for chat endpoint."""
    response: str = Field(..., description="AI generated response text")
    intent: str = Field(..., description="Classified user intent")
    suggested_actions: List[str] = Field(default_factory=list, description="Follow-up suggested actions")

class JourneyState(BaseModel):
    """Represents the user's progress in the voting journey."""
    session_id: str = Field(..., description="Unique session identifier")
    current_step: int = Field(0, ge=0, le=5, description="Current active step in the journey")
    completed_steps: List[int] = Field(default_factory=list, description="List of completed step indices")
    is_first_time_voter: bool = Field(True, description="Whether the user is a first-time voter")

class TimelineEvent(BaseModel):
    """Represents a single event in the election timeline."""
    id: int
    title: str
    date: str
    description: str
    status: str = Field("upcoming", pattern="^(upcoming|completed|active)$")

class TimelineResponse(BaseModel):
    """Response model for the timeline endpoint."""
    events: List[TimelineEvent]

class UserProfile(BaseModel):
    """Represents an authenticated user profile."""
    name: str
    email: str
    picture: Optional[str] = None
