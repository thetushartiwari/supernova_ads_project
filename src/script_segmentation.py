"""
Script Segmentation Module

Segments ad scripts into HOOK, BODY, and CTA sections.
This is a critical preprocessing step that enables section-wise analysis.
"""
import os
import pandas as pd
import re
from pathlib import Path

RAW_DIR = Path("data/raw_scripts_txt")
OUT_FILE = Path("output/step2_segmented_scripts.csv")


def clean_line(line: str) -> str:
    """Remove brackets like (selfie style), (Miss Nova), but keep main text."""
    return re.sub(r"\([^)]*\)", "", line).strip()


def segment_script(text: str):
    """
    Segments text based on HOOK:, BODY:, CTA: headers.
    
    Handles:
        - blank lines
        - content starting next line
        - CTA appearing early
        - any order of sections
    
    Returns:
        Tuple of (hook_text, body_text, cta_text)
    """
    sections = {"hook": [], "body": [], "cta": []}
    current = None

    lines = text.split("\n")

    for line in lines:
        stripped = line.strip()

        # Detect headers
        if stripped.upper().startswith("HOOK:"):
            current = "hook"
            content = stripped[5:].strip()
            if content:
                sections[current].append(clean_line(content))
            continue

        if stripped.upper().startswith("BODY:"):
            current = "body"
            content = stripped[5:].strip()
            if content:
                sections[current].append(clean_line(content))
            continue

        if stripped.upper().startswith("CTA:"):
            current = "cta"
            content = stripped[4:].strip()
            if content:
                sections[current].append(clean_line(content))
            continue

        # Regular lines
        if current and stripped:
            sections[current].append(clean_line(stripped))

    return (
        " ".join(sections["hook"]),
        " ".join(sections["body"]),
        " ".join(sections["cta"]),
    )


def segment_all_scripts():
    """
    Segment all scripts and save to CSV.
    
    Output:
        output/step2_segmented_scripts.csv with columns: id, script_text, hook, body, cta
    """
    rows = []

    for filename in sorted(RAW_DIR.glob("*.txt"), key=lambda x: int(x.stem)):
        script_id = filename.stem
        text = filename.read_text(encoding="utf-8", errors="ignore")

        hook, body, cta = segment_script(text)

        rows.append({
            "id": script_id,
            "script_text": text,
            "hook": hook,
            "body": body,
            "cta": cta
        })

    df = pd.DataFrame(rows)
    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT_FILE, index=False, encoding="utf-8")
    print(f"Segmented scripts -> {OUT_FILE}")
    return df


def load_segmented_scripts():
    """Load the segmented scripts CSV."""
    if not OUT_FILE.exists():
        raise FileNotFoundError(
            f"{OUT_FILE} not found. Run segment_all_scripts() first."
        )
    return pd.read_csv(OUT_FILE)

