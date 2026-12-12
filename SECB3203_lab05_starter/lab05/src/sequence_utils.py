"""Reusable DNA sequence utilities for BioPyLearn."""

DNA_BASES = frozenset("ACGT")
COMPLEMENT = str.maketrans("ACGT", "TGCA")


def clean_sequence(raw: str) -> str:
    """Upper-case raw text and drop spaces, digits and newlines."""
    return "".join(ch for ch in raw.upper() if ch.isalpha())


def is_valid_dna(sequence: str, allow_n: bool = False) -> bool:
    """True for a non-empty string of A, C, G, T (N if allowed)."""
    if not sequence:
        return False
    sequence = sequence.upper()
    if allow_n:
        allowed = set("ACGTN")
    else:
        allowed = set("ACGT")
    return set(sequence) <= allowed


def gc_content(sequence: str) -> float:
    """Return GC percentage (0-100); ValueError if invalid."""
    if not is_valid_dna(sequence):
        raise ValueError("Invalid DNA sequence")
    sequence = sequence.upper()
    gc_count = sequence.count("G") + sequence.count("C")
    return (gc_count / len(sequence)) * 100


def reverse_complement(sequence: str) -> str:
    """Return the reverse complement; ValueError if invalid."""
    if not is_valid_dna(sequence):
        raise ValueError("reverse_complement needs a non-empty, valid DNA sequence")
    complemented = sequence.upper().translate(COMPLEMENT)
    return complemented[::-1]


def find_motif(sequence: str, motif: str) -> list[int]:
    """Return every 0-based start of motif (overlaps allowed)."""
    if not is_valid_dna(sequence):
        raise ValueError("Invalid DNA sequence")
    if not is_valid_dna(motif):
        raise ValueError("Invalid motif")
    sequence = sequence.upper()
    motif = motif.upper()
    positions = []
    start = 0
    while True:
        pos = sequence.find(motif, start)
        if pos == -1:
            break
        positions.append(pos)
        start = pos + 1
    return positions
