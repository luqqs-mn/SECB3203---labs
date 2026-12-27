"""Weeks 9-10 - cleaning, validating, merging and summarising expression tables (pandas 3)."""
import pandas as pd

VALID_CONDITIONS = frozenset({"treated", "control"})


def _gene_columns(df: pd.DataFrame) -> list[str]:
    return [c for c in df.columns if str(c).startswith("gene_")]


def load_expression(path) -> pd.DataFrame:
    """Read an expression CSV. The file on disk is never modified."""
    return pd.read_csv(path)


def validate_table(df: pd.DataFrame) -> list[str]:
    """Return human-readable problems; an empty list means the table is clean."""
    problems = []

    missing = [c for c in ("sample", "condition") if c not in df.columns]
    if missing:
        for c in missing:
            problems.append(f"missing column: {c}")
        return problems

    ids = df["sample"].astype(str).str.strip().str.upper()
    dupes = sorted(ids[ids.duplicated(keep=False)].unique())
    if dupes:
        problems.append("duplicate sample ids: " + ", ".join(dupes))

    for gene in _gene_columns(df):
        vals = pd.to_numeric(df[gene], errors="coerce")
        n_neg = int((vals < 0).sum())
        n_miss = int(vals.isna().sum())
        if n_neg:
            problems.append(f"{gene}: {n_neg} negative values")
        if n_miss:
            problems.append(f"{gene}: {n_miss} missing values")

    cond = df["condition"].astype(str)
    needs_norm = int((cond != cond.str.strip().str.lower()).sum())
    if needs_norm:
        problems.append(f"condition: {needs_norm} labels need normalising")

    norm = cond.str.strip().str.lower()
    unknown = sorted(set(norm) - {"treated", "control"})
    if unknown:
        problems.append(f"condition: unknown labels {unknown}")

    return problems



def clean_expression(df: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, int]]:
    """Return (cleaned copy, log). The input is never modified.

    Order matters: normalise ids and labels, convert numbers, resolve
    duplicates (keep the most complete row, first on a tie), drop impossible
    rows (negative expression, unknown condition), then fill remaining gaps
    with the column median.
    """
    out = df.copy()
    rows_in = len(out)

    out["sample"] = out["sample"].astype(str).str.strip().str.upper()
    out["condition"] = out["condition"].astype(str).str.strip().str.lower()

    genes = _gene_columns(out)
    for g in genes:
        out[g] = pd.to_numeric(out[g], errors="coerce")

    before = len(out)
    out["_miss"] = out[genes].isna().sum(axis=1)
    out = out.sort_values("_miss", kind="stable").drop_duplicates("sample", keep="first")
    out = out.drop(columns="_miss").sort_index()
    duplicates_removed = before - len(out)

    before = len(out)
    bad_cond = ~out["condition"].isin(["treated", "control"])
    bad_neg = (out[genes] < 0).any(axis=1)
    out = out.loc[~(bad_cond | bad_neg)]
    invalid_removed = before - len(out)

    missing_filled = int(out[genes].isna().sum().sum())
    for g in genes:
        out[g] = out[g].fillna(out[g].median())

    out = out.reset_index(drop=True)
    log = {
        "rows_in": rows_in,
        "rows_out": len(out),
        "duplicates_removed": duplicates_removed,
        "invalid_removed": invalid_removed,
        "missing_filled": missing_filled,
    }
    return out, log

def merge_metadata(expr: pd.DataFrame, meta: pd.DataFrame) -> pd.DataFrame:
    """Attach metadata to expression rows (one row per sample on both sides).

    Raises:
        ValueError: if an expression sample has no metadata row.
    """
    expr = expr.copy()
    meta = meta.copy()

    missing = sorted(set(expr["sample"]) - set(meta["sample"]))
    if missing:
            raise ValueError(f"missing metadata for samples: {', '.join(missing)}")

    return expr.merge(meta, on="sample", how="left", validate="one_to_one")

def group_summary(df: pd.DataFrame, by: str, cols: list[str]) -> pd.DataFrame:
    """Mean, standard deviation and count of each column per group."""
    agg = df.groupby(by)[cols].agg(["mean", "std", "count"])
    agg.columns = [f"{col}_{stat}" for col, stat in agg.columns]
    return agg.reset_index()

def to_long(df: pd.DataFrame, id_cols: list[str], value_name: str = "expression") -> pd.DataFrame:
    """Wide gene columns to a long table with columns gene and value_name."""
    genes = _gene_columns(df)
    return df.melt(
        id_vars=id_cols,
        value_vars=genes,
        var_name="gene",
        value_name=value_name,
    )