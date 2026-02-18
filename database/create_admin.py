"""
Run from project root to create admin user:
  python -m database.create_admin
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def main():
    from app import app
    from backend.models import User
    from backend.auth import hash_password
    email = os.getenv('ADMIN_EMAIL', 'admin@example.com')
    password = os.getenv('ADMIN_PASSWORD', 'admin123')
    with app.app_context():
        if User.get_by_email(email):
            print('User exists. Set role to admin in DB if needed.')
            return
        User.create(email, hash_password(password), name='Admin', role='admin')
        print('Admin created:', email)

if __name__ == '__main__':
    main()
