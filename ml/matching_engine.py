"""
ML matching engine: TF-IDF vectorization + cosine similarity.
Computes ATS-style match score between resume and job description.
"""
import logging
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

logger = logging.getLogger(__name__)


def compute_match_score(resume_text, job_text):
    """
    Compute ATS-style match percentage (0-100) using TF-IDF and cosine similarity.
    resume_text: full resume text
    job_text: full job description text
    Returns float in [0, 100].
    """
    if not resume_text or not job_text:
        return 0.0
    try:
        vectorizer = TfidfVectorizer(
            max_features=5000,
            ngram_range=(1, 2),
            stop_words='english',
            lowercase=True,
            min_df=1,
        )
        corpus = [resume_text, job_text]
        matrix = vectorizer.fit_transform(corpus)
        sim = cosine_similarity(matrix[0:1], matrix[1:2])[0][0]
        # Scale to 0-100
        return round(float(min(max(sim * 100, 0), 100)), 2)
    except Exception as e:
        logger.warning("Match score computation failed: %s", e)
        return 0.0
