"""
AI-Based Resume Skill Gap Analyzer & Career Recommendation System
Main application entry point. MVC: routes (controllers), models, templates (views).
"""
import os
import logging
from flask import Flask
from flask_cors import CORS

from config import config_by_name
from backend.database import init_db, get_db
from backend.auth import init_login
from backend.routes.auth_routes import auth
from backend.routes.main_routes import main
from backend.routes.admin_routes import admin_bp

# Logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(name)s: %(message)s'
)
logger = logging.getLogger(__name__)


def create_app(config_name=None):
    """Application factory."""
    config_name = config_name or os.getenv('FLASK_ENV', 'development')
    app = Flask(__name__, template_folder='templates', static_folder='static')
    app.config.from_object(config_by_name[config_name])
    
    # Ensure upload folder exists
    upload_folder = app.config.get('UPLOAD_FOLDER', 'uploads')
    if upload_folder and not os.path.isabs(upload_folder):
        upload_folder = os.path.join(os.path.dirname(__file__), upload_folder)
    os.makedirs(upload_folder, exist_ok=True)
    app.config['UPLOAD_FOLDER'] = upload_folder
    
    CORS(app, origins=app.config.get('CORS_ORIGINS', []), supports_credentials=True)
    init_login(app)
    init_db(app)
    
    app.register_blueprint(auth)
    app.register_blueprint(main)
    app.register_blueprint(admin_bp)
    
    @app.route('/health')
    def health():
        return {'status': 'ok'}
    
    return app


app = create_app()


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=app.config.get('DEBUG', False))
