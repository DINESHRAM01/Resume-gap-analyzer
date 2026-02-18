"""
Unit tests for ML module: preprocessing, skill extraction, matching engine.
"""
import pytest


def test_normalize_text():
    from ml.preprocess import normalize_text
    assert normalize_text('  Hello   World  ') == 'hello world'
    assert normalize_text('') == ''
    assert normalize_text(None) == ''


def test_preprocess_for_skills():
    from ml.preprocess import preprocess_for_skills
    terms = preprocess_for_skills('Python and machine learning are great.')
    assert 'python' in terms or 'machine' in terms or 'learning' in terms


def test_skill_extraction():
    from ml.skill_extractor import extract_skills_from_text
    text = 'I know Python, JavaScript, and machine learning.'
    skills = extract_skills_from_text(text, db=None)
    assert len(skills) >= 1
    assert 'python' in skills or 'machine learning' in skills


def test_match_score():
    from ml.matching_engine import compute_match_score
    resume = 'Python developer with Flask and REST API experience.'
    job = 'We need Python, Flask, and REST API skills.'
    score = compute_match_score(resume, job)
    assert 0 <= score <= 100
    assert score > 30  # Should have reasonable overlap


def test_match_score_empty():
    from ml.matching_engine import compute_match_score
    assert compute_match_score('', 'job') == 0.0
    assert compute_match_score('resume', '') == 0.0


def test_career_recommendations():
    from ml.career_recommender import recommend_roles
    roles = recommend_roles(['python', 'machine learning', 'sql'], top_n=3, db=None)
    assert len(roles) <= 3
    if roles:
        assert 'title' in roles[0]
        assert 'score' in roles[0]


def test_learning_resources():
    from ml.learning_resources import get_resources_for_skills
    res = get_resources_for_skills(['python', 'docker'])
    assert isinstance(res, list)
    for r in res:
        assert 'skill' in r
        assert 'url' in r
