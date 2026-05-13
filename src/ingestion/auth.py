import webbrowser
import uuid
import urllib.parse
from flask import Flask, request, redirect
from dotenv import load_dotenv
import os
import requests

# Load environment variables from .env file into os.getenv()
load_dotenv()

app = Flask(__name__)

# Load credentials from .env - never hardcode these
client_id = os.getenv('CLIENT_ID')
client_secret = os.getenv('CLIENT_SECRET')
redirect_uri = "https://obscure-broccoli-v67qp4jjqp492pwgq-8888.app.github.dev/callback"
scope = "user-library-read user-read-recently-played user-top-read"


@app.route('/')
def login():
    # Generate a random state value to protect against CSRF attacks
    # This should ideally be verified in the callback (TO DO)
    state = str(uuid.uuid4())

    params = {
        "client_id": client_id,
        "response_type": "code",
        "redirect_uri": redirect_uri,
        "scope": scope,
        "state": state
    }

    # Build the Spotify authorisation URL and redirect the user to it
    auth_url = "https://accounts.spotify.com/authorize?" + urllib.parse.urlencode(params)
    return redirect(auth_url)


@app.route('/callback')
def callback():
    # Spotify redirects here after the user grants/denies access
    # The authorisation code is exchanged for an access token
    code = request.args.get("code")
    state = request.args.get("state")  # TO DO: verify this matches what was sent in login()

    token_data = get_token(code)

    access_token = token_data['access_token']
    refresh_token = token_data['refresh_token']

    # Persist tokens to .env so they survive script restarts
    write_env(access_token, refresh_token)

    return "Auth successful"


def get_token(code):
    """Exchange the authorisation code for an access token and refresh token."""
    params = {
        "grant_type": "authorization_code",
        "code": code,
        "redirect_uri": redirect_uri,
        "client_id": client_id,
        "client_secret": client_secret
    }

    try:
        response = requests.post("https://accounts.spotify.com/api/token", data=params)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.HTTPError as e:
        # Spotify returned a 4xx/5xx - e.g. invalid code or credentials
        exit(f"Token exchange failed: {e}")
    except requests.exceptions.RequestException as e:
        # Network level failure - e.g. no internet connection
        exit(f"Network error during token exchange: {e}")


def read_env():
    """Read .env file and return contents as a dictionary."""
    env_vars = {}

    try:
        with open(".env", "r") as f:
            for k in f.readlines():
                try:
                    k = k.strip()
                    parts = k.split('=', 1)
                    env_vars[parts[0]] = parts[1]
                except IndexError:
                    # Skip blank lines
                    continue
    except FileNotFoundError:
        # Fine - file will be created on first write
        pass
    except (PermissionError, OSError) as e:
        print(e)
        exit(1)

    return env_vars


def write_env(access_token, refresh_token):
    """Update ACCESS_TOKEN and REFRESH_TOKEN in .env, preserving other values."""
    env_vars = read_env()
    env_vars['ACCESS_TOKEN'] = access_token
    env_vars['REFRESH_TOKEN'] = refresh_token

    try:
        with open(".env", "w") as f:
            for d in env_vars:
                f.write(f"{d}={env_vars[d]}\n")
    except (PermissionError, OSError) as e:
        print(e)
        exit(1)

    return True


def refresh_access_token():
    """Use the refresh token to get a new access token without re-authenticating."""
    env_vars = read_env()

    refresh_token = env_vars.get('REFRESH_TOKEN')

    # Can't refresh without a token - user needs to re-authenticate via browser
    if refresh_token is None:
        exit("No refresh token found in .env - re-authenticate via the login flow")

    params = {
        "grant_type": "refresh_token",
        "refresh_token": refresh_token,
        "client_id": client_id,
        "client_secret": client_secret
    }

    try:
        response = requests.post("https://accounts.spotify.com/api/token", data=params)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.HTTPError as e:
        # Token likely expired or revoked - user needs to re-authenticate
        exit(f"Token refresh failed: {e}")
    except requests.exceptions.RequestException as e:
        exit(f"Network error during token refresh: {e}")


if __name__ == "__main__":
    # Note: webbrowser.open won't work in Codespaces - open the forwarded URL manually
    app.run(port=8888)
