import responses
import requests
from src.api_client import fetch_user

@responses.activate
def test_fetch_user_valid():
    base = "https://api.example.com"
    user_id = 1
    url = f"{base}/users/{user_id}"
    responses.add(responses.GET, url,
                  json={"id": 1, "name": "Demo", "active": True},
                  status=200)
    session = requests.Session()
    data = fetch_user(session, base, user_id)
    assert data["id"] == 1
    assert data["name"] == "Demo"
    assert data["active"] is True