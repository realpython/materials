from random import shuffle

import nltk
from nltk.sentiment import SentimentIntensityAnalyzer

sia = SentimentIntensityAnalyzer()
print(sia.polarity_scores("Wow, NLTK is really powerful!"))

tweets = [
    t.replace("://", "//") for t in nltk.corpus.twitter_samples.strings()
]


def is_positive(tweet: str) -> bool:
    """True if tweet has positive compound sentiment, False otherwise."""
    return sia.polarity_scores(tweet)["compound"] > 0


shuffle(tweets)
for tweet in tweets[:10]:
    print(">", is_positive(tweet), tweet)
