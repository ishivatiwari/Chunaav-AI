from fastapi import APIRouter

router = APIRouter()

@router.get("/")
async def get_timeline():
    # Mock data for demonstration. In reality, fetch from DB or external API.
    return {
        "events": [
            {
                "id": 1,
                "title": "Phase 1 Voting Begins",
                "date": "2026-04-15",
                "description": "First phase of the 2026 General Elections starts.",
                "status": "upcoming"
            },
            {
                "id": 2,
                "title": "Final Phase Completion",
                "date": "2026-05-10",
                "description": "Last phase of voting concludes across India.",
                "status": "upcoming"
            },
            {
                "id": 3,
                "title": "Counting & Results",
                "date": "2026-06-04",
                "description": "Declaration of results for the 2026 General Elections.",
                "status": "upcoming"
            }
        ]
    }
