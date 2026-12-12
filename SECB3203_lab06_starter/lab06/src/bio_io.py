"""Week 6 - reading FASTA and CSV safely."""
import csv
from collections.abc import Iterator
from pathlib import Path


class FastaFormatError(ValueError):
    """Raised when a FASTA file does not follow the format."""


def read_fasta(path) -> Iterator[tuple[str, str]]:
    """Yield (record_id, sequence) for every record in a FASTA file."""
    current_id = None
    chunks = []

    with open(path, "r", encoding="utf-8") as f:
        for raw_line in f:
            line = raw_line.strip()
            if not line:
                continue

            if line.startswith(">"):
                if current_id is not None:
                    if not chunks:
                        raise FastaFormatError(
                            f"{path}: record {current_id!r} has no sequence"
                        )
                    yield current_id, "".join(chunks)

                header = line[1:].strip()
                if not header:
                    raise FastaFormatError(
                        f"{path}: empty header at '>' line"
                    )
                current_id = header.split()[0]
                chunks = []
                continue

            if current_id is None:
                raise FastaFormatError(
                    f"{path}: sequence data before the first header"
                )
            chunks.append(line.upper())

    if current_id is not None:
        if not chunks:
            raise FastaFormatError(
                f"{path}: record {current_id!r} has no sequence"
            )
        yield current_id, "".join(chunks)


def read_csv_records(path) -> list[dict[str, str]]:
    """Read a CSV file into a list of dictionaries (all values are strings)."""
    with open(path, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        return [dict(row) for row in reader]


def write_csv(rows: list[dict], path, fieldnames: list[str]) -> None:
    """Write rows to a CSV file, creating the parent folder if needed."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)