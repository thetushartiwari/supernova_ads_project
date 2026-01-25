# Supernova Ads Analysis

A classical NLP analysis pipeline for extracting insights from 23 English-learning app ad scripts.

## Overview

This project analyzes ad copy patterns using **n-gram extraction** and **document frequency ranking** - a classical NLP approach suitable for small datasets. No machine learning models, transformers, or LLMs are used.

### What It Does

- **Segments** ad scripts into HOOK, BODY, and CTA sections
- **Extracts** keywords and phrases using n-gram analysis
- **Canonicalizes** variations of the same concept (e.g., "english seekhna" → "ENGLISH_LEARNING")
- **Ranks** terms by document frequency (how many scripts contain each term)
- **Categorizes** keywords into tiers (A: ≥70%, B: ≥40%, C: <40% of scripts)

### Key Insight

The goal is to **discover recurring ad copy patterns and concepts**, not to build a predictive model. This is an exploratory analysis pipeline.

## Architecture

The codebase is organized into clear, single-responsibility modules:

```
src/
├── main.py                    # Single entry point for all analyses
├── data_loading.py            # Loads raw script text files
├── script_segmentation.py     # Segments scripts into hook/body/cta
├── text_cleaning.py           # Canonicalization and filtering
├── feature_extraction.py      # N-gram extraction (1-3 words)
├── ranking.py                 # Document frequency ranking and tiering
└── legacy/                    # One-time utilities (docx conversion)
```

### Pipeline Flow

```
Raw Scripts (.txt)
    ↓
[data_loading] Load scripts
    ↓
[script_segmentation] Segment into HOOK/BODY/CTA
    ↓
[feature_extraction] Extract n-grams
    ↓
[text_cleaning] Canonicalize and filter
    ↓
[ranking] Rank by document frequency
    ↓
CSV Outputs
```

## Usage

### Run All Analyses

```bash
python src/main.py --all
```

This will:
1. Segment scripts into hook/body/cta
2. Extract overall cleaned keywords
3. Extract raw keywords by section
4. Extract phrases by section

### Run Individual Steps

```bash
# Step 1: Segment scripts
python src/main.py --segment

# Step 2: Extract overall cleaned keywords
python src/main.py --keywords

# Step 3: Extract raw keywords by section
python src/main.py --raw-keywords

# Step 4: Extract phrases by section
python src/main.py --phrases
```

## Output Files

All outputs are saved to `output/`:

- `step2_segmented_scripts.csv` - Scripts segmented into hook/body/cta
- `cleaned_keywords.csv` - Overall keywords with canonicalization and tiers
- `hook_raw_keywords.csv` - Raw keywords from hook section
- `body_raw_keywords.csv` - Raw keywords from body section
- `cta_raw_keywords.csv` - Raw keywords from CTA section
- `hook_phrases.csv` - 2-4 word phrases from hook section
- `body_phrases.csv` - 2-4 word phrases from body section
- `cta_phrases.csv` - 2-4 word phrases from CTA section

## Technical Details

### N-gram Extraction

- **Raw keywords**: 1-3 word sequences, no canonicalization
- **Cleaned keywords**: 1-2 word sequences, with canonicalization
- **Phrases**: 2-4 word sequences, filtered for relevance

### Canonical Mapping

Variations of the same concept are mapped to standardized tokens:

- `"english seekhna"` → `ENGLISH_LEARNING`
- `"english bolna"` → `SPOKEN_ENGLISH`
- `"baat karke"` → `SPEAKING_PRACTICE`
- `"ai teacher"` → `AI_TEACHER`
- `"10 minute"` → `TIME_COMMITMENT`
- `"9 rupay"` → `LOW_PRICE`

### Ranking System

Keywords are ranked by **document frequency** (how many scripts contain the term), not term frequency (how many times it appears total). This identifies concepts that appear across multiple ads.

**Tiers**:
- **Tier A**: ≥70% of scripts (Universal messaging)
- **Tier B**: ≥40% of scripts (Common messaging)
- **Tier C**: <40% of scripts (Occasional messaging)

## Requirements

```
python-docx
pandas
numpy
nltk
scikit-learn
```

Install with:
```bash
pip install -r requirements.txt
```

## Design Principles

1. **Classical NLP**: Uses traditional n-gram extraction, not ML models
2. **Small Data**: Designed for 23 scripts, not big data
3. **Clear Separation**: Each module has a single, clear responsibility
4. **Explainable**: Every step is transparent and easy to understand
5. **Interview-Ready**: Code structure tells the story of the analysis

## Notes

- The project handles **multilingual text** (Hindi-English mix)
- Percentages may exceed 100% because keywords can appear multiple times per script
- Canonical mapping patterns can be customized in `text_cleaning.py`
- Tier thresholds (70%, 40%) can be adjusted in `ranking.py`

