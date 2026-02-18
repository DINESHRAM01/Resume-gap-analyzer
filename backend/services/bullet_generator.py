"""
Smart Resume Bullet Generator.
Generates ready-to-use bullet points for missing skills (experience-style).
"""
import logging
import random
from typing import List, Dict, Any

logger = logging.getLogger(__name__)

# Templates: {skill_keyword: list of bullet templates with {skill} placeholder}
BULLET_TEMPLATES = {
    'python': [
        'Developed and maintained applications using {skill} to improve system efficiency.',
        'Used {skill} for data processing and automation tasks.',
    ],
    'machine learning': [
        'Built ML models using {skill} to drive business insights.',
        'Applied {skill} techniques for predictive analytics.',
    ],
    'sql': [
        'Wrote and optimized {skill} queries for reporting and data analysis.',
        'Used {skill} for database design and performance tuning.',
    ],
    'javascript': [
        'Developed front-end features using {skill} and modern frameworks.',
        'Built interactive UIs with {skill}.',
    ],
    'react': [
        'Built user interfaces with {skill} and state management.',
        'Developed reusable components using {skill}.',
    ],
    'docker': [
        'Containerized applications with {skill} for consistent deployments.',
        'Used {skill} for local development and CI/CD pipelines.',
    ],
    'aws': [
        'Deployed and managed cloud infrastructure on {skill}.',
        'Used {skill} services for scaling and monitoring.',
    ],
    'rest api': [
        'Designed and implemented {skill} for internal and external integrations.',
        'Built and documented {skill} for microservices.',
    ],
    'agile': [
        'Worked in {skill} teams with sprints and retrospectives.',
        'Participated in {skill} ceremonies and backlog grooming.',
    ],
    'git': [
        'Used {skill} for version control and collaborative workflows.',
        'Managed codebase with {skill} and branching strategies.',
    ],
    'nlp': [
        'Applied {skill} techniques for text analysis and classification.',
        'Used {skill} in production pipelines for language processing.',
    ],
    'data analysis': [
        'Performed {skill} to support decision-making and reporting.',
        'Used {skill} and visualization to communicate insights.',
    ],
}


def _get_templates_for_skill(skill: str) -> List[str]:
    """Return templates for a skill (exact or partial match)."""
    skill_lower = skill.lower()
    for key, templates in BULLET_TEMPLATES.items():
        if key in skill_lower or skill_lower in key:
            return templates
    # Generic
    return [
        'Applied {skill} in project work to achieve measurable outcomes.',
        'Used {skill} to support team and project goals.',
    ]


def generate_bullets_for_skills(missing_skills: List[str]) -> List[Dict[str, str]]:
    """
    Generate ready-to-use bullet points for each missing skill.
    Returns list of { skill, bullet }.
    """
    result = []
    try:
        for skill in (missing_skills or [])[:10]:
            templates = _get_templates_for_skill(skill)
            template = random.choice(templates)
            bullet = template.format(skill=skill)
            result.append({
                'skill': skill,
                'bullet': bullet,
            })
    except Exception as e:
        logger.warning("Bullet generator error: %s", e)
    return result
