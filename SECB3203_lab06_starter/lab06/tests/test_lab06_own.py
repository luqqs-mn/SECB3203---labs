"""My own tests for Lab 6 — use tmp_path, never touch data/."""

import pytest

from bio_io import FastaFormatError, read_fasta
from batch import main, mean_phred, process_directory, read_fastq


def test_read_fasta_empty_file(tmp_path):
    """An empty FASTA file is not an error — it just yields nothing."""
    empty = tmp_path / "empty.fasta"
    empty.write_text("")
    assert list(read_fasta(empty)) == []


def test_read_fasta_missing_file(tmp_path):
    """A missing file raises FileNotFoundError."""
    missing = tmp_path / "does_not_exist.fasta"
    with pytest.raises(FileNotFoundError):
        list(read_fasta(missing))


def test_read_fasta_record_without_sequence(tmp_path):
    """A header with no sequence raises FastaFormatError."""
    bad = tmp_path / "bad.fasta"
    bad.write_text(">geneA\n>geneB\nACGT\n")
    with pytest.raises(FastaFormatError):
        list(read_fasta(bad))


def test_process_directory_empty_folder(tmp_path):
    """An empty folder returns zero counts and still writes a CSV."""
    out = tmp_path / "log.csv"
    summary = process_directory(tmp_path, out)
    assert summary == {"processed": 0, "rejected": 0, "records": 0}
    assert out.exists()


def test_main_missing_folder_returns_exit_code_2(tmp_path, capsys):
    """A missing in_dir gives exit code 2 and writes to stderr."""
    missing = tmp_path / "nope"
    code = main([str(missing)])
    assert code == 2
    captured = capsys.readouterr()
    assert "not a folder" in captured.err