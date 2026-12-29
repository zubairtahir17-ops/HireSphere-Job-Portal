# HireSphere — Job Portal & Application System

A modern, responsive Django recruitment platform with candidate and recruiter workspaces, PDF resume uploads, job discovery, saved jobs, application tracking, interview scheduling, and a JWT-secured recruiter API.

## Features
- Candidate/recruiter role-based authentication.
- Company and job CRUD with ownership checks.
- Search, location, work-mode, employment-type and salary filters.
- Candidate profile with PDF resume upload.
- Saved jobs and application status timeline.
- Recruiter applicant pipeline: applied → shortlisted → interviewed → hired/rejected.
- Interview scheduling.
- DRF API, SimpleJWT authentication and Swagger/OpenAPI docs.
- Glassmorphism-inspired responsive Bootstrap 5 interface.
- PostgreSQL-ready deployment, WhiteNoise static files and environment-based settings.

## Tech stack
Python, Django, PostgreSQL, Django REST Framework, SimpleJWT, drf-spectacular, Bootstrap 5, custom CSS, WhiteNoise, Gunicorn, Render, pytest.

## Local setup (Windows PowerShell)
```powershell
cd D:\path\to\HireSphere_Job_Portal
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements-dev.txt
Copy-Item .env.example .env
python manage.py makemigrations accounts jobs applications
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
Open `http://127.0.0.1:8000/`.

If PowerShell blocks activation for this terminal, run:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## Environment variables
Set `SECRET_KEY`, `DEBUG`, `ALLOWED_HOSTS`, and `DATABASE_URL` in `.env`. Leave `DATABASE_URL` empty for local SQLite development. Production must use PostgreSQL and `DEBUG=False`. Never commit `.env`.

## Tests
```powershell
pytest
```

## API
- API root: `/api/`
- JWT obtain: `POST /api/token/`
- JWT refresh: `POST /api/token/refresh/`
- Swagger UI: `/api/docs/`
- OpenAPI schema: `/api/schema/`

Recruiter API endpoints require a recruiter JWT:
- `/api/companies/`
- `/api/jobs/`
- `/api/applications/`
- `/api/interviews/`

## Deployment (Render)
1. Push the repository to GitHub.
2. Create a Render PostgreSQL database and Web Service.
3. Use `build.sh` as the build command and `gunicorn config.wsgi:application` as the start command.
4. Set `SECRET_KEY`, `DEBUG=False`, `ALLOWED_HOSTS=.onrender.com`, and `DATABASE_URL`.
5. Deploy, then create a superuser from the Render Shell.
6. Add the live URL and screenshots below.

## Screenshots
Add screenshots of the landing page, job listing/detail, candidate dashboard, recruiter pipeline and API docs here.

## Live demo
_Not deployed yet — add the Render URL after deployment._

## Author
Built as the Jamwah Studios Django Remote Internship final capstone.
