"""Own test for lab 4 (T5)"""

from lookup import kmer_counts, safe_expression
from panel import Variant, sort_variants, sorted_copy

def test_sorted_copy_leaves_original_unchanged():
    """returns a new list, original is left untouched"""
    original = [3, 1, 2]
    result = sorted_copy(original)
    assert result == [1,2,3] #sorted one
    assert original == [3,1,2] #leave the original unchanged
    assert result is not original 

def test_sort_variants_chromosome_order_with_x_and_m():
    vs = [
        Variant("M", 1, "A", "G"),
        Variant("X", 5, "C", "T"),
        Variant("10", 2, "A", "C"),
        Variant("2", 9, "G", "A"),
        Variant("2", 1, "T", "G"),
    ]
    sorted_vs = sort_variants(vs)
    assert [v.chrom for v in sorted_vs] == ["2", "2", "10", "X", "M"]
    assert [v.pos for v in  sorted_vs[:2]] == [1, 9]
    assert vs[0].chrom == "M"

def test_kmer_counts_k_too_large_and_empty_string():
    assert kmer_counts("AI", 5) == {}
    assert kmer_counts("", 1) == {}

def test_safe_expression_missing_and_zero():
    expression = {"BRCA": 8.2, "MYC": 0.0}
    assert safe_expression(expression, "TP53") is None
    assert safe_expression(expression, "MYC") == 0.0
    assert safe_expression(expression, "MYC") is not None
    assert "TP53" not in expression