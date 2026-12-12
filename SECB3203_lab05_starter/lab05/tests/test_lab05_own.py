import pytest

from normalize import cpm, proportions
from sequence_utils import find_motif, gc_content, reverse_complement

def test_proportions_inputlist():
    raw = [120,80,40]
    before = raw.copy()
    result = proportions(raw)
    assert raw == before
    assert result == [0.5, 80/240, 40/240]
    assert result is not raw

def test_proportions_zerototal():
    raw = [120,80,40]
    before = raw.copy()
    result = proportions(raw)
    assert raw == before
    assert result == [0.5, 80/240, 40/240]
    assert result is not raw 

def test_proportions_zero_total():
    with pytest.raises(ValueError):
        proportions([0, 0,0])

def test_reverse_complement_is_upper_and_reversed():
    assert reverse_complement("aaac") == "GTTT"
    assert reverse_complement("ATGC") == "GCAT"

def test_find_motif_overlaps_and_empty_motif():
    assert find_motif("AAAA", "AA") == [0, 1, 2]
    with pytest.raises(ValueError):
        find_motif("ACGT", "")

def test_gc_content_and_cpm_on_a_small_example():
    assert gc_content("GGCC") == 100.0
    assert gc_content("acgt") == 50.0
    assert cpm([10, 20], library_size=100) == [100000.0, 200000.0]