"""
NLP preprocessing: tokenization, lowercasing, stopwords, normalization.
Uses NLTK and optional spaCy for consistent pipeline.
"""
import re
import logging

logger = logging.getLogger(__name__)

# Lazy init NLTK data
_nltk_ready = False


def _ensure_nltk():
    global _nltk_ready
    if _nltk_ready:
        return
    try:
        import nltk
        nltk.download('punkt', quiet=True)
        nltk.download('stopwords', quiet=True)
        nltk.download('wordnet', quiet=True)
        _nltk_ready = True
    except Exception as e:
        logger.warning("NLTK init: %s", e)


def normalize_text(text):
    """Lowercase, remove extra spaces, basic cleanup."""
    if not text or not isinstance(text, str):
        return ''
    text = text.lower().strip()
    text = re.sub(r'\s+', ' ', text)
    return text


def tokenize_words(text):
    """Tokenize into words (NLTK word_tokenize)."""
    _ensure_nltk()
    import nltk
    text = normalize_text(text)
    if not text:
        return []
    return nltk.word_tokenize(text)


def remove_stopwords(tokens):
    """Remove English stopwords."""
    _ensure_nltk()
    import nltk
    try:
        stop = set(nltk.corpus.stopwords.words('english'))
    except Exception:
        stop = {'a', 'an', 'the', 'is', 'are', 'was', 'were', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for'}
    return [t for t in tokens if t not in stop and len(t) > 1]


def extract_ngrams(tokens, n=2):
    """Return n-grams (e.g. bigrams) from token list."""
    if n <= 1 or len(tokens) < n:
        return tokens if n == 1 else []
    return [' '.join(tokens[i:i + n]) for i in range(len(tokens) - n + 1)]


def preprocess_for_skills(text):
    """
    Full pipeline for skill extraction: normalize, tokenize, remove stopwords,
    keep words and bigrams. Returns list of terms (words + bigrams).
    """
    tokens = tokenize_words(text)
    tokens = remove_stopwords(tokens)
    words = [t for t in tokens if t.isalnum() or '_' in t]
    bigrams = extract_ngrams(tokens, 2)
    return words + bigrams
