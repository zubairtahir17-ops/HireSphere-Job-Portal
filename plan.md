# HireSphere — Job Portal & Application System

## Idea
HireSphere is a role-based recruitment platform connecting candidates with verified companies and recruiters. Candidates discover jobs, save opportunities, upload a PDF resume, apply, and track each application. Recruiters manage company listings, publish jobs, review applicants, move candidates through a hiring pipeline, and schedule interviews.

## Features
1. Candidate/recruiter signup, login, logout and role-based permissions.
2. Recruiter company profiles and job CRUD.
3. Job search, filters, sorting and pagination.
4. Candidate profile, PDF resume upload and skills.
5. Apply once per job, application status timeline and candidate dashboard.
6. Saved jobs and one-click unsave.
7. Recruiter applicant dashboard with status pipeline.
8. Interview scheduling and candidate interview view.
9. JWT-protected recruiter API and Swagger/OpenAPI documentation.
10. Responsive glassmorphism interface, dashboard stats and empty states.

## Models
- User (custom authentication user; role: candidate/recruiter)
- Company (owned by recruiter)
- CandidateProfile (one-to-one with candidate user)
- JobPost (belongs to Company)
- Application (joins CandidateProfile and JobPost)
- InterviewSlot (belongs to Application)
- SavedJob (joins CandidateProfile and JobPost)

## Pages and URLs
- `/` landing page and featured jobs
- `/accounts/signup/`, `/accounts/login/`, `/accounts/logout/`
- `/accounts/dashboard/` role-aware dashboard
- `/jobs/`, `/jobs/<id>/`, `/jobs/create/`, `/jobs/<id>/edit/`, `/jobs/<id>/delete/`
- `/profile/`, `/profile/edit/`
- `/applications/`, `/applications/<id>/`
- `/saved/`
- `/recruiter/applicants/`, `/recruiter/applications/<id>/status/`, `/recruiter/applications/<id>/interview/`
- `/api/` and `/api/docs/`

## Architecture
- `accounts`: custom user, signup/login and profile
- `jobs`: companies, job posts, discovery and saved jobs
- `applications`: applications, pipeline and interview scheduling
- `api`: DRF serializers, viewsets, JWT and schema docs
- `config`: settings and project routing

## Build sequence
1. Project configuration and authentication.
2. Database models and migrations.
3. Candidate/recruiter workflows and CRUD.
4. REST API, JWT permissions and schema.
5. Tests, responsive UI and deployment hardening.
6. README, screenshots and GitHub pull request.
