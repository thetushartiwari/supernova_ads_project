"""
Data Loading Module

Handles reading and basic preprocessing of ad script text files.
This is the entry point for raw data into the analysis pipeline.
"""
import re
from pathlib import Path

RAW_TXT_DIR = Path("data/raw_scripts_txt")
BRACKET_RE = re.compile(r"\([^)]*\)|\[[^\]]*\]")


def list_txt_files():
    """List all .txt script files, sorted numerically by filename."""
    if not RAW_TXT_DIR.exists():
        raise FileNotFoundError(f"{RAW_TXT_DIR} not found")
    return sorted(RAW_TXT_DIR.glob("*.txt"), key=lambda x: int(x.stem))


def read_txt(path: Path) -> str:
    """Read a text file with UTF-8 encoding."""
    return path.read_text(encoding="utf-8", errors="ignore")


def strip_brackets(text: str) -> str:
    """Remove bracketed stage directions like (selfie style) or [Miss Nova]."""
    return BRACKET_RE.sub(" ", text)


def normalize_space(text: str) -> str:
    """Normalize whitespace to single spaces."""
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def load_scripts():
    """
    Load all ad scripts from data/raw_scripts_txt/.
    
    Returns:
        List of dicts with keys: id, filename, text
    """
    scripts = []
    for f in list_txt_files():
        raw = read_txt(f)
        cleaned = strip_brackets(raw)
        cleaned = normalize_space(cleaned)
        scripts.append({
            "id": int(f.stem),
            "filename": f.name,
            "text": cleaned
        })
    return scripts

