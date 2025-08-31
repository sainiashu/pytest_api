import requests

def test_validate_sorted_order():
    response = requests.get("https://jsonplaceholder.typicode.com/posts")
    assert response.status_code == 200
    
    data = response.json()
    
    ids = [item ["id"] for item in data]
    print("Extracted Sorted Ids: ", ids[:15])
    assert ids == sorted(ids)