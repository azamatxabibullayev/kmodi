# Kmodi

## About

A real-world commercial project built for a client. The platform ran at kmodi.uz (June–November 2025). The website is no longer active, so the source code has been made public with the client's permission.

Kmodi is an open education platform designed to be equally usable by blind, visually impaired and sighted learners. It offers audio and text lessons grouped by category, an e-library of PDF books, video lessons, a custom admin panel for managing all content, Google login, and a fully translated interface in Uzbek, Russian and English. Built with Django, django-modeltranslation, social-auth, Bootstrap 5, PostgreSQL (SQLite for local development), WhiteNoise and Gunicorn.

## Screenshots

## How to run

### Local

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Edit `.env`: set `SECRET_KEY` and `DEBUG=True`. Leave the `POSTGRES_*` values empty to use SQLite. Google login is optional and only appears when `GOOGLE_OAUTH_CLIENT_ID` and `GOOGLE_OAUTH_CLIENT_SECRET` are set.

```bash
python manage.py migrate
python manage.py compilemessages
python manage.py createsuperuser
python manage.py runserver
```

The site is available at http://127.0.0.1:8000. Accounts log in with a phone number, so `createsuperuser` asks for one. The content admin panel is at `/dashboard/`.

### Docker

```bash
cp .env.example .env
```

Fill in `SECRET_KEY`, `ALLOWED_HOSTS` (for example `localhost`) and the `POSTGRES_*` values in `.env`, then:

```bash
docker compose up --build
docker compose exec web python manage.py createsuperuser
```

The site is available at http://localhost:8000.
