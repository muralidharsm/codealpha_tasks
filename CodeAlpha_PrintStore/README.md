# Folio Press

CodeAlpha • Full Stack Development • Task 1

An art shop with three original CSS prints. Search the collection, open a print, adjust quantities in the session bag, then sign in to place a simulated order. Orders and their line prices are saved together in a database transaction. Each user sees only their own history. The bag count is the number of distinct prints. This demo does not take payments, reserve inventory or arrange shipping.

## Run locally

Use Python 3.13. Create a virtual environment with `python -m venv .venv` and activate it. From this directory run

```sh
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py seed
python manage.py runserver
```

Open http://127.0.0.1:8000/ and choose Join. Sample content is optional. Run `python manage.py test` for workflow checks.

## Design and limits

Django renders HTML templates, handles password hashing, sessions and CSRF protection, and writes to a local SQLite database through its ORM. CSS adapts the layout for smaller screens. JavaScript enhances the interface. See `core/models.py`, `config/urls.py` and `core/views.py` for the data model, routes and request handlers.

Local demo settings enable debug mode and generate a temporary signing key at startup. Set a stable DJANGO_SECRET_KEY environment variable to keep sessions across restarts. Before hosting, disable debug, configure allowed hosts, HTTPS and secure cookies, serve static assets separately and run Django’s deployment checks. No user database or credentials are included.
