"""
User and analysis models for MongoDB.
Provides document schemas and helper methods.
"""
from datetime import datetime
from bson import ObjectId
from flask_login import UserMixin
from backend.database import get_db


class User(UserMixin):
    """User model for authentication and profile."""
    
    def __init__(self, user_id, email, password_hash, name=None, role='user', created_at=None):
        self.id = str(user_id)
        self.email = email
        self.password_hash = password_hash
        self.name = name or email.split('@')[0]
        self.role = role  # 'user' or 'admin'
        self.created_at = created_at or datetime.utcnow()
    
    @staticmethod
    def get(user_id):
        """Fetch user by ID."""
        db = get_db()
        oid = ObjectId(user_id) if isinstance(user_id, str) and len(user_id) == 24 else user_id
        doc = db.users.find_one({'_id': oid})
        if not doc:
            return None
        return User(
            user_id=str(doc['_id']),
            email=doc['email'],
            password_hash=doc['password_hash'],
            name=doc.get('name'),
            role=doc.get('role', 'user'),
            created_at=doc.get('created_at')
        )
    
    @staticmethod
    def get_by_email(email):
        """Fetch user by email."""
        db = get_db()
        doc = db.users.find_one({'email': email.lower()})
        if not doc:
            return None
        return User(
            user_id=str(doc['_id']),
            email=doc['email'],
            password_hash=doc['password_hash'],
            name=doc.get('name'),
            role=doc.get('role', 'user'),
            created_at=doc.get('created_at')
        )
    
    @staticmethod
    def create(email, password_hash, name=None, role='user'):
        """Create new user."""
        db = get_db()
        email = email.lower().strip()
        if db.users.find_one({'email': email}):
            return None
        now = datetime.utcnow()
        doc = {
            'email': email,
            'password_hash': password_hash,
            'name': name or email.split('@')[0],
            'role': role,
            'created_at': now,
        }
        result = db.users.insert_one(doc)
        return User(
            user_id=str(result.inserted_id),
            email=doc['email'],
            password_hash=doc['password_hash'],
            name=doc['name'],
            role=doc['role'],
            created_at=doc['created_at']
        )
    
    def is_admin(self):
        return self.role == 'admin'


def save_analysis(user_id, resume_text, job_text, result):
    """Save analysis result for history."""
    db = get_db()
    doc = {
        'user_id': user_id,
        'resume_text': resume_text[:50000],
        'job_text': job_text[:50000],
        'result': result,
        'created_at': datetime.utcnow(),
    }
    db.analyses.insert_one(doc)
    return True
