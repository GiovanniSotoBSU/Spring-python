# Python: Getting Started

A small Flask app that can be deployed to Heroku. It serves a home page and a
`/database` page that displays records stored in PostgreSQL.
Use `/dbinput` to submit an additional string; it is saved with the current
timestamp and shown with the other records on `/database`.

## Run locally

1. Create and activate a virtual environment.
2. Install dependencies with `pip install -r requirements.txt`.
3. Set `DATABASE_URL` to a PostgreSQL connection URL. The app also accepts
   `JDBC_DATABASE_URL` for compatibility with the original Java app.
4. Start the server with `python app.py` and open `http://localhost:5000`.

The `/database` route creates the `table_timestamp_and_random_string` table if
needed and displays all stored records. Refreshing this page does not add a
record; new records are created only when a string is submitted at `/dbinput`.

## Deploy to Heroku

Provision the Heroku Postgres add-on and deploy the app. Heroku supplies
`DATABASE_URL`, and the `Procfile` starts the app with Gunicorn.
