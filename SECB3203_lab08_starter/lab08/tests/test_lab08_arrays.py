"""Tests for Lab 8 - NumPy arrays."""
import numpy as np
import pytest

from arrays import zscore_rows


def test_zscore_normal_case():
    """Normal case: each row should have mean 0 and std 1."""
    x = np.array([[1.0, 2.0, 3.0], 
                  [10.0, 20.0, 30.0]])
    z = zscore_rows(x)
    
    # Check that row means are almost 0 (using approx for float math)
    assert z.mean(axis=1) == pytest.approx([0.0, 0.0])
    # Check that row std devs are almost 1
    assert z.std(axis=1) == pytest.approx([1.0, 1.0])


def test_zscore_non_square():
    """Boundary case: use a non-square matrix (3 rows, 4 columns)."""
    x = np.array([[1.0, 2.0, 3.0, 4.0],
                  [5.0, 5.0, 5.0, 5.0],
                  [2.0, 4.0, 6.0, 8.0]])
    z = zscore_rows(x)
    
    # Shape must stay (3, 4)
    assert z.shape == (3, 4)
    # Row 1 is all 5s (zero variance), so it should be all 0.0
    assert z[1].tolist() == [0.0, 0.0, 0.0, 0.0]


def test_zscore_zero_variance_row():
    """Invalid/Boundary case: a row with all identical values becomes 0.0, not nan."""
    x = np.array([[2.0, 2.0, 2.0],
                  [1.0, 2.0, 3.0]])
    z = zscore_rows(x)
    
    # The first row is all 2s. It must be [0.0, 0.0, 0.0] and NOT [nan, nan, nan]
    assert z[0].tolist() == [0.0, 0.0, 0.0]
    assert not np.isnan(z).any()  # Verify absolutely no NaNs exist