import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

from src.plots import (
    plot_gc_histogram,
    plot_group_scatter,
    plot_qc_counts,
    save_figure,
)


def test_gc_histogram_labels_and_counts():
    values = [40, 42, 45, 50, 55, 60]
    ax = plot_gc_histogram(values)
    assert "GC" in ax.get_xlabel() and "%" in ax.get_xlabel()
    assert ax.get_ylabel() != ""
    assert ax.get_title() != ""
    heights = [bar.get_height() for bar in ax.patches]
    assert sum(heights) == len(values)
    plt.close(ax.figure)


def test_group_scatter_legend_and_labels():
    df = pd.DataFrame(
        {
            "gene_A": [1.0, 2.0, 3.0, 4.0],
            "gene_B": [5.0, 6.0, 7.0, 8.0],
            "condition": ["treated", "treated", "control", "control"],
        }
    )
    ax = plot_group_scatter(df, "gene_A", "gene_B", "condition")
    assert ax.get_xlabel() == "gene_A"
    assert ax.get_ylabel() == "gene_B"
    assert len(ax.collections) == 2
    labels = [t.get_text() for t in ax.get_legend().get_texts()]
    assert sorted(labels) == ["control", "treated"]
    plt.close(ax.figure)


def test_qc_counts_y_starts_at_zero():
    counts = {"pass": 950, "flagged": 960}
    ax = plot_qc_counts(counts)
    assert ax.get_ylim()[0] == 0
    heights = [bar.get_height() for bar in ax.patches]
    assert heights == [950, 960]
    plt.close(ax.figure)


def test_save_figure_creates_folder_and_returns_path(tmp_path):
    fig, ax = plt.subplots()
    ax.plot([1, 2], [3, 4])
    target = tmp_path / "new_folder" / "out.png"
    out = save_figure(fig, target, dpi=100)
    assert out == target
    assert out.exists()
    plt.close(fig)