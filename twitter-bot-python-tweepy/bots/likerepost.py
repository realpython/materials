#!/usr/bin/env python

import logging
import time

from config import create_client

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger()


def like_and_repost(client, me, query, since_id):
    logger.info("Searching for new posts")
    response = client.search_recent_tweets(
        query, since_id=since_id, max_results=10
    )
    new_since_id = since_id
    for post in response.data or []:
        logger.info(f"Processing post id {post.id}")
        new_since_id = max(post.id, new_since_id or 0)
        try:
            client.like(post.id, user_auth=False)
            client.retweet(post.id, user_auth=False)
        except Exception:
            logger.error("Error on like and repost", exc_info=True)
    return new_since_id


def main(keywords):
    client, me = create_client()
    query = (
        f"({' OR '.join(keywords)}) lang:en"
        f" -is:reply -is:retweet -from:{me.username}"
    )
    since_id = None
    while True:
        since_id = like_and_repost(client, me, query, since_id)
        logger.info("Waiting...")
        time.sleep(60)


if __name__ == "__main__":
    main(["Python", "Tweepy"])
