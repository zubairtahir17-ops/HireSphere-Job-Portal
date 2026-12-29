# HireSphere — Final QA and Deployment Checklist

Use this checklist after the feature patches have been merged. Do not commit your real `.env`, database, uploaded resumes, or secret keys.

## 1. Local quality checks (PowerShell)

Run these from the project root with `.venv` activated:

```powershell
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py migrate
pytest -v
python manage.py spectacular --validate --file schema.yml
python manage.py collectstatic --noinput
```

`makemigrations --check --dry-run` should report that no changes are detected. If it proposes a migration, stop and review it rather than creating one blindly.

## 2. Test the web application manually

- [ ] Home page and navigation load.
- [ ] A candidate can register, log in, edit their profile, and upload a PDF resume.
- [ ] A candidate can search jobs, save a job, apply once, and view application status.
- [ ] A candidate cannot open recruiter-only pages or manage recruiter resources.
- [ ] A recruiter can create and edit their own companies and job posts.
- [ ] A recruiter cannot edit another recruiter's company or jobs.
- [ ] A recruiter can filter applicants, change valid application statuses, and schedule/edit/cancel interviews.
- [ ] Resume and company-logo uploads work locally.
- [ ] Admin can search/filter users, companies, jobs, applications, and interviews.

## 3. Check the API

Open `/api/docs/` in the browser. Obtain a JWT using `POST /api/token/` with a recruiter account's username and password. In Swagger, click **Authorize** and provide the access token as a Bearer token (the UI may add the `Bearer` prefix automatically; do not duplicate it).

- [ ] Without a token, recruiter endpoints return HTTP 401.
- [ ] A candidate token cannot access recruiter endpoints.
- [ ] A recruiter sees only their own companies and jobs.
- [ ] A recruiter cannot create a job under another recruiter's company.
- [ ] Application status transitions are validated.
- [ ] `/api/schema/` and `/api/redoc/` load.

## 4. Git safety check

Before pushing:

```powershell
git status
git check-ignore .env
```

Confirm `.env` is ignored. Do not add `.env`, `db.sqlite3`, `media/`, `.venv/`, or `staticfiles/` to Git. Commit `.env.example` instead.

## 5. Render production configuration

Create a PostgreSQL database and a Python web service. Configure:

- Build command: `./build.sh`
- Start command: `gunicorn config.wsgi:application`
- `SECRET_KEY`: a new, long, random production secret
- `DEBUG`: `False`
- `ALLOWED_HOSTS`: your Render hostname, e.g. `your-service.onrender.com`
- `DATABASE_URL`: Render PostgreSQL internal connection URL (use the external URL only if required by your network setup)

Then deploy and inspect the build/deploy logs. In the Render Shell run:

```bash
python manage.py createsuperuser
```

Run migrations through the build script or the deployment's release step; do not run `makemigrations` in production.

## 6. After deployment

- [ ] Open the live home page over HTTPS.
- [ ] Sign in as candidate and recruiter test accounts.
- [ ] Check job search, application workflow, and interview workflow.
- [ ] Check `/api/docs/` and JWT authentication.
- [ ] Check `/admin/` using the superuser account.
- [ ] Confirm static assets load correctly.
- [ ] Confirm production environment has `DEBUG=False` and a private database.
- [ ] Add the live URL and genuine screenshots to the README.

## 7. Evidence for internship submission

Capture genuine screenshots of:

1. Landing page
2. Job listing and job detail
3. Candidate dashboard and application status
4. Recruiter dashboard and applicant pipeline
5. Interview scheduling page
6. Django admin job/application list
7. Swagger documentation and an authenticated API response

Never include passwords, JWT tokens, private candidate information, or real uploaded resumes in screenshots.
