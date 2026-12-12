# SECB3203 Lab 5 - Functions and modules: sequence_utils.py and normalize.py

Student: <MUHAMMAD LUQMAN BIN MOHD AZMI, A24CS0138>

## Setup
    python -m venv .venv
    source .venv/bin/activate        # Windows: .venv\Scripts\activate
    pip install -r requirements.txt

## Run
    python -m pytest                 # all tests
    ruff check src                   # style check

## What is in this repository
- `src/sequence_utils.py` : clean_sequence, is_valid_dna, gc_content, reverse_complement, find_motif
- `src/normalize.py` : proportions, cpm (never change the caller's data)
- `tests/` : visible tests and my own tests (test_lab05_own.py)
- `AI_USE_LOG.md` : my AI prompt log (or nil return)

## Design decisions
<proportions() raises ValueError when the total is zero because dividing every count by zero is undefined, and returning a list of zeros would look like real data and hide the fact that there were no counts at all. A major error forces the caller to deal with the problem. The input list is never changed because the function builds a brand-new list with the return [count / total for count in counts], which reads from counts but never assigns back into it (no counts[i] = ... anywhere) >
