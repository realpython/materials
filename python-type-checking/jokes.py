# jokes.py

import pyjokes


def tell_joke(category: str) -> str:
    return pyjokes.get_joke(category=category)


print(tell_joke("neutral"))
