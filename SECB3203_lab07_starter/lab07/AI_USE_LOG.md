# AI USE LOG

<!-- SECB3203 prompt log. Policy: PROPOSED - for approval by the SECB3203 course team before circulation to students. Fill in, then run: python tools/check_ai_log.py AI_USE_LOG.md --assessment <key> -->

- Course: SECB3203
- Assessment: Lab 7
- Student name: MUHAMMAD LUQMAN BIN MOHD AZMI
- Matric no: A24CS0138
- Group ID: N/A
- AI level: 1 (AI as tutor)
- Tools cited: Anthropic (2026). Claude. Retrieved 27 November 2026 from https://claude.ai

## Declaration (tick exactly one)

- [ ] NIL RETURN: I did not use any generative AI tool for this assessment.
- [X] I used AI. Every interaction that influenced my work is logged below. The log is true and complete.

## Entry 1

- Date: 26 November 2026, 8.00pm
- Tool: Anthropic (2026). Claude. Retrieved 27 November 2026 from https://claude.ai
- Purpose: explain, debug
- Prompt: this is lab7 for programming for bioinformatics, guide me with it im using vs code for each tasks. keep in mind that im an amateur in python so some basic things still require guidance for me
- Output: It walked me through the lab step by step — explaining what each class and method was supposed to do (DNASequence, BiologicalSample, SampleCollection) and pointing out bugs in my code as I went. For example, it caught that gc_content was passing self._name instead of self._sequence, and it explained why my __eq__ method was getting an IndentationError from mixing tabs and spaces.
- Verified by: Ran python -m pytest after each fix. The visible tests gradually went from all failing to 5 passed. Also checked ruff check src reported no issues.
- My change: I typed all the code myself. The AI reviewed it and gave hints when I got stuck (e.g. why cls matters in from_fasta_record, why __hash__ must be defined if __eq__ is, why BiologicalSample uses composition). I rewrote my gc_content and __eq__ methods after the explanations. The overall structure (which methods belong on which class) came from the lab spec, not the AI.
- Used in: src/models.py — DNASequence, BiologicalSample, SampleCollection


## Entry 2

- Date: 27 November 2026, 11.00am
- Tool: Anthropic (2026). Claude. Retrieved 27 November 2026 from https://claude.ai
- Purpose: explain
- Prompt: The lab says BiologicalSample should not be a subclass of DNASequence. I understand "has a" vs "is a" in theory but I don't get why it matters here. What actually goes wrong if BiologicalSample inherits from DNASequence instead of holding one?
- Output: It explained that inheritance means "is a specialised kind of" — a BiologicalSample is not a special kind of DNA sequence, it's a sample that contains one along with metadata and results. If BiologicalSample inherited from DNASequence, it would inherit methods like reverse_complement() and gc_content() that don't really make sense on a sample, and every sample would have to pass DNA validation in a way that conflicts with how samples are constructed. Composition keeps the two classes independent.
- Verified by: Wrote BiologicalSample with self._dna = dna in __init__ (composition) and tested it with the visible tests — sample.dna.sequence and sample.dna.gc_content() both worked through the composition path.
- My change: I accepted the explanation and kept composition. I also added the isinstance(dna, DNASequence) check in __init__ so that passing a plain string (like "ATGC") raises TypeError, which is a direct benefit of composition — the sample knows its dna must be a DNASequence object, not just any string that happens to look valid.
- Used in: src/models.py — BiologicalSample
