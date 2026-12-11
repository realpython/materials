from getpass import getpass

from mysql.connector import Error, connect

top_rated_movies_query = """
SELECT title, AVG(rating) as average_rating
FROM ratings
INNER JOIN movies
    ON movies.id = ratings.movie_id
GROUP BY movie_id
ORDER BY average_rating DESC
LIMIT 5
"""
top_reviewer_query = """
SELECT CONCAT(first_name, " ", last_name), COUNT(*) as num
FROM reviewers
INNER JOIN ratings
    ON reviewers.id = ratings.reviewer_id
GROUP BY reviewer_id
ORDER BY num DESC
LIMIT 1
"""

try:
    with connect(
        host="localhost",
        user=input("Enter username: "),
        password=getpass("Enter password: "),
        database="online_movie_rating",
    ) as connection:
        with connection.cursor() as cursor:
            cursor.execute(top_rated_movies_query)
            for movie in cursor.fetchall():
                print(movie)
        print()
        with connection.cursor() as cursor:
            cursor.execute(top_reviewer_query)
            for reviewer in cursor.fetchall():
                print(reviewer)
except Error as e:
    print(e)
