import pandas as pd
import pytest

from src.tables import clean_expression, load_expression


@pytest.fixture
def raw():
    return load_expression("data/expression_raw.csv")


def test_clean_expression_does_not_modify_input(raw):
    snapshot = raw.copy(deep=True)
    clean_expression(raw)
    pd.testing.assert_frame_equal(raw, snapshot)


def test_clean_expression_log(raw):
    _, log = clean_expression(raw)
    assert log == {
        "rows_in": 25,
        "rows_out": 23,
        "duplicates_removed": 1,
        "invalid_removed": 1,
        "missing_filled": 2,
    }


def test_clean_expression_is_idempotent(raw):
    clean, _ = clean_expression(raw)
    again, log2 = clean_expression(clean)
    pd.testing.assert_frame_equal(clean, again)
    assert log2["duplicates_removed"] == 0
    assert log2["invalid_removed"] == 0
    assert log2["missing_filled"] == 0


def test_duplicate_keeps_fewest_missing():
    df = pd.DataFrame(
        {
            "sample": ["S01", "s01 "],
            "condition": ["TREATED", "treated"],
            "gene_A": [1.0, None],
            "gene_B": [2.0, 3.0],
        }
    )
    clean, log = clean_expression(df)
    assert len(clean) == 1
    assert clean.loc[0, "sample"] == "S01"
    assert clean.loc[0, "gene_A"] == 1.0
    assert clean.loc[0, "gene_B"] == 2.0
    assert log["duplicates_removed"] == 1