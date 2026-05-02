import pytest
from unittest.mock import MagicMock, patch
from agents.conversation import ConversationAgent, _parse_response

def test_parse_response_valid_json():
    raw = '{"response": "Hello", "intent": "general", "suggested_actions": ["A"]}'
    parsed = _parse_response(raw)
    assert parsed["response"] == "Hello"
    assert parsed["intent"] == "general"
    assert parsed["suggested_actions"] == ["A"]

def test_parse_response_markdown_fences():
    raw = '```json\n{"response": "Hello", "intent": "general", "suggested_actions": ["A"]}\n```'
    parsed = _parse_response(raw)
    assert parsed["response"] == "Hello"

def test_parse_response_invalid_json_fallback():
    raw = "Just some text"
    parsed = _parse_response(raw)
    assert parsed["response"] == "Just some text"
    assert parsed["intent"] == "general"

@pytest.mark.asyncio
async def test_process_message_no_client():
    agent = ConversationAgent()
    agent.client = None
    result = await agent.process_message("Hi", "en", "session_1")
    assert result["intent"] == "error"
    assert "unavailable" in result["response"]

@patch("agents.conversation.genai.Client")
@pytest.mark.asyncio
async def test_process_message_success(mock_client_class):
    mock_client = MagicMock()
    mock_client_class.return_value = mock_client
    
    # Mock response
    mock_response = MagicMock()
    mock_response.text = '{"response": "I am Chunaav AI", "intent": "general", "suggested_actions": []}'
    mock_client.models.generate_content.return_value = mock_response
    
    agent = ConversationAgent()
    agent.client = mock_client
    
    result = await agent.process_message("Who are you?", "en", "session_1")
    assert result["response"] == "I am Chunaav AI"
    assert result["intent"] == "general"
