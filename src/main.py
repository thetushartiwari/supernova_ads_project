"""
Supernova Ads Analysis - Main Entry Point

A classical NLP analysis pipeline for extracting insights from 23 ad scripts.
Analyzes ad copy patterns using n-gram extraction and document frequency ranking.

Usage:
    python src/main.py --segment          # Segment scripts into hook/body/cta
    python src/main.py --keywords         # Extract overall cleaned keywords
    python src/main.py --raw-keywords     # Extract raw keywords by section
    python src/main.py --phrases          # Extract phrases by section
    python src/main.py --all              # Run all analyses
"""
import os
import argparse
import pandas as pd
from pathlib import Path

from data_loading import load_scripts
from script_segmentation import segment_all_scripts, load_segmented_scripts
from feature_extraction import extract_raw_ngrams, extract_clean_ngrams, extract_phrase_ngrams
from ranking import rank_keywords, rank_phrases


OUTPUT_DIR = Path("output")
OUTPUT_DIR.mkdir(exist_ok=True)
OUTPUT_DIR.joinpath("ngram_data").mkdir(exist_ok=True)


def run_segmentation():
    """Step 1: Segment scripts into hook/body/cta sections."""
    print("=" * 60)
    print("STEP 1: Segmenting scripts into HOOK, BODY, CTA...")
    print("=" * 60)
    segment_all_scripts()
    print("Segmentation complete\n")


def run_overall_keywords():
    """Step 2: Extract and rank overall cleaned keywords."""
    print("=" * 60)
    print("STEP 2: Extracting overall cleaned keywords...")
    print("=" * 60)
    
    print("Loading scripts...")
    scripts = load_scripts()
    
    print("Extracting n-grams...")
    ngram_df = extract_clean_ngrams(scripts)
    
    ngram_df.to_csv(OUTPUT_DIR / "ngram_data" / "clean_all_ngrams.csv", index=False)
    
    print("Ranking keywords...")
    ranked = rank_keywords(
        ngram_df,
        total_scripts=len(scripts),
        section="overall"
    )
    
    ranked.to_csv(OUTPUT_DIR / "cleaned_keywords.csv", index=False)
    print(f"Overall keywords saved -> {OUTPUT_DIR / 'cleaned_keywords.csv'}\n")


def run_raw_keywords_by_section():
    """Step 3: Extract raw keywords for each section (hook/body/cta)."""
    print("=" * 60)
    print("STEP 3: Extracting raw keywords by section...")
    print("=" * 60)
    
    df = load_segmented_scripts()
    
    for section in ["hook", "body", "cta"]:
        print(f"Processing {section} section...")
        texts = df[section].dropna().astype(str).tolist()
        
        section_df = extract_raw_ngrams(texts)
        output_file = OUTPUT_DIR / f"{section}_raw_keywords.csv"
        section_df.to_csv(output_file, index=False)
        print(f"  {section} keywords -> {output_file}")
    
    print("Raw keywords by section complete\n")


def run_phrases_by_section():
    """Step 4: Extract phrases for each section (hook/body/cta)."""
    print("=" * 60)
    print("STEP 4: Extracting phrases by section...")
    print("=" * 60)
    
    df = load_segmented_scripts()
    
    for section in ["hook", "body", "cta"]:
        print(f"Processing {section} section...")
        texts = df[section].dropna().astype(str).tolist()
        
        phrases = extract_phrase_ngrams(texts)
        ranked = rank_phrases(phrases, len(texts), section)
        
        output_file = OUTPUT_DIR / f"{section}_phrases.csv"
        ranked.to_csv(output_file, index=False)
        print(f"  {section} phrases -> {output_file}")
    
    print("Phrases by section complete\n")


def main():
    parser = argparse.ArgumentParser(
        description="Supernova Ads Analysis - Classical NLP Pipeline"
    )
    parser.add_argument(
        "--segment",
        action="store_true",
        help="Segment scripts into hook/body/cta sections"
    )
    parser.add_argument(
        "--keywords",
        action="store_true",
        help="Extract overall cleaned keywords with canonicalization"
    )
    parser.add_argument(
        "--raw-keywords",
        action="store_true",
        help="Extract raw keywords by section (hook/body/cta)"
    )
    parser.add_argument(
        "--phrases",
        action="store_true",
        help="Extract phrases by section (hook/body/cta)"
    )
    parser.add_argument(
        "--all",
        action="store_true",
        help="Run all analysis steps"
    )
    
    args = parser.parse_args()
    
    # If no arguments, show help
    if not any([args.segment, args.keywords, args.raw_keywords, args.phrases, args.all]):
        parser.print_help()
        return
    
    # Run all if requested
    if args.all:
        run_segmentation()
        run_overall_keywords()
        run_raw_keywords_by_section()
        run_phrases_by_section()
        print("=" * 60)
        print("ALL ANALYSES COMPLETE")
        print("=" * 60)
        return
    
    # Run individual steps
    if args.segment:
        run_segmentation()
    
    if args.keywords:
        run_overall_keywords()
    
    if args.raw_keywords:
        run_raw_keywords_by_section()
    
    if args.phrases:
        run_phrases_by_section()


if __name__ == "__main__":
    main()

