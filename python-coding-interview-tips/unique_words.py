import random

all_words = "all the words in the world".split()


def get_random_word():
    return random.choice(all_words)


def get_unique_words_bad():
    """Store values in a list, then convert the list into a set."""
    words = []
    for _ in range(1000):
        words.append(get_random_word())
    return set(words)


def get_unique_words_worse():
    """Check every new word against the whole list: O(N²)."""
    words = []
    for _ in range(1000):
        word = get_random_word()
        if word not in words:
            words.append(word)
    return words


def get_unique_words_good():
    """Use a set from the start: O(N)."""
    words = set()
    for _ in range(1000):
        words.add(get_random_word())
    return words


# The order of the words may differ from run to run.
print(get_unique_words_bad())
print(get_unique_words_worse())
print(get_unique_words_good())
