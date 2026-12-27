"""Weeks 9-10 - cleaning, validating, merging and summarising expression tables (pandas 3)."""
import pandas as pd

VALID_CONDITIONS = frozenset({"treated", "control"})


def _gene_columns(df: pd.DataFrame) -> list[str]:
    return [c for c in df.columns if str(c).startswith("gene_")]


def load_expression(path) -> pd.DataFrame:
    """Read an expression CSV. The file on disk is never modified."""
    raise NotImplementedError("TODO: implement load_expression")


def validate_table(df: pd.DataFrame) -> list[str]:
    """Return human-readable problems; an empty list means the table is clean."""
    raise NotImplementedError("TODO: implement validate_table")


def clean_expression(df: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, int]]:
    """Return (cleaned copy, log). The input is never modified.

    Order matters: normalise ids and labels, convert numbers, resolve
    duplicates (keep the most complete row, first on a tie), drop impossible
    rows (negative expression, unknown condition), then fill remaining gaps
    with the column median.
    """
    raise NotImplementedError("TODO: implement clean_expression")


def merge_metadata(expr: pd.DataFrame, meta: pd.DataFrame) -> pd.DataFrame:
    """Attach metadata to expression rows (one row per sample on both sides).

    Raises:
        ValueError: if an expression sample has no metadata row.
    """
    raise NotImplementedError("TODO: implement merge_metadata")


def group_summary(df: pd.DataFrame, by: str, cols: list[str]) -> pd.DataFrame:
    """Mean, standard deviation and count of each column per group."""
    raise NotImplementedError("TODO: implement group_summary")


def to_long(df: pd.DataFrame, id_cols: list[str], value_name: str = "expression") -> pd.DataFrame:
    """Wide gene columns to a long table with columns gene and value_name."""
    raise NotImplementedError("TODO: implement to_long")
