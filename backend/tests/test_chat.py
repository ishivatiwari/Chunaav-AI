import pytest
from unittest.mock import AsyncMock, patch

@pytest.mark.asyncio
async def test_chat_endpoint(client):
    mock_response = {
        "response": "Hello, I am Chunaav AI.",
        "intent": "general",
        "suggested_actions": ["How to register?"]
    }
    
    with patch("routers.chat.chat_agent.process_message", new_callable=AsyncMock) as mock_process:
        mock_process.return_value = mock_response
        
        response = client.post(
            "/api/chat/",
            json={"message": "hi", "language": "en", "session_id": "test_session"}
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["response"] == "Hello, I am Chunaav AI."
        assert data["intent"] == "general"
        mock_process.assert_called_once()

@pytest.mark.asyncio
async def test_chat_empty_message(client):
    # This test checks if the API handles empty messages if validation is there
    # Currently ChatRequest requires a string, but let's see if it handles empty
    response = client.post(
        "/api/chat/",
        json={"message": "", "language": "en"}
    )
    assert response.status_code == 200 # Based on current implementation
