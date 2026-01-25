"""
Text Cleaning Module

Handles canonicalization and filtering of keywords.
Maps variations of the same concept to standardized tokens (e.g., "english seekhna" → "ENGLISH_LEARNING").
"""
import re

# Hard stopwords: grammatical glue words that don't carry semantic meaning
HARD_STOPWORDS = {
    # script labels
    "hook", "body", "cta",
    
    # hindi grammar / glue
    "hai", "hain", "ho", "tha", "thi",
    "bhi", "toh", "aur", "par", "se", "mein", "main",
    "aap", "hum", "woh", "yeh", "jo", "agar", "bas",
    "kar", "kiya", "karke", "karna", "karta", "karti",
    "sakte", "sakta", "sakti",
    
    # english glue
    "the", "and", "or", "to", "of", "in", "on",
    "is", "are", "was", "were", "be", "been"
}

# Canonical phrase mapping: regex patterns to concept tokens
CANONICAL_MAP = [
    (r"english\s*(seekh\w*)", "ENGLISH_LEARNING"),
    (r"english\s*(bol\w*)", "SPOKEN_ENGLISH"),
    (r"(baat\s*karke|baat\s*kar|practice)", "SPEAKING_PRACTICE"),
    (r"(ai\s*teacher|teacher)", "AI_TEACHER"),
    (r"hindi\s*mein", "HINDI_FIRST"),
    (r"(10\s*minute|15\s*minute|minute)", "TIME_COMMITMENT"),
    (r"(9\s*rupay|nine\s*rupees|₹9)", "LOW_PRICE"),
    (r"(download|try)", "LOW_FRICTION_ACTION"),
]


def apply_canonical_mapping(text: str) -> str:
    """
    Apply canonical mapping to normalize variations of the same concept.
    
    Example:
        "english seekhna" → "ENGLISH_LEARNING"
        "english bolna" → "SPOKEN_ENGLISH"
    """
    text = text.lower()
    for pattern, replacement in CANONICAL_MAP:
        text = re.sub(pattern, replacement, text)
    return text


def is_semantic_noise(keyword: str) -> bool:
    """
    Check if a keyword is semantic noise (too short, numeric, or pure stopwords).
    
    Returns:
        True if keyword should be filtered out
    """
    k = keyword.lower().strip()

    # too short
    if len(k) < 3:
        return True

    # numeric only
    if k.isdigit():
        return True

    # pure stopwords
    words = k.split()
    if all(w in HARD_STOPWORDS for w in words):
        return True

    return False


def is_valid_keyword(keyword: str) -> bool:
    """
    Validate that a keyword is a canonical concept token.
    
    Valid tokens are:
        - Uppercase
        - Contain underscores
        - No spaces
    
    Example:
        "ENGLISH_LEARNING" → True
        "english seekhna" → False
    """
    return (
        keyword.isupper()
        and "_" in keyword
        and " " not in keyword
    )


def clean_for_phrases(text: str) -> str:
    """
    Clean text specifically for phrase extraction (preserves more content than keyword cleaning).
    
    Removes:
        - Bracketed stage directions
        - Punctuation (except preserves Hindi characters)
    """
    if not isinstance(text, str):
        return ""

    text = text.lower()

    # remove bracketed stage directions
    text = re.sub(r"\([^)]*\)", " ", text)

    # remove extra punctuation but keep words and Hindi characters
    text = re.sub(r"[^a-z0-9\u0900-\u097F\s]", " ", text)

    # normalize spaces
    text = re.sub(r"\s+", " ", text).strip()

    return text

