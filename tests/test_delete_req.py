import requests

def test_del_req():
    url = "https://jsonplaceholder.typicode.com/posts/1"
    
    response = requests.delete(url)
    # In real API response code could be 204
    assert response.status_code == 200
    print("Delete Record: ",response.status_code )
    
    get_response  = requests.get("https://jsonplaceholder.typicode.com/posts/1")
    
    # In real API response should be 404
    assert get_response.status_code ==200
    
    print ("Get Respone after deletion", get_response.status_code)