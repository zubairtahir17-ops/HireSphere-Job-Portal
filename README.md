# HireSphere — Job Portal & Application Management System

<p align="center">
  <strong>A full-stack recruitment platform connecting candidates with recruiters.</strong>
  <br>
  Discover opportunities, manage applications, and streamline hiring.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.13-blue?logo=python" alt="Python">
  <img src="https://img.shields.io/badge/Django-5.2-green?logo=django" alt="Django">
  <img src="https://img.shields.io/badge/DRF-REST%20API-red" alt="Django REST Framework">
  <img src="https://img.shields.io/badge/Authentication-JWT-orange" alt="JWT">
  <img src="https://img.shields.io/badge/Database-PostgreSQL-blue?logo=postgresql" alt="PostgreSQL">
  <img src="https://img.shields.io/badge/Tests-19%20Passing-brightgreen?logo=pytest" alt="19 Passing Tests">
</p>

<p align="center">
  <a href="#features">Features</a> •
  <a href="#technology-stack">Tech Stack</a> •
  <a href="#project-architecture">Architecture</a> •
  <a href="#installation-and-setup">Installation</a> •
  <a href="#api-documentation">API</a> •
  <a href="#screenshots">Screenshots</a>
</p>

---

## Overview

**HireSphere** is a full-stack job portal and application management system developed using Django.

The platform provides dedicated workspaces for candidates and recruiters. Candidates can discover job opportunities, submit applications, upload resumes, save jobs, and track their application progress. Recruiters can manage companies, publish job listings, review applicants, update application statuses, and schedule interviews.

The project demonstrates practical full-stack development through Django, Django REST Framework, JWT authentication, relational database management, automated testing, and production-oriented deployment configuration.

## Features

### Candidate Features

- User registration, login, and authentication.
- Candidate profile management.
- PDF resume uploading.
- Browse and search available jobs.
- Filter jobs by location, work mode, employment type, and salary.
- Save interesting job opportunities.
- Apply for available positions.
- Track application progress.
- View application details and interview information.

### Recruiter Features

- Recruiter authentication and dashboard.
- Company creation and management.
- Create, update, and delete job listings.
- Job ownership and permission management.
- Search and review applicants.
- Manage application statuses.
- Shortlist or reject candidates.
- Schedule, edit, and cancel interviews.

### Application Management

HireSphere supports an application status workflow:

`Applied → Shortlisted → Interviewed → Hired / Rejected`

Recruiters can manage candidate applications throughout the recruitment process, while candidates can track their application progress.

### REST API

- Django REST Framework integration.
- JWT-based authentication using SimpleJWT.
- Protected recruiter API endpoints.
- Serializers and custom API permissions.
- API routing and viewsets.
- OpenAPI schema generation.
- Interactive Swagger documentation.

### Admin & Deployment

- Customized Django admin interface.
- Environment-based configuration.
- PostgreSQL-ready database configuration.
- Static file handling with WhiteNoise.
- Gunicorn production server configuration.
- Render deployment configuration.
- Automated testing using pytest.

---

## Technology Stack

| Category          | Technologies                                              |
| ----------------- | --------------------------------------------------------- |
| Backend           | Python, Django                                            |
| REST API          | Django REST Framework                                     |
| Authentication    | Django Authentication, SimpleJWT                          |
| Database          | SQLite (local development), PostgreSQL (production-ready) |
| Frontend          | HTML5, CSS3, Bootstrap 5                                  |
| API Documentation | drf-spectacular, Swagger UI                               |
| Static Files      | WhiteNoise                                                |
| Testing           | pytest, pytest-django                                     |
| Deployment        | Render, Gunicorn                                          |
| Version Control   | Git, GitHub                                               |

---

## Project Architecture

HireSphere follows a modular Django architecture, separating authentication, job management, application workflows, and API functionality.

```text
HireSphere_Job_Portal/
│
├── accounts/
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   └── urls.py
│
├── jobs/
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   └── urls.py
│
├── applications/
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   └── urls.py
│
├── api/
│   ├── serializers.py
│   ├── views.py
│   ├── permissions.py
│   └── urls.py
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── templates/
│   ├── accounts/
│   ├── applications/
│   ├── jobs/
│   └── base.html
│
├── static/
│   └── css/
│
├── tests/
│
├── manage.py
├── requirements.txt
├── requirements-dev.txt
├── pytest.ini
├── render.yaml
├── build.sh
├── schema.yml
├── .env.example
└── README.md
```

### Application Responsibilities

| Django App   | Responsibility                                                    |
| ------------ | ----------------------------------------------------------------- |
| accounts     | User accounts, authentication, candidate and recruiter dashboards |
| jobs         | Company management, job listings, search and saved jobs           |
| applications | Job applications, application tracking and interviews             |
| api          | REST API, serializers, permissions and authentication             |
| config       | Project settings, URL configuration and WSGI                      |
| tests        | Automated application and workflow tests                          |

---

## Installation and Setup

Follow these steps to run HireSphere locally on Windows.

### Prerequisites

Make sure the following are installed:

- Python 3.13
- Git
- Visual Studio Code (recommended)

### 1. Clone the Repository

```powershell
git clone https://github.com/zubairtahir17-ops/HireSphere-Job-Portal.git

cd HireSphere-Job-Portal
```

### 2. Create a Virtual Environment

```powershell
py -3.13 -m venv .venv
```

### 3. Activate the Environment

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks environment activation, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass

.\.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

Upgrade pip and install the project dependencies:

```powershell
python -m pip install --upgrade pip

pip install -r requirements-dev.txt
```

### 5. Configure Environment Variables

Create your local environment file:

```powershell
Copy-Item .env.example .env
```

Open `.env` and configure the required variables:

```env
SECRET_KEY=your-own-secret-key
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost
DATABASE_URL=
```

For local development, leave `DATABASE_URL` empty to use SQLite.

Generate your own secure Django secret key. Never publish your actual `.env` file or credentials.

### 6. Apply Database Migrations

```powershell
python manage.py migrate
```

### 7. Create an Administrator Account

```powershell
python manage.py createsuperuser
```

Follow the prompts to create your administrator credentials.

### 8. Run the Development Server

```powershell
python manage.py runserver
```

Open the application in your browser:

**http://127.0.0.1:8000/**

The Django administration panel is available at:

**http://127.0.0.1:8000/admin/**

---

## API Documentation

HireSphere provides REST API functionality through Django REST Framework.

### Authentication Endpoints

| Method | Endpoint              | Purpose                              |
| ------ | --------------------- | ------------------------------------ |
| POST   | `/api/token/`         | Obtain JWT access and refresh tokens |
| POST   | `/api/token/refresh/` | Refresh an access token              |

### Main API Endpoints

| Endpoint             | Purpose               |
| -------------------- | --------------------- |
| `/api/`              | API root              |
| `/api/companies/`    | Company resources     |
| `/api/jobs/`         | Job resources         |
| `/api/applications/` | Application resources |
| `/api/interviews/`   | Interview resources   |

Recruiter API operations require appropriate authentication and permissions.

### API Documentation Interfaces

| Endpoint       | Description            |
| -------------- | ---------------------- |
| `/api/docs/`   | Interactive Swagger UI |
| `/api/schema/` | OpenAPI schema         |

After starting the development server, access Swagger documentation at:

**http://127.0.0.1:8000/api/docs/**

---

## Testing

HireSphere includes automated tests to validate application functionality, permissions, and workflows.

Run the complete test suite:

```powershell
pytest -v
```

**Latest verified test result: 19 tests passed.**

The test suite covers areas including:

- Application models and business logic.
- Application views and workflows.
- User authentication and role-based functionality.
- Candidate and recruiter operations.
- API functionality and permissions.
- Django admin functionality.

---

## Deployment

The project includes deployment configuration for **Render**.

### Deployment Components

| Component             | Purpose                         |
| --------------------- | ------------------------------- |
| `render.yaml`         | Render service configuration    |
| `build.sh`            | Application build script        |
| `requirements.txt`    | Runtime dependencies            |
| Gunicorn              | Production WSGI server          |
| WhiteNoise            | Static file handling            |
| PostgreSQL            | Production database             |
| Environment Variables | Secure production configuration |

### Production Environment Variables

Configure the following variables on the hosting platform:

```env
SECRET_KEY=your-production-secret
DEBUG=False
ALLOWED_HOSTS=your-domain.onrender.com
DATABASE_URL=your-postgresql-database-url
```

Never commit production credentials or your actual `.env` file to GitHub.

**Deployment Status:** Not yet publicly deployed.

A live application URL will be added after deployment and verification.

---

## Screenshots

The following screenshots will document the main application interfaces.

| Section               | Screenshot                                   |
| --------------------- | -------------------------------------------- |
| Landing Page          | `assets/screenshots/home.png`                |
| Job Listings          | `assets/screenshots/jobs.png`                |
| Job Details           | `assets/screenshots/job-detail.png`          |
| Candidate Dashboard   | `assets/screenshots/candidate-dashboard.png` |
| Recruiter Dashboard   | `assets/screenshots/recruiter-dashboard.png` |
| Interview Management  | `assets/screenshots/interviews.png`          |
| Swagger Documentation | `assets/screenshots/api-docs.png`            |

_Screenshots will be added as the application interface is documented._

---

## Project Goals

This project demonstrates practical implementation of:

- Full-stack Django development.
- Relational database modeling.
- Authentication and role-based authorization.
- CRUD operations and ownership restrictions.
- REST API development.
- JWT authentication.
- Automated testing.
- Environment-based configuration.
- Deployment preparation.
- Git and GitHub version control workflow.

---

## Author

**Zubair Tahir**

Developed as the final capstone project for the **Jamwah Studios Django Remote Internship — 2026**.

### Repository

[HireSphere — Job Portal & Application Management System](https://github.com/zubairtahir17-ops/HireSphere-Job-Portal)

---

<p align="center">
  <strong>HireSphere — Connecting Talent with Opportunity.</strong>
</p>
