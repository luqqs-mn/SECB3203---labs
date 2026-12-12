# SECB3203 Lab 8 - NumPy

Student: MUHAMMAD LUQMAN BIN MOHD AZMI, A24CS0138

## Setup
    python -m venv .venv
    source .venv/bin/activate        # Windows: .venv\Scripts\activate
    pip install -r requirements.txt

## Run
    python -m pytest                 # all tests
    ruff check src                   # style check

## What is in this repository
- `src/arrays.py` : cpm, log2p, zscore_rows, top_variable (my code, no loops)
- `data/counts_matrix.csv` : synthetic 12 genes x 6 samples count matrix (S01-S03 control, S04-S06 stressed)
- `tests/` : visible tests and my own tests (`test_lab08_arrays.py`)
- `AI_USE_LOG.md` : my AI prompt log

## Design Decisions

### Vectorisation (No Loops)
All four functions in `arrays.py` use pure NumPy operations (vectorisation) instead of Python `for` loops. This makes the code faster and less prone to indexing errors when the matrix gets huge.

### Handling Zero Variance
In `zscore_rows`, if a gene has the exact same count in every sample, its standard deviation is 0. To avoid `RuntimeWarning` and `nan` values, I used `np.divide(..., out=np.zeros_like(x), where=std > 0)`. This safely leaves those rows as `0.0`.

### Safe Inputs
`cpm` converts the input to a float array first. This guarantees that integer inputs give float outputs (avoiding integer division bugs), and ensures the original raw count matrix is never overwritten.

## Notes
All data are synthetic. 

**Ranking differences (Raw vs Normalised):**
- On **raw counts**, the most variable genes are `gene_I`, `gene_B`, and `gene_C` because raw counts are dominated by overall gene abundance and sequencing depth.
- After **log2p(cpm(counts))**, the most variable gene becomes `gene_C` (the stress-responsive gene), followed by `gene_A` and `gene_E`. Normalisation removes the depth bias and log2 compresses the scale, revealing true biological variance instead of just the biggest raw numbers.