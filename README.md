# onboarding-test

A small demo project used to test an internal codebase onboarding agent.
It simulates a basic login flow. It contains no real data or secrets.

## Files

- `app.py` - entry point. Reads a login request and returns a success or error message.
- `auth.py` - login logic. Stores demo users, hashes passwords, and checks credentials.

## How to run

1. Install Python 3.10 or newer.
2. Run `python app.py`.
3. The sample request logs in the demo user `alice`.

## How it works

1. `app.py` receives a request with a username and password.
2. It calls `login()` in `auth.py`.
3. `auth.py` checks the password format, looks up the user, and compares password hashes.

## Known issues

- Login fails on an empty password (issue #1).
- This README is incomplete (issue #2).

## Owner

Maintained by afnanp901-beep.
