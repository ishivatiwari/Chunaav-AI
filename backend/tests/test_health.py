def test_health_check(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"
    assert "version" in response.json()

def test_404_fallback(client):
    response = client.get("/non-existent-path")
    # Should return 404 or index.html if static dir exists
    # In test environment, static dir might not exist, so it returns 404
    assert response.status_code in [200, 404]
