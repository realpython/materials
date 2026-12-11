"""Prevent SQL injection with query parameters."""

from psycopg import ClientCursor

from database import connection


def is_admin(username: str) -> bool:
    query = """
        SELECT
            admin
        FROM
            users
        WHERE
            username = %(username)s
    """
    with connection.cursor() as cursor:
        cursor.execute(query, {"username": username})
        result = cursor.fetchone()

    if result is None:
        # User does not exist
        return False

    (admin,) = result
    return admin


if __name__ == "__main__":
    for username in ["haki", "ran", "foo", "' union select true; --"]:
        print(f"{username!r}: {is_admin(username)}")

    # Show what the query looks like with client-side binding:
    with ClientCursor(connection) as cursor:
        print(
            cursor.mogrify(
                "SELECT admin FROM users WHERE username = %(username)s",
                {"username": "' union select true; --"},
            )
        )
