# SECB3203 Lab 9 - Pandas

Student: <name, matric no>

## Setup
    python -m venv .venv
    source .venv/bin/activate        # Windows: .venv\Scripts\activate
    pip install -r requirements.txt

## Run
    python -m pytest                 # all tests
    ruff check src                   # style check

## What is in this repository
- `src/tables.py` : load_expression, validate_table, clean_expression, merge_metadata, group_summary, to_long (my code)
- `data/` : synthetic expression_raw.csv, sample_metadata.csv and expression_ml.csv (read-only, never edit raw data)
- `tests/` : visible tests and my own tests (`test_lab09_tables.py`)
- `AI_USE_LOG.md` : my AI prompt log (or nil return)

## Notes
All data are synthetic. Write here the cleaning log of expression_raw.csv and one thing you would ask the collaborator.
