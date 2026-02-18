"""
MongoDB connection and database access.
Single connection per request; lazy initialization.
"""
from pymongo import MongoClient
from flask import g
import logging

logger = logging.getLogger(__name__)
_client = None


def get_client():
    """Get or create MongoDB client (singleton)."""
    global _client
    if _client is None:
        from flask import current_app
        uri = current_app.config.get('MONGODB_URI', 'mongodb://localhost:27017/')
        _client = MongoClient(uri)
        logger.info("MongoDB client initialized")
    return _client


def get_db():
    """Get database for current app (per-request)."""
    if 'db' not in g:
        from flask import current_app
        client = get_client()
        db_name = current_app.config.get('DB_NAME', 'resume_analyzer')
        g.db = client[db_name]
    return g.db


def init_db(app):
    """Create indexes on first run."""
    with app.app_context():
        db = get_db()
        db.users.create_index('email', unique=True)
        db.users.create_index('created_at')
        db.analyses.create_index([('user_id', 1), ('created_at', -1)])
        db.skills.create_index('name', unique=True)
        db.job_roles.create_index('title', unique=True)
        logger.info("Database indexes ensured")
