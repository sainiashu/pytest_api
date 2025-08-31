import requests

def test_patch_req():
    url = "https://jsonplaceholder.typicode.com/posts/1"
    updated_pay_load = {"title": "Manager"}
    
    response = requests.patch(url, json=updated_pay_load)
    assert response.status_code == 200
    
    data = response.json()
    print("Updated Response: ", data)
    
    assert data["title"] == "Manager"