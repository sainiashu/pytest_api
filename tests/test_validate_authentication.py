import requests


def test_validate_auth():
    
    url = "https://httpbin.org/basic-auth/user/pass"
    
    # Call API without authentication 
    no_auth = requests.get(url)
    print("Unauthorized status: ", no_auth.status_code)
    assert no_auth.status_code == 401
    
    # Call API with valid auth
    auth_response = requests.get(url, auth=("user", "pass"))
    print("Authorized response: ", auth_response.json())
    assert auth_response.status_code == 200
    assert auth_response.json()["authenticated"] is True