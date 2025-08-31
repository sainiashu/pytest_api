import requests

def test_invalid_payload_handling():
    pay_load = {"invalid": "data"}
    response = requests.post("https://jsonplaceholder.typicode.com/posts",json=pay_load)
    
    print("Response: " , response.json())
    assert response.status_code == 201