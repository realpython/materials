# Code in production
def price_with_discount(product, discount):
    if 0 < discount < 1:
        new_price = int(product["price"] * (1 - discount))
        return new_price
    raise ValueError("discount expects a value between 0 and 1")


if __name__ == "__main__":
    shoes = {"name": "Fancy Shoes", "price": 14900}

    # 25% off -> $111.75
    print(price_with_discount(shoes, 0.25))

    # 200% off: raises a ValueError, even in optimized mode
    print(price_with_discount(shoes, 2.0))
