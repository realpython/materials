import random


def sum_ingredients(ingredient_counts):
    match ingredient_counts:
        case []:
            return 0
        case [first, *rest]:
            return first + sum_ingredients(rest)
        case _:
            raise ValueError("Can only sum lists.")


print(sum_ingredients([1, 2, 3]))

type CardDeck = list[tuple[str, int]]


def shuffle(deck: CardDeck) -> CardDeck:
    return random.sample(deck, k=len(deck))


print(shuffle([("hearts", 1), ("spades", 2), ("clubs", 3)]))
