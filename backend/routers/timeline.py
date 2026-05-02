from fastapi import APIRouter
from models.schemas import TimelineResponse

router = APIRouter()

@router.get("/", response_model=TimelineResponse)
async def get_timeline():
    """
    Retrieves the election timeline events.
    """
    # Mock data for demonstration. In production, this would be fetched from a database.
    return {
        "events": [
            {
                "id": 1,
                "title": "Voter Registration Deadline",
                "date": "2026-03-31",
                "description": "Last date to register for the upcoming general elections.",
                "status": "completed"
            },
            {
                "id": 2,
                "title": "Phase 1 Voting Begins",
                "date": "2026-04-15",
                "description": "First phase of the 2026 General Elections starts.",
                "status": "active"
            },
            {
                "id": 3,
                "title": "Final Phase Completion",
                "date": "2026-05-10",
                "description": "Last phase of voting concludes across India.",
                "status": "upcoming"
            },
            {
                "id": 4,
                "title": "Counting & Results",
                "date": "2026-06-04",
                "description": "Declaration of results for the 2026 General Elections.",
                "status": "upcoming"
            }
        ]
    }
