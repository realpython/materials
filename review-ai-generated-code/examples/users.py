import sqlite3


def find_user(cursor, username):
    cursor.execute(f"SELECT * FROM users WHERE name = '{username}'")
    return cursor.fetchone()


if __name__ == "__main__":
    connection = sqlite3.connect(":memory:")
    cursor = connection.cursor()
    cursor.execute("CREATE TABLE users (id INTEGER, name TEXT)")
    cursor.executemany(
        "INSERT INTO users VALUES (?, ?)", [(1, "alice"), (2, "bob")]
    )
    print(find_user(cursor, "bob"))
    # The injected condition matches every row, so you get the first user
    print(find_user(cursor, "' OR '1'='1"))
    connection.close()
