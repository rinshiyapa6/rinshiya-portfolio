import psycopg
from getpass import getpass

password = getpass("PostgreSQL password: ")

with psycopg.connect(
    host="localhost",
    port=5432,
    dbname="portfolio_db",
    user="postgres",
    password=password
) as conn:
    rows = conn.execute(
        "SELECT name, status FROM projects"
    ).fetchall()

    print("Database connected successfully!")

    for name, status in rows:
        print(name, "-", status)