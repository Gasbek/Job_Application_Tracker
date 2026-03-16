# Job Application Tracker

A web-based tool to track job applications, follow-ups, and statuses using a clean dashboard built with Django.

## Features

- Job applications CRUD (create, view, update, delete)
- Follow-up tracking and reminders
- Dashboard summary of your applications
- Authentication (login/logout and protected views)
- PostgreSQL-ready configuration for production

## Tech Stack

- **Backend**: Django 6
- **Database**: PostgreSQL (production), SQLite (optional local)
- **Server**: Gunicorn
- **Static files**: WhiteNoise
- **Environment management**: python-dotenv

## Installation

1. Clone the repository and navigate into the project folder.
2. Create and activate a virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

## Environment Variables

Copy `.env.example` to `.env` and fill in the values:

```bash
cp .env.example .env
```

Required variables:

- `DJANGO_SECRET_KEY` – Django secret key
- `DJANGO_DEBUG` – `true` for development, `false` for production
- `DJANGO_ALLOWED_HOSTS` – comma-separated list of allowed hosts (e.g. `127.0.0.1,localhost,myapp.onrender.com`)
- `DB_NAME` – database name
- `DB_USER` – database user
- `DB_PASSWORD` – database password
- `DB_HOST` – database host
- `DB_PORT` – database port

For local development with PostgreSQL, you can set:

- `DB_HOST=127.0.0.1`
- `DB_PORT=5432`

## Running Locally

1. Apply migrations:

```bash
python manage.py migrate
```

2. Create a superuser (optional but recommended):

```bash
python manage.py createsuperuser
```

3. Run the development server:

```bash
python manage.py runserver
```

Then open `http://127.0.0.1:8000/` in your browser.

## Static Files

Collect static files before running in a production-like environment:

```bash
python manage.py collectstatic
```

Static files are served from the `staticfiles/` directory using WhiteNoise in production.

## Migrations

- Make migrations:

```bash
python manage.py makemigrations
```

- Apply migrations:

```bash
python manage.py migrate
```

## Production Deployment (Render / Railway)

- Ensure `.env` (or platform environment variables) contain:
  - `DJANGO_SECRET_KEY`
  - `DJANGO_DEBUG=false`
  - `DJANGO_ALLOWED_HOSTS` set to your deployed domain
  - PostgreSQL `DB_*` variables pointing to your managed database
- Static files are collected with:

```bash
python manage.py collectstatic --noinput
```

- The app is served using Gunicorn via the `Procfile`:

```text
web: gunicorn config.wsgi:application
```

Use your platform’s dashboard (Render/Railway) to configure environment variables and database URLs, and trigger deployments from your Git repository.

