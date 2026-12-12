"""Week 6 extension - batch processing, logging, FASTQ and a command-line tool."""
import argparse
import logging
import sys
from collections.abc import Iterator
from pathlib import Path

from bio_io import FastaFormatError, read_fasta, write_csv


class FastqFormatError(ValueError):
    """Raised when a FASTQ file does not follow the format."""


LOG = logging.getLogger("batch")


def process_directory(in_dir, out_csv, log_path=None) -> dict[str, int]:
    """Read every *.fasta file in in_dir; one bad file never stops the batch."""
    in_dir = Path(in_dir)
    files = sorted(in_dir.glob("*.fasta"))
    rows = []
    processed = 0
    rejected = 0
    total_records = 0

    handler = None
    if log_path is not None:
        Path(log_path).parent.mkdir(parents=True, exist_ok=True)
        handler = logging.FileHandler(log_path, mode="w", encoding="utf-8")
        handler.setFormatter(logging.Formatter("%(levelname)s %(message)s"))
        LOG.setLevel(logging.INFO)
        LOG.addHandler(handler)

    try:
        for file in files:
            try:
                records = list(read_fasta(file))
            except (OSError, UnicodeDecodeError, FastaFormatError) as exc:
                rejected += 1
                rows.append({
                    "file": file.name,
                    "records": 0,
                    "status": "rejected",
                    "reason": str(exc),
                })
                LOG.warning("rejected %s: %s", file.name, exc)
                continue

            if not records:
                rejected += 1
                rows.append({
                    "file": file.name,
                    "records": 0,
                    "status": "rejected",
                    "reason": "empty file",
                })
                LOG.warning("rejected %s: empty file", file.name)
                continue

            processed += 1
            total_records += len(records)
            rows.append({
                "file": file.name,
                "records": len(records),
                "status": "processed",
                "reason": "",
            })
            LOG.info("processed %s: %d records", file.name, len(records))
    finally:
        if handler is not None:
            LOG.removeHandler(handler)
            handler.close()

    write_csv(rows, out_csv, ["file", "records", "status", "reason"])
    return {
        "processed": processed,
        "rejected": rejected,
        "records": total_records,
    }


def read_fastq(path) -> Iterator[tuple[str, str, str]]:
    """Yield (read_id, sequence, quality) for each 4-line FASTQ record."""
    with open(path, "r", encoding="utf-8", newline="") as f:
        lines = f.readlines()

    i = 0
    while i < len(lines):
        # Skip blank lines between records.
        while i < len(lines) and not lines[i].strip():
            i += 1
        if i >= len(lines):
            break

        if i + 3 >= len(lines):
            raise FastqFormatError(f"{path}: truncated FASTQ record")

        header = lines[i].strip()
        seq = lines[i + 1].strip()
        sep = lines[i + 2].strip()
        qual = lines[i + 3].strip()

        if not header.startswith("@"):
            raise FastqFormatError(
                f"{path}: record header does not start with '@'"
            )
        if not sep.startswith("+"):
            raise FastqFormatError(
                f"{path}: separator line does not start with '+'"
            )
        if len(seq) != len(qual):
            raise FastqFormatError(
                f"{path}: sequence and quality lengths differ"
            )

        read_id = header[1:].split()[0]
        yield read_id, seq, qual
        i += 4


def mean_phred(quality, offset: int = 33) -> float:
    """Return the mean Phred score of a quality string."""
    if not quality:
        raise ValueError("mean_phred needs a non-empty quality string")
    return sum(ord(c) - offset for c in quality) / len(quality)


def main(argv=None) -> int:
    """Command-line entry point for the batch tool."""
    parser = argparse.ArgumentParser(description="Batch-process FASTA files.")
    parser.add_argument("in_dir", help="folder of .fasta files")
    parser.add_argument("--out", default="results", help="output folder")
    args = parser.parse_args(argv)

    in_dir = Path(args.in_dir)
    if not in_dir.is_dir():
        print(f"error: {in_dir} is not a folder", file=sys.stderr)
        return 2

    out_dir = Path(args.out)
    summary = process_directory(
        in_dir,
        out_dir / "processing_log.csv",
        out_dir / "batch.log",
    )
    print(
        f"processed={summary['processed']} "
        f"rejected={summary['rejected']} "
        f"records={summary['records']}"
    )
    return 0 if summary["rejected"] == 0 else 1


if __name__ == "__main__":
    sys.exit(main())