"""
Main app routes: index, dashboard, analyze.
"""
import os
import logging
from flask import Blueprint, request, render_template, redirect, url_for, flash, jsonify
from flask_login import login_required, current_user

from backend.models import save_analysis
from ml.text_extractor import extract_text_from_file
from ml.analyzer import run_analysis

main = Blueprint('main', __name__)
logger = logging.getLogger(__name__)


def allowed_file(filename):
    """Check if file extension is allowed."""
    from flask import current_app
    ext = filename.rsplit('.', 1)[-1].lower() if '.' in filename else ''
    return ext in current_app.config.get('ALLOWED_EXTENSIONS', {'pdf', 'docx'})


@main.route('/')
def index():
    """Landing page."""
    if current_user.is_authenticated:
        return redirect(url_for('main.dashboard'))
    return render_template('index.html')


@main.route('/dashboard')
@login_required
def dashboard():
    """User dashboard - upload resume and paste job description."""
    return render_template('dashboard.html')


@main.route('/analyze', methods=['POST'])
@login_required
def analyze():
    """
    Analyze resume vs job description.
    Expects: resume_text or resume file, job_text or job file.
    Returns JSON with match score, skill gap, recommendations.
    """
    try:
        resume_text = request.form.get('resume_text', '').strip()
        job_text = request.form.get('job_text', '').strip()
        
        # Resume from file if provided
        if 'resume_file' in request.files:
            f = request.files['resume_file']
            if f and f.filename and allowed_file(f.filename):
                resume_text = extract_text_from_file(f) or resume_text
            elif f and f.filename:
                return jsonify({'error': 'Invalid resume format. Use PDF or DOCX.'}), 400
        
        # Job from file if provided
        if 'job_file' in request.files:
            f = request.files['job_file']
            if f and f.filename:
                job_text = extract_text_from_file(f) or job_text
        
        if not resume_text:
            return jsonify({'error': 'Resume text is required. Upload a file or paste text.'}), 400
        if not job_text:
            return jsonify({'error': 'Job description is required. Paste text or upload a file.'}), 400
        
        result = run_analysis(resume_text, job_text)
        if not result:
            return jsonify({'error': 'Analysis failed. Please try again.'}), 500
        
        # Save for history (optional)
        save_analysis(current_user.id, resume_text, job_text, result)
        
        return jsonify(result)
    except Exception as e:
        logger.exception("Analyze error: %s", e)
        return jsonify({'error': str(e)}), 500


@main.route('/report/<analysis_id>')
@login_required
def download_report(analysis_id):
    """Generate and download PDF report for an analysis (by ID from history)."""
    from backend.database import get_db
    from bson import ObjectId
    from ml.report_generator import generate_pdf_report
    
    try:
        oid = ObjectId(analysis_id)
    except Exception:
        return jsonify({'error': 'Invalid analysis ID'}), 400
    db = get_db()
    doc = db.analyses.find_one({'_id': oid, 'user_id': current_user.id})
    if not doc:
        return jsonify({'error': 'Analysis not found'}), 404
    pdf_bytes = generate_pdf_report(doc.get('result', {}), doc.get('resume_text', '')[:500], doc.get('job_text', '')[:500])
    if not pdf_bytes:
        return jsonify({'error': 'Report generation failed'}), 500
    try:
        from flask import send_file
        import io
        return send_file(
            io.BytesIO(pdf_bytes),
            mimetype='application/pdf',
            as_attachment=True,
            download_name='resume_analysis_report.pdf'
        )
    except Exception as e:
        logger.exception("Report download error: %s", e)
        return jsonify({'error': str(e)}), 500


@main.route('/report', methods=['POST'])
@login_required
def report_from_result():
    """Generate PDF report from latest analysis result (JSON body)."""
    from ml.report_generator import generate_pdf_report
    from flask import send_file
    import io
    
    try:
        data = request.get_json() or {}
        result = data.get('result', data)
        resume_preview = (data.get('resume_text') or '')[:500]
        job_preview = (data.get('job_text') or '')[:500]
        pdf_bytes = generate_pdf_report(result, resume_preview, job_preview)
        if not pdf_bytes:
            return jsonify({'error': 'Report generation failed'}), 500
        return send_file(
            io.BytesIO(pdf_bytes),
            mimetype='application/pdf',
            as_attachment=True,
            download_name='resume_analysis_report.pdf'
        )
    except Exception as e:
        logger.exception("Report error: %s", e)
        return jsonify({'error': str(e)}), 500
