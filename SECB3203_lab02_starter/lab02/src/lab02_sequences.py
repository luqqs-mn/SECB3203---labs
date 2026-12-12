"""Lab 2 - biological sequences as strings (becomes sequence_utils.py in Week 5)."""

DNA_BASES = frozenset("ACGT")


def clean_sequence(raw: str) -> str:
    """Upper-case raw text and keep letters only."""
    return "".join(char for char in raw.upper() if char.isalpha())


def is_valid_dna(seq: str, allow_n: bool = False) -> bool:
    """True for a non-empty string of A, C, G, T (and N when allowed)."""
    seq = seq.upper()

    if allow_n:
        allowed = DNA_BASES | {"N"}
    else:
        allowed = DNA_BASES

    return bool(seq) and all(char in allowed for char in seq)


def gc_content(seq: str) -> float:
    """Return GC percentage (0-100); ValueError if empty or not A/C/G/T."""
    seq = seq.upper()
    if not is_valid_dna(seq):
        raise ValueError("Invalid DNA sequence")

    gc_count = seq.count("G") + seq.count("C")
    return (gc_count / len(seq)) * 100


def transcribe(dna: str) -> str:
    """Return the RNA copy of a DNA sequence (T becomes U)."""
    dna = dna.upper()
    if not is_valid_dna(dna):
        raise ValueError("Invalid DNA sequence")
    return dna.replace("T", "U")

#return every 0-based start position where motif occurs in seq
def find_motif(seq: str, motif: str) -> list[int]:
    """Return every 0-based start of motif in seq (overlaps allowed)."""
    if motif == "":
        raise ValueError("Motif cannot be empty")
    seq = seq.upper()
    motif = motif.upper()

    positions = []
    start = 0
    while True:
        index = seq.find(motif, start)
        if index == -1:
            break
        positions.append(index)
        start = index + 1  # Allow overlaps by moving start to the next position
    return positions

