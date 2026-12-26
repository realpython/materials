import json
import logging
import os
import time

import tweepy

logger = logging.getLogger()

TOKEN_URL = "https://api.x.com/2/oauth2/token"
TOKEN_FILE = "token.json"
REDIRECT_URI = "http://127.0.0.1:8000/callback"


class OAuth2Client(tweepy.Client):
    def __init__(self, handler, token_file, **kwargs):
        self.handler = handler
        self.token_file = token_file
        with open(token_file, encoding="utf-8") as file:
            self.token = json.load(file)
        super().__init__(bearer_token=self.token["access_token"], **kwargs)

    def refresh_if_needed(self):
        if time.time() < self.token["expires_at"] - 60:
            return
        logger.info("Refreshing the access token")
        self.token = self.handler.refresh_token(
            TOKEN_URL,
            refresh_token=self.token["refresh_token"],
            auth=self.handler.auth,
            client_id=self.handler.client_id,
        )
        self.bearer_token = self.token["access_token"]
        with open(self.token_file, mode="w", encoding="utf-8") as file:
            json.dump(self.token, file, indent=2)

    def request(self, method, route, *args, **kwargs):
        self.refresh_if_needed()
        return super().request(method, route, *args, **kwargs)


def create_client():
    with open(TOKEN_FILE, encoding="utf-8") as file:
        scope = json.load(file)["scope"]
    handler = tweepy.OAuth2UserHandler(
        client_id=os.getenv("CLIENT_ID"),
        client_secret=os.getenv("CLIENT_SECRET"),
        redirect_uri=REDIRECT_URI,
        scope=scope,
    )
    client = OAuth2Client(handler, TOKEN_FILE, wait_on_rate_limit=True)
    try:
        me = client.get_me(user_auth=False).data
    except Exception:
        logger.error("Error creating client", exc_info=True)
        raise
    logger.info(f"Client created for @{me.username}")
    return client, me
