def test_journey_get(client):
    response = client.get("/api/journey/test_session")
    assert response.status_code == 200
    assert response.json()["session_id"] == "test_session"

def test_timeline_events(client):
    response = client.get("/api/timeline/")
    assert response.status_code == 200
    assert "events" in response.json()
    assert isinstance(response.json()["events"], list)
