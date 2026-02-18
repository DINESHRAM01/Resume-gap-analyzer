# AI-Based Resume Skill Gap Analyzer & Career Recommendation System

A production-ready web application that analyzes resumes against job descriptions using NLP and ML (TF-IDF, cosine similarity), computes ATS-style match scores, skill gaps, career role recommendations, and learning resources. Built with Flask, MongoDB, and a clean dark-mode UI.

## Features

- **User Authentication**: Register, login, logout with password hashing (bcrypt) and session management
- **Resume Upload**: PDF and DOCX support with text extraction
- **Job Description Input**: Paste text or upload file
- **Skill Extraction**: Predefined skills ontology + NLP preprocessing
- **ML Matching**: TF-IDF vectorization and cosine similarity for ATS match percentage
- **Skill Gap Analysis**: Missing vs. strength skills with bar chart visualization
- **Career Recommendation**: Top 3 job roles based on skill profile
- **Learning Resources**: Curated YouTube, Coursera, Udemy links for missing skills
- **PDF Report**: Downloadable analysis report
- **Admin Panel**: Add skills, job roles, view user analytics (role-based access)
- **Dark Mode UI**: Toggle light/dark theme

## Tech Stack

- **Backend**: Python, Flask
- **ML/NLP**: scikit-learn, spaCy, nltk, TF-IDF, cosine similarity
- **Database**: MongoDB
- **Frontend**: HTML, CSS, JavaScript
- **Auth**: Flask-Login, bcrypt

## Project Structure

```
/project
  /backend          # Auth, models, routes (MVC controllers)
  /ml               # Text extraction, NLP, matching, report generator
  /frontend         # (templates + static live in /templates and /static)
  /database         # Schema docs + seed script
  app.py            # Application entry point
  config.py         # Configuration
  requirements.txt
```

## Setup Instructions

### 1. Prerequisites

- Python 3.10+
- MongoDB (local or Atlas)
- pip

### 2. Clone and Install

```bash
cd "Ai based resume analyzer"
python -m venv venv
# Windows:
venv\Scripts\activate
# Linux/Mac:
# source venv/bin/activate
pip install -r requirements.txt
```

### 3. Environment

Create a `.env` file in the project root (optional):

```
FLASK_ENV=development
SECRET_KEY=your-secret-key
MONGODB_URI=mongodb://localhost:27017/
DB_NAME=resume_analyzer
```

### 4. Database

Ensure MongoDB is running. Seed sample skills and job roles:

```bash
python -m database.seed_data
```

To create an admin user, run once in Python:

```python
from backend.database import get_db
from backend.models import User
from backend.auth import hash_password
# Use app context
from app import app
with app.app_context():
    db = get_db()
    # Create admin if not exists
    if not db.users.find_one({'email': 'admin@example.com'}):
        User.create('admin@example.com', hash_password('admin123'), name='Admin', role='admin')
```

### 5. Run

```bash
python app.py
```

Open http://localhost:5000

### 6. Optional: Docker

```bash
docker build -t resume-analyzer .
docker run -p 5000:5000 -e MONGODB_URI=mongodb://host.docker.internal:27017/ resume-analyzer
```

## API Documentation

See [API.md](API.md) for endpoint details.

## Database Schema

See [database/schema.md](database/schema.md).

## Quality

- Error handling and logging throughout
- Input validation on auth and file uploads
- Reusable ML and backend modules
- Scalable structure (MVC, blueprints)

## License

MIT
