"""My own tests for Lab 7 classes."""

import pytest

from models import BiologicalSample, DNASequence, SampleCollection


def test_sample_normal():
    """Normal case: sample stores a DNA object and its results copy works."""
    dna = DNASequence("S01", "ATGC")
    sample = BiologicalSample("S01", "case", dna)
    sample.add_result("depth", 42)
    
    assert sample.sample_id == "S01"
    assert sample.dna.sequence == "ATGC"
    
    # Copy test: changing the returned dict must not change the sample
    r = sample.results
    r["depth"] = 99
    assert sample.results["depth"] == 42


def test_collection_boundary():
    """Boundary case: an empty collection has length 0 and empty summary."""
    coll = SampleCollection()
    assert len(coll) == 0
    assert list(coll) == []
    assert coll.summary() == {}


def test_collection_duplicate_raises():
    """Invalid input: adding a duplicate sample id raises ValueError."""
    coll = SampleCollection()
    dna = DNASequence("S01", "ATGC")
    sample1 = BiologicalSample("S01", "case", dna)
    sample2 = BiologicalSample("S01", "control", dna)
    
    coll.add(sample1)
    with pytest.raises(ValueError):
        coll.add(sample2)


def test_sample_invalid_dna_raises():
    """Invalid input: passing a string instead of a DNASequence raises TypeError."""
    with pytest.raises(TypeError):
        BiologicalSample("S01", "case", "ATGC")