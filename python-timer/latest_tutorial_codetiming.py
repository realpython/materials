from codetiming import Timer
from reader import feed


@Timer()
def main():
    """Print the latest tutorial from Real Python"""
    tutorial = feed.get_article(0)
    print(tutorial)


if __name__ == "__main__":
    main()
