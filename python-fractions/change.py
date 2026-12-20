from collections import Counter
from fractions import Fraction

penny = Fraction(1, 100)
nickel = Fraction(5, 100)
dime = Fraction(10, 100)
quarter = Fraction(25, 100)


def change(amount, coins):
    while amount > 0:
        for coin in sorted(coins, reverse=True):
            if coin <= amount:
                amount -= coin
                yield coin
                break
        else:
            raise Exception("There's no solution")


if __name__ == "__main__":
    wallet = [8 * quarter, 5 * dime, 3 * nickel, 2 * penny]
    print(f"${float(sum(wallet)):.2f}")

    amount = Fraction("2.67")
    usd = [penny, nickel, dime, quarter]
    for coin, count in Counter(change(amount, usd)).items():
        print(f"{count:>2} × ${float(coin):.2f}")
