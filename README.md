# Django Project Practice

A Django learning repository containing the `my_tennis_club` project.

## Overview
This repository is used to practise building a web application with Django. The Django project is located in the `my_tennis_club/` directory.

## Requirements
- Python 3.10 or later recommended.
- Django (install the version compatible with the project).

## Setup
    cd my_tennis_club
    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install django

If a dependency file is added later, install from it instead.

## Run database migrations
    python manage.py migrate

## Start the development server
    python manage.py runserver

Open the local development address shown in the terminal.

## Development notes
- Keep the virtual environment outside version control.
- Do not commit local databases, secrets, or environment-specific settings.
- Add automated tests for models, views, and URL routes.
- Document the implemented features and supported workflows as the project evolves.

## Author
Prince Ofuru Solomon — [GitHub](https://github.com/So-Prince)

*Practice project. The exact application features should be confirmed from the Django app source.*