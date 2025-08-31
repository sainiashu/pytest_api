import requests

def test_schema_validation():
    response = requests.get("https://jsonplaceholder.typicode.com/posts/1")
    response.status_code == 200
    
    data = response.json()
    
    print("Response data: ", data)
    
    expected_keys = {"userId", "id", "title","body"}
    assert set(data.keys()) == expected_keys