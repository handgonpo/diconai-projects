# ICMP2 Remake - Lesson 01 Dashboard

AI native data platform engineering course starter.

This branch is intentionally reset to a Django template-only shell for the first lesson.

## Structure

```text
ICMP2_remake/
└── django/      # Django + DRF, dashboard shell, back-office shell
```

## Start

```bash
cd ICMP2_remake/django
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver 127.0.0.1:8000
```

## Routes

- `/` dashboard shell
- `/manager/` back-office shell
- `/api/health/` DRF health check
- `/admin/` Django admin

## Lesson Goal

- Understand the Django project structure.
- Run a template-connected dashboard shell.
- Log in with Django's built-in user system.
- Prepare for data modeling in later lessons.
