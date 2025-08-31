import requests

def test_validate_length():
    response = requests.get("https://jsonplaceholder.typicode.com/posts")
    data= response.json()
    
    print(len(data))
    assert len(data) == 100
    
























# import requests

# def test_validate_list_length():
#     response = requests.get("https://jsonplaceholder.typicode.com/posts")
#     data = response.json()
    
#     assert isinstance(data, list)
#     assert len(data) == 100
    
