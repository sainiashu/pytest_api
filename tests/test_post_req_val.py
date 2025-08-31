import requests

def test_validate_post():
    payload = {"title": "tester", "body":"content","userId":"1"}
    response = requests.post("https://jsonplaceholder.typicode.com/posts", json=payload)
    
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "tester"    

