from types import SimpleNamespace


def process(data):
    return [row for row in data if row.is_active]


if __name__ == "__main__":
    rows = [
        SimpleNamespace(name="alice", is_active=True),
        SimpleNamespace(name="bob", is_active=False),
    ]
    print(process(rows))
