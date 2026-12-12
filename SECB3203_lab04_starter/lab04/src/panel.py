"""Lab 4 - lists and tuples for a gene panel and variant records."""
from typing import NamedTuple


class Variant(NamedTuple):
    """One variant coordinate: an immutable record with named fields."""

    chrom: str
    pos: int
    ref: str
    alt: str


def filter_panel(genes: list[str], priority: set[str]) -> list[str]:
    """Keep the genes that are in priority, preserving the original order."""
    return [gene for gene in genes if gene in priority]


def sorted_copy(items: list) -> list:
    """Return a sorted copy; the original list is not changed."""
    return sorted(items)


def _chrom_key(chrom: str) -> tuple:
    """Return a chromosome sort key in the order 1..22, X, Y, M."""
    normalized = chrom.strip().lower()
    normalized = normalized.removeprefix("chr")

    if normalized in {"m", "mt"}:
        return (25, 0)
    if normalized == "x":
        return (23, 0)
    if normalized == "y":
        return (24, 0)
    if normalized.isdigit():
        number = int(normalized)
        if 1 <= number <= 22:
            return (number, 0)

    raise ValueError(f"Unsupported chromosome value: {chrom!r}")


def sort_variants(variants: list[Variant]) -> list[Variant]:
    """Sort by chromosome (1-22, X, Y, M) and then by position."""
    return sorted(variants, key=lambda variant: (_chrom_key(variant.chrom), variant.pos))
