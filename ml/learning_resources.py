"""
Learning resources: curated links (YouTube, Coursera, Udemy) per skill.
Returns list of {skill, title, url, source} for missing skills.
"""
import logging

logger = logging.getLogger(__name__)

# Curated learning resources by skill/keyword
RESOURCES = {
    'python': [
        {'title': 'Python for Everybody', 'url': 'https://www.coursera.org/specializations/python', 'source': 'Coursera'},
        {'title': 'Learn Python - Full Course', 'url': 'https://www.youtube.com/watch?v=rfscVS0vtbw', 'source': 'YouTube'},
    ],
    'javascript': [
        {'title': 'JavaScript Tutorial', 'url': 'https://www.udemy.com/topic/javascript/', 'source': 'Udemy'},
        {'title': 'JavaScript Full Course', 'url': 'https://www.youtube.com/watch?v=W6NZfCO5SIk', 'source': 'YouTube'},
    ],
    'react': [
        {'title': 'React - The Complete Guide', 'url': 'https://www.udemy.com/course/react-the-complete-guide/', 'source': 'Udemy'},
        {'title': 'React Full Course', 'url': 'https://www.youtube.com/watch?v=SqcY0GlETpg', 'source': 'YouTube'},
    ],
    'machine learning': [
        {'title': 'Machine Learning by Andrew Ng', 'url': 'https://www.coursera.org/learn/machine-learning', 'source': 'Coursera'},
        {'title': 'ML for Beginners', 'url': 'https://www.youtube.com/watch?v=ukzFI9rgwfU', 'source': 'YouTube'},
    ],
    'sql': [
        {'title': 'SQL for Data Science', 'url': 'https://www.coursera.org/learn/sql-for-data-science', 'source': 'Coursera'},
        {'title': 'SQL Tutorial', 'url': 'https://www.youtube.com/watch?v=HXV3zeQKqGY', 'source': 'YouTube'},
    ],
    'docker': [
        {'title': 'Docker Mastery', 'url': 'https://www.udemy.com/course/docker-mastery/', 'source': 'Udemy'},
        {'title': 'Docker Tutorial', 'url': 'https://www.youtube.com/watch?v=3c-iBn73dDE', 'source': 'YouTube'},
    ],
    'aws': [
        {'title': 'AWS Fundamentals', 'url': 'https://www.coursera.org/specializations/aws-fundamentals', 'source': 'Coursera'},
        {'title': 'AWS Tutorial', 'url': 'https://www.youtube.com/watch?v=ulprqHHWlng', 'source': 'YouTube'},
    ],
    'git': [
        {'title': 'Git & GitHub Crash Course', 'url': 'https://www.youtube.com/watch?v=RGOj5yH7evk', 'source': 'YouTube'},
    ],
    'nlp': [
        {'title': 'Natural Language Processing', 'url': 'https://www.coursera.org/specializations/natural-language-processing', 'source': 'Coursera'},
    ],
    'agile': [
        {'title': 'Agile and Scrum', 'url': 'https://www.coursera.org/learn/agile-development', 'source': 'Coursera'},
    ],
    'data analysis': [
        {'title': 'Data Analysis with Python', 'url': 'https://www.coursera.org/learn/data-analysis-with-python', 'source': 'Coursera'},
    ],
    'rest api': [
        {'title': 'REST API Tutorial', 'url': 'https://www.youtube.com/watch?v=Q-BpqyOT3a8', 'source': 'YouTube'},
    ],
    'kubernetes': [
        {'title': 'Kubernetes for Developers', 'url': 'https://www.udemy.com/course/kubernetes-for-developers/', 'source': 'Udemy'},
    ],
    'node.js': [
        {'title': 'Node.js Full Course', 'url': 'https://www.youtube.com/watch?v=Oe421EPjeBE', 'source': 'YouTube'},
    ],
    'flask': [
        {'title': 'Flask Tutorial', 'url': 'https://www.youtube.com/watch?v=Z1RJmh_OqeA', 'source': 'YouTube'},
    ],
    'django': [
        {'title': 'Django for Everybody', 'url': 'https://www.coursera.org/specializations/django', 'source': 'Coursera'},
    ],
}


def get_resources_for_skills(skills, max_per_skill=2):
    """
    Get learning resources for a list of skills.
    Returns list of {skill, title, url, source}.
    """
    result = []
    seen_urls = set()
    for skill in (skills or []):
        key = skill.lower().strip()
        if not key:
            continue
        # Exact match first
        items = RESOURCES.get(key, [])
        # Then try partial (e.g. "machine learning" for "ml")
        if not items:
            for k, v in RESOURCES.items():
                if k in key or key in k:
                    items = v
                    break
        for item in items[:max_per_skill]:
            url = item.get('url')
            if url and url not in seen_urls:
                seen_urls.add(url)
                result.append({
                    'skill': skill,
                    'title': item.get('title', ''),
                    'url': url,
                    'source': item.get('source', ''),
                })
    return result
