import os
from getpass import getpass

import psycopg
from psycopg.rows import dict_row
from flask import Flask, jsonify, send_from_directory

app = Flask(
    __name__,
    static_folder="../frontend",
    static_url_path=""
)

database_url = os.environ.get("DATABASE_URL")
db_password = None


def get_connection():
    if database_url:
        return psycopg.connect(
            database_url,
            row_factory=dict_row
        )

    return psycopg.connect(
        host="localhost",
        port=5432,
        dbname="portfolio_db",
        user="postgres",
        password=db_password,
        row_factory=dict_row
    )


@app.route("/")
def home():
    return send_from_directory(
        app.static_folder,
        "index.html"
    )


@app.route("/api/projects")
def get_projects():
    with get_connection() as conn:
        projects = conn.execute(
            "SELECT name, status, description "
            "FROM projects ORDER BY id"
        ).fetchall()

    return jsonify(projects)


if __name__ == "__main__":
    if not database_url:
        db_password = getpass("PostgreSQL password: ")

    app.run()