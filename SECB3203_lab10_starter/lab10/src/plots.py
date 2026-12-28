"""Week 11 - honest, reusable figure functions (they accept and return an Axes)."""
from pathlib import Path

import matplotlib.pyplot as plt

BRAND = "#8A0D3C"


def _axes(ax):
    if ax is None:
        _, ax = plt.subplots()
    return ax


def plot_gc_histogram(values, ax=None):
    """Histogram of GC percentage values."""
    ax = _axes(ax)
    ax.hist(values, bins=10)
    ax.set_xlabel("GC content (%)")
    ax.set_ylabel("Number of amplicons")
    ax.set_title("GC content distribution")
    return ax

def plot_group_scatter(df, x: str, y: str, group: str, ax=None):
    """Scatter plot of two columns, one colour per group, with a legend."""
    ax = _axes(ax)
    for name, sub in df.groupby(group):
        ax.scatter(sub[x], sub[y], label=str(name), alpha=0.8)
    ax.set_xlabel(x)
    ax.set_ylabel(y)
    ax.set_title(f"{y} vs {x} by {group}")
    ax.legend()
    return ax

def plot_qc_counts(counts: dict[str, int], ax=None):
    """Bar chart of QC decisions; the y axis starts at zero."""
    ax = _axes(ax)
    keys = list(counts.keys())
    vals = list(counts.values())
    ax.bar(keys, vals)
    ax.set_ylabel("Number of records")
    ax.set_title("QC pass and flagged records")
    ax.set_ylim(bottom=0)
    return ax

def save_figure(fig, path, dpi: int = 300) -> Path:
    """Save a figure, creating the parent folder, and return the path."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=dpi, bbox_inches="tight")
    return path