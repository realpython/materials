#!/usr/bin/env python

import logging
import time

import tweepy
from config import create_client

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger()


def get_following_ids(client, me):
    paginator = tweepy.Paginator(
        client.get_users_following, me.id, max_results=1000
    )
    return {user.id for user in paginator.flatten()}


def follow_followers(client, me, following_ids):
    logger.info("Retrieving and following followers")
    paginator = tweepy.Paginator(
        client.get_users_followers, me.id, max_results=1000
    )
    for follower in paginator.flatten():
        if follower.id not in following_ids:
            logger.info(f"Following @{follower.username}")
            client.follow_user(follower.id, user_auth=False)
            following_ids.add(follower.id)


def main():
    client, me = create_client()
    following_ids = get_following_ids(client, me)
    while True:
        follow_followers(client, me, following_ids)
        logger.info("Waiting...")
        time.sleep(60)


if __name__ == "__main__":
    main()
