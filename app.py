import os
import secrets
import string

import psycopg
from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)

def get_random_string(length=16):
    alphabet = string.ascii_letters + string.digits
    return "".join(secrets.choice(alphabet) for _ in range(length))


def get_database_url():
    url = os.getenv("DATABASE_URL") or os.getenv("JDBC_DATABASE_URL")
    if not url:
        raise RuntimeError("Set DATABASE_URL or JDBC_DATABASE_URL to connect to PostgreSQL")
    return url


def create_records_table(cursor):
    cursor.execute(
        "CREATE TABLE IF NOT EXISTS table_timestamp_and_random_string "
        "(tick timestamp, random_string varchar(50))"
    )


@app.get("/")
def index():
    return render_template("index.html")


@app.route("/dbinput", methods=["GET", "POST"])
def dbinput():
    if request.method == "GET":
        return render_template("dbinput.html")

    user_string = request.form.get("random_string", "").strip()
    if not user_string or len(user_string) > 50:
        return render_template(
            "dbinput.html",
            error="Enter a string containing between 1 and 50 characters.",
        ), 400

    with psycopg.connect(get_database_url()) as connection:
        with connection.cursor() as cursor:
            create_records_table(cursor)
            cursor.execute(
                "INSERT INTO table_timestamp_and_random_string "
                "(tick, random_string) VALUES (now(), %s)",
                (user_string,),
            )

    return redirect(url_for("database"))


@app.get("/database")
def database():
    with psycopg.connect(get_database_url()) as connection:
        with connection.cursor() as cursor:
            create_records_table(cursor)
            cursor.execute(
                "INSERT INTO table_timestamp_and_random_string "
                "(tick, random_string) VALUES (now(), %s)",
                (get_random_string(),),
            )
            cursor.execute(
                "SELECT tick, random_string FROM table_timestamp_and_random_string"
            )
            records = [
                f"Read from DB: {row[0]}, Random string: {row[1]}"
                for row in cursor.fetchall()
            ]

    return render_template("database.html", records=records)


@app.errorhandler(500)
def internal_server_error(_error):
    return render_template("error.html", message="An unexpected error occurred."), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "5000")))
