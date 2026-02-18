# API Documentation

Base URL: `http://localhost:5000` (or your deployment URL).

## Authentication

Most endpoints require the user to be logged in (session cookie). Admin endpoints require `role: admin`.

---

## Public (No Auth)

### GET /
Landing page. Redirects to dashboard if logged in.

### GET /auth/login
Login page (GET). Submit form with POST.

### POST /auth/login
- **Body**: `application/x-www-form-urlencoded`
  - `email`: string
  - `password`: string
- **Response**: Redirect to dashboard or next URL; or re-render login with flash error.

### GET /auth/register
Registration page (GET).

### POST /auth/register
- **Body**: `application/x-www-form-urlencoded`
  - `email`: string
  - `password`: string (min 6 chars)
  - `name`: string (optional)
- **Response**: Redirect to dashboard or re-render with flash error.

### GET /auth/logout
Logs out and redirects to home.

---

## Dashboard (Login Required)

### GET /dashboard
Dashboard page: resume and job description input form.

### POST /analyze
Analyze resume vs job description.

- **Content-Type**: `multipart/form-data`
- **Fields**:
  - `resume_text`: string (optional if resume_file provided)
  - `job_text`: string (optional if job_file provided)
  - `resume_file`: file (optional, PDF or DOCX)
  - `job_file`: file (optional, PDF, DOCX, or text)
- **Response**: JSON
  - `match_score`: number (0–100)
  - `resume_skills`: string[]
  - `job_skills`: string[]
  - `missing_skills`: string[]
  - `strength_skills`: string[]
  - `recommended_roles`: array of `{ title, score, skills_matched, total_skills }`
  - `learning_resources`: array of `{ skill, title, url, source }`
- **Errors**: 400 (validation), 500 (server error). JSON: `{ "error": "message" }`.

### POST /report
Generate and download PDF report from last analysis result.

- **Content-Type**: `application/json`
- **Body**: `{ "result": { ...analysis object... } }` or `{ "result": ..., "resume_text": "...", "job_text": "..." }`
- **Response**: Binary PDF attachment `resume_analysis_report.pdf`, or 500 with JSON error.

### GET /report/<analysis_id>
Download PDF report for a saved analysis (by ID). Login required; user can only access own analyses.
- **Response**: Binary PDF or 404.

---

## Admin (Login + role = admin)

### GET /admin/
Admin dashboard (counts: users, analyses, skills, job roles).

### GET /admin/skills
List skills. Form to add skill.

### POST /admin/skills
- **Body**: form or JSON
  - `name`: string (required)
  - `category`: string (optional, default "general")
- **Response**: Redirect or JSON `{ "success": true }`.

### DELETE /admin/skills/<skill_id>
Delete skill by ID. Returns JSON `{ "success": true }` or 400.

### GET /admin/job-roles
List job roles. Form to add role.

### POST /admin/job-roles
- **Body**: form or JSON
  - `title`: string (required)
  - `skills`: string (comma-separated) or array of strings
- **Response**: Redirect or JSON `{ "success": true }`.

### DELETE /admin/job-roles/<role_id>
Delete job role. Returns JSON `{ "success": true }` or 400.

### GET /admin/analytics
User list and total analyses count (HTML table).

---

## Health

### GET /health
Returns JSON: `{ "status": "ok" }`. No auth.
