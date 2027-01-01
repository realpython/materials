"""Connect to the tutorial's PostgreSQL database.

Edit the connection arguments if your server needs different settings,
for example a password.
"""

import psycopg

connection = psycopg.connect(
    host="localhost",
    dbname="psycopgtest",
    user="postgres",
    autocommit=True,
)
