"""Show how string interpolation opens the door to SQL injection.

The query in this module is deliberately unsafe. Don't use it in a real
application. See query_parameters.py for the safe version.
"""

from database import connection


# BAD EXAMPLE. DON'T DO THIS!
def is_admin(username: str) -> bool:
    query = """
        SELECT
            admin
        FROM
            users
        WHERE
            username = '%s'
    """
    with connection.cursor() as cursor:
        cursor.execute(query % username)
        result = cursor.fetchone()

    if result is None:
        # User does not exist
        return False

    (admin,) = result
    return admin


if __name__ == "__main__":
    for username in ["haki", "ran", "foo"]:
        print(f"{username!r}: {is_admin(username)}")

    # The intruder's input makes the function return True for nobody:
    payload = "' union select true; --"
    print(f"{payload!r}: {is_admin(payload)}")
    print("select admin from users where username = '%s'" % payload)

    # A second payload changes the data in the database:
    payload = "'; update users set admin = true where username = 'haki'; --"
    print(f"'haki' before the attack: {is_admin('haki')}")
    print(f"{payload!r}: {is_admin(payload)}")
    print(f"'haki' after the attack: {is_admin('haki')}")

    # Restore haki to the original state:
    cleanup = "UPDATE users SET admin = false WHERE username = 'haki'"
    with connection.cursor() as cursor:
        cursor.execute(cleanup)
    print(f"'haki' after the cleanup: {is_admin('haki')}")
