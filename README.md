# Little Lemon Restaurant API

A Django REST Framework capstone project with server-rendered restaurant pages, a menu API, authenticated table-booking endpoints, and token-based user authentication. It is a learning project, not a production-ready restaurant system.

## Features

- Homepage, menu page, and booking page rendered with Django templates.
- Menu list/detail endpoints with public reads and authenticated create, update, and delete operations.
- Authenticated CRUD endpoints for table bookings.
- User registration and token authentication endpoints.
- Model and serializer validation for prices, inventory, guest counts, and booking names.
- MySQL configuration for the course project, with SQLite available for local development and tests.

## Technology

- Python 3.10+
- Django and Django REST Framework
- Djoser for authentication routes
- PyMySQL and `python-dotenv`
- Dependencies are listed in [`requirements.txt`](requirements.txt)

## Setup

Create a virtual environment and install dependencies:

```bash
python -m venv .venv
```

Activate it on macOS/Linux:

```bash
source .venv/bin/activate
```

On Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Then install dependencies and create local configuration:

```bash
python -m pip install -r requirements.txt
cp .env.example .env
```

Generate a local Django secret key:

```bash
python -c "import secrets; print(secrets.token_urlsafe(48))"
```

Set the generated value as `SECRET_KEY` in `.env`. The example file leaves it blank intentionally; the app will not start without a configured key. Keep `.env` private and never commit it.

For MySQL, configure the database variables in `.env` and create the database before migrating. For an isolated local run without MySQL, set `USE_SQLITE=True`.

## Run and test

```bash
python manage.py migrate
python manage.py runserver
```

The local pages are `/`, `/restaurant/menu-view/`, and `/restaurant/book/`. The interactive API endpoints include:

- `GET /restaurant/menu/` and `GET /restaurant/menu/<id>/` (public)
- `POST /restaurant/menu/` to create menu items; `PUT`, `PATCH`, and `DELETE /restaurant/menu/<id>/` require authentication
- Booking list/create at `/restaurant/booking/tables/` and booking detail/update/delete at `/restaurant/booking/tables/<id>/` require token authentication
- `POST /restaurant/users/` for user registration
- `POST /api-token-auth/` to obtain a token

Use `Authorization: Token <token>` for protected API requests. A registered account can request a token through `/api-token-auth/`.

Create the initial sample data and administrator only when needed:

```bash
python manage.py seed_littlelemon
```

Before running that command, set `LITTLELEMON_ADMIN_PASSWORD` in the local `.env` file. The command has no built-in password and does not print or create a reusable token.

Run the test suite with SQLite:

```bash
USE_SQLITE=True python manage.py test
```

On Windows PowerShell, set the variable for the current session first:

```powershell
$env:USE_SQLITE = "True"
python manage.py test
```

## Security and project limits

- `DEBUG` defaults to `False`; keep it disabled outside local development.
- The project uses token authentication and does not include production deployment hardening, rate limiting, or a production secret-management service.
- The seed command requires an administrator password from the environment. Do not reuse credentials from examples or commit real credentials.
- The repository does not include a license file; reuse permissions have not been specified.

## CI

GitHub Actions runs Django system checks and the test suite using SQLite on pull requests and pushes to `main`.
