# Django Project Practice

A Django learning project built around the `my_tennis_club` application. The repository is used to practise Django project structure, models, views, URL routing, templates, migrations, and automated checks.

## Requirements

- Python 3.12+
- Django 6.1 (declared in `my_tennis_club/requirements.txt`)

## Setup (Ubuntu/Linux)

```bash
git clone https://github.com/So-Prince/Django_project_practice.git
cd Django_project_practice/my_tennis_club

python3 -m venv .venv
source .venv/bin/activate

python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Database setup

Apply the committed migrations to create a local development database:

```bash
python manage.py migrate
```

The local SQLite database is generated on your machine and is intentionally not stored in the repository.

## Run the application

```bash
python manage.py runserver
```

Open the local development address printed by Django (normally `http://127.0.0.1:8000/`).

## Quality checks

Run Django's system checks, verify migration state, and execute the test suite:

```bash
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py test
```

These are also run automatically by GitHub Actions for pushes and pull requests targeting `main`.

## Configuration and security

- The project uses environment-based settings for sensitive and environment-specific values.
- Use `.env.example` at the repository root as a reference; do not commit a real `.env` file or production secrets.
- Keep `DEBUG` disabled and configure a restrictive `ALLOWED_HOSTS` value outside local development.
- Do not commit SQLite databases, virtual environments, bytecode caches, or generated static files.

## Project structure

```text
.
├── .env.example
├── .github/workflows/
├── my_tennis_club/
│   ├── manage.py
│   ├── requirements.txt
│   ├── members/
│   └── my_tennis_club/
└── README.md
```

## Author

Prince Ofuru Solomon — [GitHub](https://github.com/So-Prince)

*Practice project for demonstrating Django fundamentals and backend development workflow.*
