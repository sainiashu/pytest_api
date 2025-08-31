import requests
from typing import Any, Dict, Optional

def fetch_user(session: Optional[requests.Session], base_url: str, user_id: int) -> Dict[str, Any]:
    session = session or requests.Session
    url = f"{base_url.rstrip('/')}/users/{user_id}"
    # url = f"{base_url.rstrip('/')}/users/{user_id}"
    resp = session.get(url)
    resp.raise_for_status()
    data= resp.json()
    
    if 'id' not in data or not isinstance(data['id'],int):
        raise TypeError("Field 'id' missing or not int")
     if 'name' not in data or not isinstance(data['name'], str):
        raise TypeError("Field 'name' missing or not str")
    if 'active' not in data or not isinstance(data['active'], bool):
        raise TypeError("Field 'active' missing or not bool")
    return data