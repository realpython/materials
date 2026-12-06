import json
import os

import tweepy

os.environ["OAUTHLIB_INSECURE_TRANSPORT"] = "1"

CLIENT_ID = "WVhnd3dGV0c4MjNXbW4ySEo0bmR0OjE6Y2k"
CLIENT_SECRET = "Q0n9FbU3mLRtXAkPE2vV5Gh8Zc1yJdS7wNoHaIeKp4Tq6B0f_x"
REDIRECT_URI = "http://127.0.0.1:8000/callback"
SCOPES = [
    "tweet.read",
    "tweet.write",
    "users.read",
    "follows.read",
    "follows.write",
    "like.write",
    "offline.access",
]

handler = tweepy.OAuth2UserHandler(
    client_id=CLIENT_ID,
    client_secret=CLIENT_SECRET,
    redirect_uri=REDIRECT_URI,
    scope=SCOPES,
)

print("Open this URL in your browser and authorize the app:")
print(handler.get_authorization_url())
response_url = input("Paste the URL you were redirected to: ")

token = handler.fetch_token(response_url)
with open("token.json", mode="w", encoding="utf-8") as file:
    json.dump(token, file, indent=2)

client = tweepy.Client(bearer_token=token["access_token"])
me = client.get_me(user_auth=False).data
print(f"Authentication OK for @{me.username}")
