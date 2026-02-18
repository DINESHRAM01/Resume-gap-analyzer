"""
Career recommendation: map skill profile to job roles.
Returns top N suitable roles based on skill overlap with DB roles.
"""
import logging
from ml.skill_extractor import get_skills_ontology

logger = logging.getLogger(__name__)


def get_job_roles(db=None):
    """Load job roles (title + skills) from DB or default list."""
    if db is not None:
        try:
            roles = list(db.job_roles.find({}))
            if roles:
                return [{'title': r['title'], 'skills': r.get('skills', [])} for r in roles]
        except Exception as e:
            logger.warning("Could not load job roles from DB: %s", e)
    # Default roles with representative skills
    return [
        {'title': 'Data Scientist', 'skills': ['python', 'machine learning', 'sql', 'statistics', 'data analysis']},
        {'title': 'Backend Developer', 'skills': ['python', 'java', 'sql', 'rest api', 'docker', 'linux']},
        {'title': 'Frontend Developer', 'skills': ['javascript', 'react', 'html', 'css', 'typescript']},
        {'title': 'Full Stack Developer', 'skills': ['javascript', 'python', 'react', 'node.js', 'sql']},
        {'title': 'DevOps Engineer', 'skills': ['docker', 'kubernetes', 'aws', 'linux', 'ci/cd']},
        {'title': 'ML Engineer', 'skills': ['python', 'machine learning', 'tensorflow', 'pytorch', 'nlp']},
    ]


def recommend_roles(user_skills, top_n=3, db=None):
    """
    Recommend top N job roles based on user skill set.
    user_skills: list of skill strings
    Returns list of dicts: {title, match_count, skills_matched, total_skills}.
    """
    if not user_skills:
        user_skills = []
    user_set = set(s.lower() for s in user_skills)
    roles = get_job_roles(db)
    scored = []
    for role in roles:
        role_skills = [s.lower() for s in role.get('skills', [])]
        if not role_skills:
            continue
        matched = user_set & set(role_skills)
        score = len(matched) / len(role_skills) if role_skills else 0
        readiness_percent = round(score * 100, 1)
        scored.append({
            'title': role['title'],
            'match_count': len(matched),
            'skills_matched': list(matched),
            'total_skills': len(role_skills),
            'score': readiness_percent,
            'readiness_score': readiness_percent,  # alias for UI
        })
    scored.sort(key=lambda x: (x['match_count'], x['score']), reverse=True)
    return scored[:top_n]
