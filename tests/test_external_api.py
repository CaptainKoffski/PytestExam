import requests

def test_get_user_from_api():
    resp = requests.get("https://example.com/api/users/1", timeout=1)
    assert resp.status_code == 200
    assert resp.json()["id"] == 1