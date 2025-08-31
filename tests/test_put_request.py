import requests

def test_put_request():
    payload= {"title":"Demo", "id":1,"body": "updated", "userId": 1}
    response = requests.put("https://jsonplaceholder.typicode.com/posts/1", json=payload)
    
    assert response.status_code == 200
    
    data = response.json()
    
    assert data["body"] == "updated "