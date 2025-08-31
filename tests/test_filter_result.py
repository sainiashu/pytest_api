import requests

def test_filter_result():
    response= requests.get("https://jsonplaceholder.typicode.com/posts?userId=1")
    assert response.status_code == 200
    
    data = response.json()
    print("Number of post by user  :", len(data))
    
    for item in data:
        assert item['userId'] == 1
        