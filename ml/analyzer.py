"""
Main analysis pipeline: skills extraction, gap, match score, recommendations.
Orchestrates text extraction, skill extractor, matching engine, career and learning modules.
Also calls AI services: improvement tips, keyword suggestions, bullet generator.
"""
import logging
from flask import has_request_context
from backend.database import get_db

from ml.skill_extractor import extract_skills_from_text
from ml.matching_engine import compute_match_score
from ml.career_recommender import recommend_roles
from ml.learning_resources import get_resources_for_skills
from backend.services.tips_service import generate_improvement_tips
from backend.services.keyword_service import get_keyword_suggestions
from backend.services.bullet_generator import generate_bullets_for_skills

logger = logging.getLogger(__name__)


def run_analysis(resume_text, job_text):
    """
    Run full analysis: extract skills, gap, ATS score, roles, resources,
    plus improvement_tips, keyword_suggestions, resume_bullets.
    """
    db = None
    if has_request_context():
        try:
            db = get_db()
        except Exception:
            pass

    resume_skills = extract_skills_from_text(resume_text, db)
    job_skills = extract_skills_from_text(job_text, db)

    job_skills_set = set(job_skills)
    resume_skills_set = set(resume_skills)
    missing_skills = list(job_skills_set - resume_skills_set)
    strength_skills = list(resume_skills_set & job_skills_set)

    match_score = compute_match_score(resume_text, job_text)

    recommended_roles = recommend_roles(resume_skills, top_n=3, db=db)
    learning_resources = get_resources_for_skills(missing_skills, max_per_skill=2)

    # AI enhancements: tips, keywords, bullets
    improvement_tips = []
    keyword_suggestions = []
    resume_bullets = []
    try:
        improvement_tips = generate_improvement_tips(
            missing_skills, job_skills, strength_skills, match_score
        )
        keyword_suggestions = get_keyword_suggestions(
            missing_skills, job_skills, resume_text
        )
        resume_bullets = generate_bullets_for_skills(missing_skills)
    except Exception as e:
        logger.warning("AI services error: %s", e)

    return {
        'match_score': match_score,
        'resume_skills': resume_skills,
        'job_skills': job_skills,
        'missing_skills': missing_skills,
        'strength_skills': strength_skills,
        'recommended_roles': recommended_roles,
        'learning_resources': learning_resources,
        'improvement_tips': improvement_tips,
        'keyword_suggestions': keyword_suggestions,
        'resume_bullets': resume_bullets,
    }
