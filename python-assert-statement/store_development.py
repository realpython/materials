# Code under development
def price_with_discount(product, discount):
    assert 0 < discount < 1, "discount expects a value between 0 and 1"
    new_price = int(product["price"] * (1 - discount))
    return new_price


if __name__ == "__main__":
    shoes = {"name": "Fancy Shoes", "price": 14900}

    # 25% off -> $111.75
    print(price_with_discount(shoes, 0.25))

    # 200% off: fails in normal mode and returns a negative price in
    # optimized mode
    print(price_with_discount(shoes, 2.0))
