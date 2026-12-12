# SECB3203 Lab 6 — Files and exceptions: bio_io.py and batch.py

Student: <MUHAMMAD LUQMAN BIN MOHD AZMI, A24CS0138>

## Setup

    python -m venv .venv
    source .venv/bin/activate        # Windows: .venv\Scripts\activate
    pip install -r requirements.txt

## Run

    python -m pytest                 # all tests
    ruff check src                   # style check
    python src/batch.py data/river --out results/cli      # the command-line tool

## What is in this repository

- `src/bio_io.py` — `FastaFormatError`, `read_fasta`, `read_csv_records`, `write_csv`
- `src/batch.py` — `process_directory`, `read_fastq`, `mean_phred`, `main` (command-line tool)
- `tests/` — visible tests and my own tests (`test_lab06_own.py`)
- `data/` — raw synthetic data, read-only (`amplicons.fasta`, `river/`, `qc_records.csv`, `reads.fastq`)
- `results/` — files the tool writes (not committed)
- `AI_USE_LOG.md` — my AI prompt log

## Exit codes of batch.py

- **0** — every `.fasta` file in the input folder was processed successfully.
- **1** — the tool ran, but at least one file was rejected (empty, malformed, or not UTF-8). The summary line still prints, so you can see how many were good and how many were bad.
- **2** — the input folder does not exist, so the tool could not start. An error message is printed to stderr and nothing is processed.

## Design decisions

### read_fasta is a generator
A FASTA file can be very large, so `read_fasta` yields one record at a time instead of loading the whole file into a list. Memory stays small even for a multi-gigabyte genome.

### try/except goes inside the for loop in process_directory
Each file gets its own try block. If one file is bad, only that iteration ends — the loop moves on to the next file. This is what makes the batch survive bad input.

### Error policy — raise loudly where it matters
- Inside `read_fasta`: bad records raise `FastaFormatError` (a `ValueError`) with the file name in the message.
- In `process_directory`: `OSError`, `UnicodeDecodeError` and `FastaFormatError` are caught per file; a WARNING is logged and a rejected row is written.
- In `main`: if the input folder is missing, the tool prints an error to stderr and returns exit code 2.

No bare `except:` anywhere — every catch names the specific exceptions it handles.

### Logging — one file per run, no handler leaks
`process_directory` attaches a `FileHandler(log_path, mode="w")` to a named logger and removes it in a `finally` block. This means a second call in the same program does not duplicate lines in the log, and each run overwrites the previous log file.