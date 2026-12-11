#!/usr/bin/env python

import logging
import time

from config import create_client

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger()


def check_mentions(client, me, keywords, since_id):
    logger.info("Retrieving mentions")
    response = client.get_users_mentions(
        me.id,
        since_id=since_id,
        tweet_fields=["author_id", "in_reply_to_user_id"],
    )
    new_since_id = since_id
    for mention in response.data or []:
        new_since_id = max(mention.id, new_since_id)
        if mention.in_reply_to_user_id is not None:
            continue
        if any(keyword in mention.text.lower() for keyword in keywords):
            logger.info(f"Answering post {mention.id}")
            client.follow_user(mention.author_id, user_auth=False)
            client.create_tweet(
                text="Please reach us via DM",
                in_reply_to_tweet_id=mention.id,
                user_auth=False,
            )
    return new_since_id


def main():
    client, me = create_client()
    since_id = 1
    while True:
        since_id = check_mentions(client, me, ["help", "support"], since_id)
        logger.info("Waiting...")
        time.sleep(60)


if __name__ == "__main__":
    main()
