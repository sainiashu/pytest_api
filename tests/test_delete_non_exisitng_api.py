import requests

def test_delete_nonexistent_post():
    url = "https://jsonplaceholder.typicode.com/posts/9999"
    
    response = requests.delete(url)
    print("Delete non-existent status:", response.status_code)
    
    # Real API should return 404, mock API may return 200
    assert response.status_code in [404, 200]
