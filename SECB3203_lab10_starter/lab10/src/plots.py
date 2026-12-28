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
    raise NotImplementedError("TODO: implement plot_gc_histogram")


def plot_group_scatter(df, x: str, y: str, group: str, ax=None):
    """Scatter plot of two columns, one colour per group, with a legend."""
    raise NotImplementedError("TODO: implement plot_group_scatter")


def plot_qc_counts(counts: dict[str, int], ax=None):
    """Bar chart of QC decisions; the y axis starts at zero."""
    raise NotImplementedError("TODO: implement plot_qc_counts")


def save_figure(fig, path, dpi: int = 300) -> Path:
    """Save a figure, creating the parent folder, and return the path."""
    raise NotImplementedError("TODO: implement save_figure")
