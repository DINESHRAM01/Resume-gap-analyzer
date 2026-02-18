"""
PDF report generator for analysis results.
Uses ReportLab for PDF creation.
"""
import io
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


def generate_pdf_report(result, resume_preview='', job_preview=''):
    """
    Generate PDF report from analysis result dict.
    result: dict with match_score, resume_skills, job_skills, missing_skills,
            strength_skills, recommended_roles, learning_resources.
    Returns bytes or None on error.
    """
    try:
        from reportlab.lib import colors
        from reportlab.lib.pagesizes import A4
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from reportlab.lib.units import inch
        from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
    except ImportError as e:
        logger.warning("ReportLab not available: %s", e)
        return None
    
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4, rightMargin=50, leftMargin=50, topMargin=50, bottomMargin=50)
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=18,
        spaceAfter=12,
    )
    h2_style = ParagraphStyle(
        'CustomH2',
        parent=styles['Heading2'],
        fontSize=14,
        spaceAfter=8,
    )
    story = []
    
    story.append(Paragraph('Resume Analysis Report', title_style))
    story.append(Paragraph(f'Generated on {datetime.utcnow().strftime("%Y-%m-%d %H:%M UTC")}', styles['Normal']))
    story.append(Spacer(1, 0.3 * inch))
    
    match_score = result.get('match_score', 0)
    story.append(Paragraph('ATS Match Score', h2_style))
    story.append(Paragraph(f'<b>{match_score}%</b>', styles['Normal']))
    story.append(Spacer(1, 0.2 * inch))
    
    story.append(Paragraph('Skills in Resume', h2_style))
    resume_skills = result.get('resume_skills', [])
    story.append(Paragraph(', '.join(resume_skills) if resume_skills else 'None detected', styles['Normal']))
    story.append(Spacer(1, 0.2 * inch))
    
    story.append(Paragraph('Skills in Job Description', h2_style))
    job_skills = result.get('job_skills', [])
    story.append(Paragraph(', '.join(job_skills) if job_skills else 'None detected', styles['Normal']))
    story.append(Spacer(1, 0.2 * inch))
    
    story.append(Paragraph('Your Strengths (Matching Skills)', h2_style))
    strength = result.get('strength_skills', [])
    story.append(Paragraph(', '.join(strength) if strength else 'None', styles['Normal']))
    story.append(Spacer(1, 0.2 * inch))
    
    story.append(Paragraph('Missing Skills to Develop', h2_style))
    missing = result.get('missing_skills', [])
    story.append(Paragraph(', '.join(missing) if missing else 'None', styles['Normal']))
    story.append(Spacer(1, 0.2 * inch))
    
    story.append(Paragraph('Recommended Job Roles', h2_style))
    roles = result.get('recommended_roles', [])
    for r in roles[:5]:
        story.append(Paragraph(f"• {r.get('title', '')} (match: {r.get('score', 0)}%)", styles['Normal']))
    if not roles:
        story.append(Paragraph('No roles computed.', styles['Normal']))
    story.append(Spacer(1, 0.2 * inch))
    
    story.append(Paragraph('Learning Resources', h2_style))
    resources = result.get('learning_resources', [])
    for res in resources[:10]:
        story.append(Paragraph(
            f"• {res.get('skill', '')}: <a href=\"{res.get('url', '')}\">{res.get('title', '')}</a> ({res.get('source', '')})",
            styles['Normal']
        ))
    if not resources:
        story.append(Paragraph('No resources for missing skills.', styles['Normal']))
    story.append(Spacer(1, 0.2 * inch))

    # Improvement tips
    tips = result.get('improvement_tips', [])
    if tips:
        story.append(Paragraph('Resume Improvement Tips', h2_style))
        for t in tips[:8]:
            story.append(Paragraph(f"<b>{t.get('category', '')}:</b> {t.get('tip', '')}", styles['Normal']))
        story.append(Spacer(1, 0.2 * inch))

    # Keyword suggestions
    kw_suggestions = result.get('keyword_suggestions', [])
    if kw_suggestions:
        story.append(Paragraph('Keyword Optimization', h2_style))
        for kw in kw_suggestions[:10]:
            story.append(Paragraph(
                f"• Add \"{kw.get('keyword', '')}\" → {kw.get('suggest_section', '')}: {kw.get('reason', '')}",
                styles['Normal']
            ))
        story.append(Spacer(1, 0.2 * inch))

    # Resume bullets
    bullets = result.get('resume_bullets', [])
    if bullets:
        story.append(Paragraph('Suggested Bullet Points (Missing Skills)', h2_style))
        for b in bullets[:8]:
            story.append(Paragraph(f"• [{b.get('skill', '')}] {b.get('bullet', '')}", styles['Normal']))

    doc.build(story)
    return buffer.getvalue()
