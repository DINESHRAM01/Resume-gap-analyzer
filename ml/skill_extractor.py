"""
Skill extraction using predefined ontology + NER/keyword matching.
Loads skills from DB or fallback list; matches against preprocessed text.
"""
import logging
from ml.preprocess import preprocess_for_skills, normalize_text

logger = logging.getLogger(__name__)

# Fallback skills ontology when DB is empty
DEFAULT_SKILLS = [
    'python', 'java', 'javascript', 'react', 'node.js', 'sql', 'mongodb', 'aws', 'docker', 'kubernetes',
    'machine learning', 'deep learning', 'nlp', 'data analysis', 'tensorflow', 'pytorch', 'scikit-learn',
    'excel', 'power bi', 'tableau', 'project management', 'agile', 'scrum', 'jira', 'git', 'rest api',
    'html', 'css', 'typescript', 'angular', 'vue', 'flask', 'django', 'fastapi', 'linux', 'ci/cd',
    'communication', 'leadership', 'problem solving', 'teamwork', 'analytical skills', 'presentation',
]


def get_skills_ontology(db=None):
    """Load skills list from DB or return default."""
    if db is not None:
        try:
            skills = list(db.skills.find({}, {'name': 1}))
            if skills:
                return [s['name'].lower() for s in skills]
        except Exception as e:
            logger.warning("Could not load skills from DB: %s", e)
    return DEFAULT_SKILLS


def extract_skills_from_text(text, db=None):
    """
    Extract skills present in text using ontology matching.
    Returns list of matched skill strings (lowercase).
    """
    if not text:
        return []
    ontology = get_skills_ontology(db)
    terms = preprocess_for_skills(text)
    text_lower = normalize_text(text)
    matched = set()
    # Prefer longer phrases first
    for skill in sorted(ontology, key=len, reverse=True):
        if not skill:
            continue
        if skill in text_lower:
            matched.add(skill)
        elif skill in terms:
            matched.add(skill)
        else:
            # multi-word skill as phrase
            if skill.replace(' ', '') in text_lower.replace(' ', ''):
                matched.add(skill)
    return list(matched)
