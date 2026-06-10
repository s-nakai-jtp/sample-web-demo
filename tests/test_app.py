from app import app

def test_index():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert "Sample Web Demo" in response.data.decode()

def test_health():
    client = app.test_client()
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}

def test_add_todo():
    client = app.test_client()
    response = client.post("/add", data={"title": "テスト"}, follow_redirects=True)
    assert response.status_code == 200
    assert "テスト" in response.data.decode()