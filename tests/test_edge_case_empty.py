import requests

def test_edge_case_empty():
    response = requests.get("https://jsonplaceholder.typicode.com/posts?userId=9999")
    assert response.status_code == 200
     
    data = response.json()
    print("Response data: ", data)
    
    assert data == []