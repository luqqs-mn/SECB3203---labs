import pytest
import csv
from pathlib import Path

from qc import classify_read, trim_low_quality

@pytest.mark.parametrize("length, n, gc, expected", [
    (500, 10, 50.0, "pass"),
    (499, 10, 50.0, "reject"),
    (500, 11, 50.0, "review"),
    (500, 10, 30.0, "pass"),
    (500, 0, 70.0, "pass")
])
def test_classify_read(length, n, gc, expected):
    assert classify_read(length, n, gc) == expected

@pytest.mark.parametrize("quals, threshold, expected", [
    ([30, 32, 35, 12, 10], 20, 3)
])
def test_trim_low_quality(quals, threshold, expected):
    assert trim_low_quality(quals, threshold) == expected
