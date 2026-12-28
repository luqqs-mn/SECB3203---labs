"""Generate QC report figures from course data (Agg backend, 150 dpi)."""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

from plots import (
    plot_gc_histogram,
    plot_group_scatter,
    plot_qc_counts,
    save_figure,
)

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
OUT = ROOT / "results"


def main():
    qc = pd.read_csv(DATA / "qc_records.csv")
    expr = pd.read_csv(DATA / "expression_ml.csv")

    # 1. GC histogram of all records
    fig, ax = plt.subplots()
    plot_gc_histogram(qc["gc_percent"], ax=ax)
    save_figure(fig, OUT / "gc_hist.png", dpi=150)
    plt.close(fig)

    # 2. gene_A vs gene_B by condition
    fig, ax = plt.subplots()
    plot_group_scatter(expr, "gene_A", "gene_B", "condition", ax=ax)
    save_figure(fig, OUT / "group_scatter.png", dpi=150)
    plt.close(fig)

    # 3. pass vs flagged counts
    passed = qc[(qc["length"] >= 500) & (qc["n_count"] <= 10)]
    flagged = qc[~((qc["length"] >= 500) & (qc["n_count"] <= 10))]
    counts = {"pass": len(passed), "flagged": len(flagged)}
    fig, ax = plt.subplots()
    plot_qc_counts(counts, ax=ax)
    save_figure(fig, OUT / "qc_counts.png", dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    main()