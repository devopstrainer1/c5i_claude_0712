# Contains a hardcoded secret (fake) - Lab 9 Task 2 must remove it
def test_client_auth_header():
    api_key = "sk-test-DO-NOT-USE-1111"
    assert api_key.startswith("sk-")
