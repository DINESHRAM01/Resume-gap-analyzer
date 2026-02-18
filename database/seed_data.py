"""
Seed database with sample skills and job roles.
Run from project root: python -m database.seed_data
"""
import os
import sys

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def seed():
    from pymongo import MongoClient
    from dotenv import load_dotenv
    load_dotenv()
    uri = os.getenv('MONGODB_URI', 'mongodb://localhost:27017/')
    db_name = os.getenv('DB_NAME', 'resume_analyzer')
    client = MongoClient(uri)
    db = client[db_name]
    
    skills = [
        {'name': 'python', 'category': 'programming'},
        {'name': 'java', 'category': 'programming'},
        {'name': 'javascript', 'category': 'programming'},
        {'name': 'react', 'category': 'frontend'},
        {'name': 'node.js', 'category': 'backend'},
        {'name': 'sql', 'category': 'database'},
        {'name': 'mongodb', 'category': 'database'},
        {'name': 'aws', 'category': 'cloud'},
        {'name': 'docker', 'category': 'devops'},
        {'name': 'kubernetes', 'category': 'devops'},
        {'name': 'machine learning', 'category': 'ml'},
        {'name': 'nlp', 'category': 'ml'},
        {'name': 'data analysis', 'category': 'analytics'},
        {'name': 'scikit-learn', 'category': 'ml'},
        {'name': 'agile', 'category': 'soft'},
        {'name': 'scrum', 'category': 'soft'},
        {'name': 'git', 'category': 'tools'},
        {'name': 'rest api', 'category': 'backend'},
        {'name': 'communication', 'category': 'soft'},
        {'name': 'problem solving', 'category': 'soft'},
    ]
    
    job_roles = [
        {'title': 'Data Scientist', 'skills': ['python', 'machine learning', 'sql', 'data analysis', 'scikit-learn']},
        {'title': 'Backend Developer', 'skills': ['python', 'java', 'sql', 'rest api', 'docker']},
        {'title': 'Frontend Developer', 'skills': ['javascript', 'react', 'html', 'css']},
        {'title': 'Full Stack Developer', 'skills': ['javascript', 'python', 'react', 'node.js', 'sql']},
        {'title': 'DevOps Engineer', 'skills': ['docker', 'kubernetes', 'aws', 'git']},
        {'title': 'ML Engineer', 'skills': ['python', 'machine learning', 'nlp', 'scikit-learn']},
    ]
    
    for s in skills:
        db.skills.update_one({'name': s['name']}, {'$set': s}, upsert=True)
    for r in job_roles:
        db.job_roles.update_one({'title': r['title']}, {'$set': r}, upsert=True)
    
    print(f"Seeded {len(skills)} skills and {len(job_roles)} job roles into {db_name}.")


if __name__ == '__main__':
    seed()
