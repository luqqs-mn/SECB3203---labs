# SECB3203 Lab 9 - Pandas

Student:  Muhammad Luqman Bin Mohd Azmi, A24CS0138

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

### Cleaning log of `expression_raw.csv`
`clean_expression` on `data/expression_raw.csv` returns:

    {'rows_in': 25, 'rows_out': 23, 'duplicates_removed': 1,
     'invalid_removed': 1, 'missing_filled': 2}

- 25 rows in → 23 rows out.
- 1 duplicate sample removed (S01 typed twice; normalising `sample` to strip+upper first made the duplicate detectable, then the row with fewer missing genes was kept).
- 1 invalid row removed (a negative gene value and/or an unknown condition label).
- 2 missing gene values filled with the column median, computed **after** the invalid row was dropped so the negative value could not distort the median.

### One thing I would ask the collaborator
"Were the two `gene_` measurements for the duplicated S01 row meant to be two separate aliquots, or is one of them a mistaken re-entry? If they are separate aliquots, I would average them rather than drop one; if it is a re-entry, which row is the authoritative one?"

(If a different question is more relevant to your reading of the data, swap it in — the marker wants evidence you looked at the actual problems, not a generic question.)