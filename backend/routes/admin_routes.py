"""
Admin routes: skills, job roles, user analytics.
"""
import logging
from flask import Blueprint, request, render_template, redirect, url_for, flash, jsonify
from flask_login import login_required, current_user

from backend.database import get_db
from backend.auth import admin_required

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')
logger = logging.getLogger(__name__)


@admin_bp.before_request
@login_required
def require_admin():
    if not current_user.is_admin():
        flash('Admin access required.', 'error')
        return redirect(url_for('main.dashboard'))


@admin_bp.route('/')
def index():
    """Admin dashboard."""
    db = get_db()
    user_count = db.users.count_documents({})
    analysis_count = db.analyses.count_documents({})
    skills_count = db.skills.count_documents({})
    roles_count = db.job_roles.count_documents({})
    return render_template(
        'admin/index.html',
        user_count=user_count,
        analysis_count=analysis_count,
        skills_count=skills_count,
        roles_count=roles_count,
    )


@admin_bp.route('/skills', methods=['GET', 'POST'])
def skills():
    """List and add skills."""
    db = get_db()
    if request.method == 'POST':
        name = (request.form.get('name') or request.json.get('name') or '').strip()
        category = (request.form.get('category') or request.json.get('category') or 'general').strip()
        if not name:
            if request.is_json:
                return jsonify({'error': 'Skill name required'}), 400
            flash('Skill name is required.', 'error')
            return redirect(url_for('admin.skills'))
        try:
            db.skills.insert_one({'name': name.lower(), 'category': category.lower()})
            if request.is_json:
                return jsonify({'success': True})
            flash('Skill added.', 'success')
        except Exception as e:
            if request.is_json:
                return jsonify({'error': str(e)}), 400
            flash('Skill may already exist.', 'error')
        return redirect(url_for('admin.skills'))
    
    skills_list = list(db.skills.find().sort('name'))
    for s in skills_list:
        s['_id'] = str(s['_id'])
    return render_template('admin/skills.html', skills=skills_list)


@admin_bp.route('/skills/<skill_id>', methods=['DELETE'])
def delete_skill(skill_id):
    """Delete a skill (API)."""
    from bson import ObjectId
    db = get_db()
    try:
        db.skills.delete_one({'_id': ObjectId(skill_id)})
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'error': str(e)}), 400


@admin_bp.route('/job-roles', methods=['GET', 'POST'])
def job_roles():
    """List and add job roles."""
    db = get_db()
    if request.method == 'POST':
        title = (request.form.get('title') or request.json.get('title') or '').strip()
        skills_list = request.form.get('skills') or request.json.get('skills', '')
        if isinstance(skills_list, str):
            skills_list = [s.strip().lower() for s in skills_list.split(',') if s.strip()]
        if not title:
            if request.is_json:
                return jsonify({'error': 'Job role title required'}), 400
            flash('Job role title is required.', 'error')
            return redirect(url_for('admin.job_roles'))
        try:
            db.job_roles.insert_one({'title': title, 'skills': skills_list})
            if request.is_json:
                return jsonify({'success': True})
            flash('Job role added.', 'success')
        except Exception as e:
            if request.is_json:
                return jsonify({'error': str(e)}), 400
            flash('Role may already exist.', 'error')
        return redirect(url_for('admin.job_roles'))
    
    roles = list(db.job_roles.find().sort('title'))
    for r in roles:
        r['_id'] = str(r['_id'])
    return render_template('admin/job_roles.html', roles=roles)


@admin_bp.route('/job-roles/<role_id>', methods=['DELETE'])
def delete_job_role(role_id):
    """Delete a job role (API)."""
    from bson import ObjectId
    db = get_db()
    try:
        db.job_roles.delete_one({'_id': ObjectId(role_id)})
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'error': str(e)}), 400


@admin_bp.route('/analytics')
def analytics():
    """User and usage analytics."""
    db = get_db()
    users = list(db.users.find({}, {'email': 1, 'name': 1, 'role': 1, 'created_at': 1}).sort('created_at', -1).limit(100))
    for u in users:
        u['_id'] = str(u['_id'])
        u['created_at'] = u.get('created_at').isoformat() if u.get('created_at') else None
    analyses_count = db.analyses.count_documents({})
    return render_template('admin/analytics.html', users=users, analyses_count=analyses_count)
