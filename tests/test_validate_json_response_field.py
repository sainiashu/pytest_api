import requests

def test_validate_response():
    response = requests.get("https://jsonplaceholder.typicode.com/posts/1")
    data = response.json()
    
    for key in ["id","title", "body"]:
        assert key in data
