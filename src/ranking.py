"""
Ranking Module

Ranks and categorizes keywords/phrases by importance using document frequency.
Implements tiering system (A/B/C) based on how many scripts contain each term.
"""
import pandas as pd
from text_cleaning import (
    apply_canonical_mapping,
    is_semantic_noise,
    is_valid_keyword
)


def rank_keywords(df: pd.DataFrame, total_scripts: int, section: str = "overall"):
    """
    Rank keywords by document frequency and assign tiers.
    
    Process:
        1. Canonicalize keywords (map variations to concept tokens)
        2. Filter out noise and invalid keywords
        3. Aggregate by keyword (sum document counts)
        4. Calculate percentage of scripts containing keyword
        5. Assign tiers (A: ≥70%, B: ≥40%, C: <40%)
        6. Rank by document count
    
    Args:
        df: DataFrame with columns: keyword, doc_count
        total_scripts: Total number of scripts analyzed
        section: Section name (e.g., "hook", "body", "cta", "overall")
        
    Returns:
        DataFrame with columns: keyword, doc_count, percent_of_scripts, tier, section, rank
    """
    df = df.copy()

    # canonicalize
    df["keyword"] = df["keyword"].astype(str)
    df["keyword"] = df["keyword"].apply(apply_canonical_mapping)

    # remove hard stopwords & noise
    df = df[~df["keyword"].apply(is_semantic_noise)]

    # keep only concept-valid keywords
    df = df[df["keyword"].apply(is_valid_keyword)]

    # recompute stats after cleaning
    df = df.groupby("keyword", as_index=False)["doc_count"].sum()

    df["percent_of_scripts"] = (df["doc_count"] / total_scripts) * 100

    # tiering
    def tier(p):
        if p >= 70:
            return "A"
        elif p >= 40:
            return "B"
        else:
            return "C"

    df["tier"] = df["percent_of_scripts"].apply(tier)
    df["section"] = section

    df = df.sort_values("doc_count", ascending=False)
    df["rank"] = df["doc_count"].rank(method="dense", ascending=False).astype(int)

    return df.reset_index(drop=True)


def rank_phrases(df: pd.DataFrame, total_scripts: int, section: str):
    """
    Rank phrases by document frequency.
    
    Args:
        df: DataFrame with columns: phrase, total_count
        total_scripts: Total number of scripts analyzed
        section: Section name (e.g., "hook", "body", "cta")
        
    Returns:
        DataFrame with columns: phrase, total_count, percent_of_scripts, section, rank
    """
    df = df.copy()

    df["percent_of_scripts"] = (df["total_count"] / total_scripts) * 100
    df["section"] = section

    df = df.sort_values("percent_of_scripts", ascending=False)
    df["rank"] = range(1, len(df) + 1)

    return df

