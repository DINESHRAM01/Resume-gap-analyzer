"""
Resume Improvement Tips Generator.
Analyzes missing skills and JD keywords to produce textual improvement suggestions.
"""
import logging
from typing import List, Dict, Any

logger = logging.getLogger(__name__)


def generate_improvement_tips(
    missing_skills: List[str],
    job_skills: List[str],
    strength_skills: List[str],
    match_score: float,
) -> List[Dict[str, str]]:
    """
    Generate actionable resume improvement tips based on skill gap and JD.
    Returns list of dicts with 'category' and 'tip' (or 'title' + 'suggestion').
    """
    tips = []
    try:
        # Tip 1: Overall match
        if match_score < 50:
            tips.append({
                'category': 'Overall',
                'tip': 'Your ATS match score is below 50%. Focus on adding more job-relevant keywords '
                       'in your Skills and Experience sections to improve visibility.',
            })
        elif match_score < 75:
            tips.append({
                'category': 'Overall',
                'tip': 'You have a moderate match. Highlight your matching skills more prominently '
                       'and add a few missing keywords to reach the 75%+ range.',
            })
        else:
            tips.append({
                'category': 'Overall',
                'tip': 'Strong match. Keep your resume concise and ensure key achievements are quantified.',
            })

        # Tip 2: Missing skills
        if missing_skills:
            top_missing = missing_skills[:5]
            tips.append({
                'category': 'Missing Skills',
                'tip': f'The job description emphasizes these skills you haven\'t listed: '
                       f'{", ".join(top_missing)}. Consider adding them to your Skills section or '
                       f'mentioning relevant experience that demonstrates them.',
            })

        # Tip 3: Strength emphasis
        if strength_skills:
            tips.append({
                'category': 'Strengths',
                'tip': f'You already match on: {", ".join(strength_skills[:8])}. '
                       f'Lead with these in your summary and bullet points to pass ATS filters.',
            })

        # Tip 4: Keyword density
        if job_skills and missing_skills:
            tips.append({
                'category': 'Keyword Optimization',
                'tip': 'Use the exact phrases from the job description where they fit naturally—'
                       'especially in your Skills and the first bullet of each role.',
            })

        # Tip 5: Section order
        tips.append({
            'category': 'Structure',
            'tip': 'Place your strongest matching skills near the top. Consider a "Key Skills" or '
                   '"Core Competencies" section right after your contact info.',
        })

    except Exception as e:
        logger.warning("Tips generation error: %s", e)
        tips.append({
            'category': 'General',
            'tip': 'Review the job description and align your resume sections to mirror its language.',
        })
    return tips
