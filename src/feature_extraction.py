"""
Feature Extraction Module

Extracts n-grams (1-3 word sequences) from text using scikit-learn's CountVectorizer.
This is a classical NLP approach for small datasets - no ML models required.
"""
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer


def extract_raw_ngrams(texts):
    """
    Extract raw n-grams (1-3 words) without canonicalization.
    Used for section-wise raw keyword analysis.
    
    Args:
        texts: List of text strings
        
    Returns:
        DataFrame with columns: keyword, doc_count
    """
    texts = [t for t in texts if isinstance(t, str) and t.strip()]

    if not texts:
        return pd.DataFrame(columns=["keyword", "doc_count"])

    vect = CountVectorizer(
        ngram_range=(1, 3),
        lowercase=True,
        token_pattern=r"(?u)\b[\w₹]+\b",
        min_df=1
    )

    X = vect.fit_transform(texts)
    terms = vect.get_feature_names_out()
    doc_counts = (X > 0).sum(axis=0).A1

    return pd.DataFrame({
        "keyword": terms,
        "doc_count": doc_counts
    })


def extract_clean_ngrams(scripts, ngram_range=(1, 2)):
    """
    Extract cleaned n-grams (1-2 words) for canonical keyword analysis.
    Uses binary presence (not frequency) to focus on document-level patterns.
    
    Args:
        scripts: List of dicts with 'text' key
        ngram_range: Tuple of (min_n, max_n) for n-gram extraction
        
    Returns:
        DataFrame with columns: keyword, doc_count
    """
    texts = [s["text"] for s in scripts]
    vect = CountVectorizer(
        ngram_range=ngram_range,
        binary=True,
        token_pattern=r"(?u)\b\w[\w_]*\b"
    )
    X = vect.fit_transform(texts)
    terms = vect.get_feature_names_out()
    freqs = X.sum(axis=0).A1

    df = pd.DataFrame({
        "keyword": terms,
        "doc_count": freqs
    }).sort_values("doc_count", ascending=False)

    return df


def extract_phrase_ngrams(texts, ngram_range=(2, 4), min_df=2, max_df=0.8):
    """
    Extract phrase n-grams (2-4 words) for phrase analysis.
    Filters out overly rare (min_df) and overly common (max_df) phrases.
    
    Args:
        texts: List of cleaned text strings
        ngram_range: Tuple of (min_n, max_n) for phrase length
        min_df: Minimum document frequency (must appear in ≥N scripts)
        max_df: Maximum document frequency (filters overly generic phrases)
        
    Returns:
        DataFrame with columns: phrase, total_count
    """
    from text_cleaning import clean_for_phrases
    
    cleaned = [clean_for_phrases(t) for t in texts if isinstance(t, str)]

    vect = CountVectorizer(
        ngram_range=ngram_range,
        min_df=min_df,
        max_df=max_df
    )

    X = vect.fit_transform(cleaned)
    features = vect.get_feature_names_out()
    counts = X.sum(axis=0).A1

    return pd.DataFrame({
        "phrase": features,
        "total_count": counts
    }).sort_values("total_count", ascending=False)

