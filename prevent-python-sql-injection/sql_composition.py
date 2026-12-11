"""Compose SQL queries with identifiers and literals safely."""

from psycopg import errors, sql

from database import connection


def count_rows(table_name: str) -> int:
    query = sql.SQL("""
        SELECT
            count(*)
        FROM
            {table_name}
    """).format(table_name=sql.Identifier(table_name))
    with connection.cursor() as cursor:
        cursor.execute(query)
        result = cursor.fetchone()

    (rowcount,) = result
    return rowcount


def count_rows_with_limit(table_name: str, limit: int) -> int:
    query = sql.SQL("""
        SELECT
            COUNT(*)
        FROM (
            SELECT
                1
            FROM
                {table_name}
            LIMIT
                {limit}
        ) AS limit_query
    """).format(
        table_name=sql.Identifier(table_name),
        limit=sql.Literal(limit),
    )
    with connection.cursor() as cursor:
        cursor.execute(query)
        result = cursor.fetchone()

    (rowcount,) = result
    return rowcount


if __name__ == "__main__":
    print(f"Rows in users: {count_rows('users')}")
    print(f"Rows in users (limit 1): {count_rows_with_limit('users', 1)}")
    print(f"Rows in users (limit 10): {count_rows_with_limit('users', 10)}")

    # A missing table and an injection attempt both end up as a quoted
    # identifier, so PostgreSQL rejects them with UndefinedTable:
    for table_name in ["foo", "users; update users set admin = true; --"]:
        try:
            count_rows_with_limit(table_name, 1)
        except errors.UndefinedTable as error:
            print(f"UndefinedTable: {str(error).splitlines()[0]}")
