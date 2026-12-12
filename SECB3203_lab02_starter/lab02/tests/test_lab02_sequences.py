import pytest
from lab02_sequences import find_motif

# 1. Normal Test (checking overlapping matches)
def test_find_motif_normal():
    assert find_motif("AAAA", "AA") == [0, 1, 2]

# 2. Boundary Test (checking a valid input with no matches)
def test_find_motif_boundary():
    assert find_motif("ATGC", "GG") == []

# 3. Invalid Input Test (checking that an empty motif raises an error)
def test_find_motif_invalid():
    with pytest.raises(ValueError):
        find_motif("ATGC", "")