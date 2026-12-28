# SECB3203 Lab 10 - Visualization

Student: Muhammad Luqman Bin Mohd Azmi, A24CS0138

## Setup
    python -m venv .venv
    source .venv/bin/activate        # Windows: .venv\Scripts\activate
    pip install -r requirements.txt

## Run
    python -m pytest                 # all tests
    ruff check src                   # style check
    python src/make_figures.py       # writes results/*.png

## What is in this repository
- `src/plots.py` : plot_gc_histogram, plot_group_scatter, plot_qc_counts, save_figure (my code)
- `src/make_figures.py` : my script that makes the report figures into `results/`
- `data/` : synthetic qc_records.csv and expression_ml.csv
- `tests/` : visible tests and my own tests (`test_lab10_plots.py`)
- `AI_USE_LOG.md` : my AI prompt log (or nil return)

## Notes
All data are synthetic.

One thing I changed after looking at my own figure: when I first ran `make_figures.py` it failed with `KeyError: 'gc'` because I had guessed the column name for GC content. Inspecting `data/qc_records.csv` showed the real column is `gc_percent`, so I updated the histogram call to `plot_gc_histogram(qc["gc_percent"], ax=ax)`. After regenerating, `results/gc_hist.png` shows the GC distribution correctly and the x label reads "GC content (%)".