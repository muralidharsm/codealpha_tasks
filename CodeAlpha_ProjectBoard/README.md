# Relay

CodeAlpha • Full Stack Development • Task 3

A collaborative project board. Register two accounts in separate browser profiles. Create a project with one account, then add the other by exact username. Only the owner adds members. Members can assign and reassign cards, move them through Planned, In progress and Done, and discuss each card. My tasks filters the board locally. Refresh to see teammates’ changes. No WebSocket service is required.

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
