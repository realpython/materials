from timer import Timer
from reader import feed


def main():
    """Print the latest tutorial from Real Python"""
    with Timer():
        tutorial = feed.get_article(0)

    print(tutorial)


if __name__ == "__main__":
    main()
