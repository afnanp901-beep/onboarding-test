from auth import login


def handle_login_request(request):
    """Read username and password from a request dict and try to log in."""
    username = request.get("username", "")
    password = request.get("password", "")
    if login(username, password):
        return {"status": "ok", "message": f"Welcome, {username}"}
    return {"status": "error", "message": "Invalid username or password"}


def main():
    sample = {"username": "alice", "password": "demo-pass-1"}
    print(handle_login_request(sample))


if __name__ == "__main__":
    main()
