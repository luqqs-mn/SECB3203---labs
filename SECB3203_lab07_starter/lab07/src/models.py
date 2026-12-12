"""Week 7 - classes for biological sequences and samples."""
from sequence_utils import find_motif, gc_content, is_valid_dna, reverse_complement


class DNASequence:
    """A validated, read-only DNA sequence with a name."""

    def __init__(self, name: str, sequence: str):

        sequence = sequence.upper()

        if not is_valid_dna(sequence):
            raise ValueError(f"Invalid DNA sequence for: {name!r}")
        
        self._name = name
        self._sequence = sequence
        
            
        
    @classmethod
    def from_fasta_record(cls, record_id: str, sequence: str) -> "DNASequence":
        """Build an object from a (record_id, sequence) pair such as read_fasta yields."""
        return cls(record_id, sequence)
    
    @property
    def name(self) -> str:
        return self._name
        
    @property
    def sequence(self) -> str:
        return self._sequence
        
    def gc_content(self) -> float:
        return gc_content(self._sequence)
        
    def reverse_complement(self) -> "DNASequence":
        rc_sequence = reverse_complement(self._sequence) 
        return DNASequence(f"{self._name}_rc", rc_sequence)

        
    def find_motif(self, motif: str) -> list[int]:
        return find_motif(self._sequence, motif)

        
    def __len__(self) -> int:
        return len(self._sequence)
    
    def __repr__(self) -> str:
        return f"DNASequence(name={self._name!r}, sequence={self._sequence!r})"
    
    def __eq__(self, other: object) -> bool:
        if not isinstance(other, DNASequence):
            return NotImplemented
        return (self._name, self._sequence) == (other._name, other._sequence)  # type: ignore[attr-defined]
    
    def __hash__(self) -> int:
        return hash((self._name, self._sequence))

class BiologicalSample:
    """Sample metadata plus a validated sequence and analysis results (composition)."""

    def __init__(self, sample_id: str, group: str, dna: DNASequence):
        if not isinstance(dna, DNASequence):
            raise TypeError("dna must be a DNASequence")
        self._sample_id = sample_id
        self._group = group
        self._dna = dna
        self._results: dict = {}

    @property
    def sample_id(self) -> str:
        return self._sample_id

    @property
    def group(self) -> str:
        return self._group

    @property
    def dna(self) -> DNASequence:
        return self._dna

    def add_result(self, name: str, value) -> None:
        self._results[name] = value

    
    @property
    def results(self) -> dict:
        """A copy, so callers cannot change the stored results by accident."""
        return dict(self._results)

    def to_dict(self) -> dict:
        d = {
            "sample_id": self._sample_id,
            "group": self._group,
            "length": len(self._dna),
            "gc_percent": round(self._dna.gc_content(), 2),
        }
        d.update(self._results)
        return d


class SampleCollection:
    """An ordered collection of samples with unique ids."""

    def __init__(self):
        self._samples: list[BiologicalSample] = []
        self._ids: set[str] = set()

    def add(self, sample: BiologicalSample) -> None:
        if sample.sample_id in self._ids:
            raise ValueError(f"Duplicate sample id: {sample.sample_id!r}")
        self._samples.append(sample)
        self._ids.add(sample.sample_id)

    def __len__(self) -> int:
        return len(self._samples)

    def __iter__(self):
        return iter(self._samples)

    def by_group(self, group: str) -> list[BiologicalSample]:
        return [s for s in self._samples if s.group == group]

    def summary(self) -> dict[str, int]:
        """Number of samples per group, sorted by group name."""
        counts: dict[str, int] = {}
        for s in self._samples:
            counts[s.group] = counts.get(s.group, 0) + 1
        return dict(sorted(counts.items()))
