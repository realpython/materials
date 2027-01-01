import sqlite3


def order_totals(connection, order_ids):
    """Return the total for each of the given order IDs."""
    totals = []
    for order_id in order_ids:
        cursor = connection.execute(
            "SELECT total FROM orders WHERE id = ?", (order_id,)
        )
        totals.append(cursor.fetchone()[0])
    return totals


if __name__ == "__main__":
    connection = sqlite3.connect(":memory:")
    connection.execute("CREATE TABLE orders (id INTEGER, total INTEGER)")
    connection.executemany(
        "INSERT INTO orders VALUES (?, ?)", [(1, 25), (2, 40), (3, 15)]
    )
    # Print every query to see that the loop runs one per order
    connection.set_trace_callback(print)
    print(order_totals(connection, [1, 2, 3]))
    connection.close()
