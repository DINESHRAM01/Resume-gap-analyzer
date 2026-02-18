"""
Keyword Optimization Engine.
Identifies keywords missing from resume and suggests where to insert them.
"""
import logging
from typing import List, Dict, Any

logger = logging.getLogger(__name__)

# Resume sections we suggest inserting keywords into
SECTIONS = ['skills', 'summary', 'experience', 'education']


def get_keyword_suggestions(
    missing_skills: List[str],
    job_skills: List[str],
    resume_text: str,
) -> List[Dict[str, Any]]:
    """
    Identify missing keywords and suggest which section to add them to.
    Returns list of { keyword, suggest_section, reason }.
    """
    suggestions = []
    try:
        resume_lower = (resume_text or '').lower()
        # Prioritize job skills that are missing
        missing_set = set(s.lower() for s in missing_skills)
        job_set = set(s.lower() for s in job_skills)
        keywords_to_suggest = list(missing_set & job_set) if job_set else list(missing_set)
        if not keywords_to_suggest:
            keywords_to_suggest = missing_skills[:15]

        for kw in keywords_to_suggest[:12]:
            kw_lower = kw.lower()
            if kw_lower in resume_lower:
                continue
            # Suggest section: multi-word often fits in Skills; tools/tech in Skills; soft in Summary
            if ' ' in kw or kw in ['python', 'java', 'javascript', 'sql', 'docker', 'aws', 'react', 'node.js']:
                section = 'skills'
                reason = 'Add to Skills or Technical Competencies section.'
            elif kw in ['communication', 'leadership', 'problem solving', 'teamwork', 'agile', 'scrum']:
                section = 'summary'
                reason = 'Mention in your Summary or Profile to highlight soft skills.'
            else:
                section = 'experience'
                reason = 'Weave into bullet points under relevant roles where applicable.'
            suggestions.append({
                'keyword': kw,
                'suggest_section': section,
                'reason': reason,
            })
    except Exception as e:
        logger.warning("Keyword suggestions error: %s", e)
    return suggestions
