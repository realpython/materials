from getpass import getpass

from mysql.connector import Error, connect


def print_rows(connection, query):
    with connection.cursor() as cursor:
        cursor.execute(query)
        for row in cursor.fetchall():
            print(row)
    print()


try:
    with connect(
        host="localhost",
        user=input("Enter username: "),
        password=getpass("Enter password: "),
        database="online_movie_rating",
    ) as connection:
        # Reading records using the SELECT statement
        print_rows(connection, "SELECT * FROM movies LIMIT 5")
        print_rows(
            connection, "SELECT title, release_year FROM movies LIMIT 5"
        )

        # Filtering results using the WHERE clause
        print_rows(
            connection,
            """
            SELECT title, collection_in_mil
            FROM movies
            WHERE collection_in_mil > 300
            ORDER BY collection_in_mil DESC
            """,
        )
        print_rows(
            connection,
            """
            SELECT CONCAT(title, " (", release_year, ")"),
                  collection_in_mil
            FROM movies
            ORDER BY collection_in_mil DESC
            LIMIT 5
            """,
        )

        # Fetching a limited number of rows with .fetchmany()
        select_movies_query = """
        SELECT CONCAT(title, " (", release_year, ")"),
              collection_in_mil
        FROM movies
        ORDER BY collection_in_mil DESC
        """
        with connection.cursor() as cursor:
            cursor.execute(select_movies_query)
            for movie in cursor.fetchmany(size=5):
                print(movie)
            cursor.fetchall()
except Error as e:
    print(e)
