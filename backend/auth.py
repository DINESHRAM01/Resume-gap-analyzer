"""
Authentication: password hashing, login/logout, session.
"""
import re
import logging
import bcrypt
from flask import request, session, redirect, url_for
from flask_login import LoginManager, login_user, logout_user, current_user

from backend.models import User

logger = logging.getLogger(__name__)
login_manager = LoginManager()


def init_login(app):
    """Initialize Flask-Login with app."""
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'
    login_manager.login_message = 'Please log in to access this page.'
    
    @login_manager.user_loader
    def load_user(user_id):
        return User.get(user_id)


def hash_password(password):
    """Hash password with bcrypt."""
    return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')


def check_password(password, password_hash):
    """Verify password against hash."""
    try:
        return bcrypt.checkpw(password.encode('utf-8'), password_hash.encode('utf-8'))
    except Exception:
        return False


def validate_email(email):
    """Basic email validation."""
    if not email or len(email) > 254:
        return False
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))


def validate_password(password):
    """Password strength: min 6 chars."""
    return password and len(password) >= 6


def login_user_safe(email, password):
    """Authenticate and log in user. Returns (user, error_message)."""
    email = (email or '').strip().lower()
    if not email or not password:
        return None, 'Email and password are required.'
    if not validate_email(email):
        return None, 'Invalid email format.'
    user = User.get_by_email(email)
    if not user:
        return None, 'Invalid email or password.'
    if not check_password(password, user.password_hash):
        return None, 'Invalid email or password.'
    login_user(user, remember=True)
    logger.info("User logged in: %s", user.email)
    return user, None


def register_user_safe(email, password, name=None):
    """Register new user. Returns (user, error_message)."""
    email = (email or '').strip().lower()
    if not email or not password:
        return None, 'Email and password are required.'
    if not validate_email(email):
        return None, 'Invalid email format.'
    if not validate_password(password):
        return None, 'Password must be at least 6 characters.'
    user = User.create(email, hash_password(password), name=name)
    if not user:
        return None, 'Email already registered.'
    login_user(user, remember=True)
    logger.info("User registered: %s", user.email)
    return user, None


def admin_required(f):
    """Decorator: require admin role."""
    from functools import wraps
    @wraps(f)
    def wrapped(*args, **kwargs):
        if not current_user.is_authenticated:
            return redirect(url_for('auth.login'))
        if not current_user.is_admin():
            from flask import abort
            abort(403)
        return f(*args, **kwargs)
    return wrapped
