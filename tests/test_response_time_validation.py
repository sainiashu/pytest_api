import requests
import time

def test_response_time_validation():
    start = time.time()
    response = requests.get("https://jsonplaceholder.typicode.com/posts")
    end = time.time()
    
    assert response.status_code == 200
    
    assert (end - start) < 0.5