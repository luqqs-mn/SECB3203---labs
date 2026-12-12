# AI USE LOG

<!-- SECB3203 prompt log. Policy: PROPOSED - for approval by the SECB3203 course team before circulation to students. Fill in, then run: python tools/check_ai_log.py AI_USE_LOG.md --assessment <key> -->

- Course: SECB3203
- Assessment: <Lab 5>
- Student name: <MUHAMMAD LUQMAN BIN MOHD AZMI>
- Matric no: <A24CS0138>
- Group ID: <n/a>
- AI level: <1>
- Tools cited: <Anthropic (2026). Claude. Retrieved 18 November 2026 from https://claude.ai>

## Declaration (tick exactly one)

- [ ] NIL RETURN: I did not use any generative AI tool for this assessment.
- [X] I used AI. Every interaction that influenced my work is logged below. The log is true and complete.

## Entry 1

- Date: <17 November 2026, 2.00pm>
- Tool: <Anthropic (2026). Claude. Retrieved 18 November 2026 from https://claude.ai>
- Purpose: <explain, hint>
- Prompt: <i dont know what find_motif function wants. what does it mean by return every start position with overlapping matches, i though of doing a loop but im lost. help me explain the ocerlap part>
- Output: <The AI explained that "overlapping" just means you check every starting position, stepping the index by 1 (not by len(motif)), and compare a slice sequence[i:i+len(motif)] to the motif. The range of valid starting positions is range(len(sequence) - len(motif) + 1), which automatically becomes empty if the motif is longer than the sequence (so it returns []). It also suggested making the sequence and motif both uppercase first so the comparison is case-insensitive, and checking for an empty motif before the loop so we can raise ValueError.>
- Verified by: <Ran python -m pytest -v to make sure the visible find_motif test passed, and also tested manually with find_motif("AAAA", "AA") which printed [0, 1, 2] (that's the overlapping case), find_motif("ATGC", "ATGCATGC") which printed [] (motif longer than sequence), and find_motif("atgcatgc", "ATGC") which printed [0, 4] (lowercase works).>
- My change: <wrote the function myself after the AI helped me with the explanation. I ended up with a list comprehension inside a range, using len(motif) for the slice length (not a hard-coded 2 or 3), and i used s[i:i+k] == m as the check.>
- Used in: <src/sequence_utils.py>

<!-- Copy the whole 'Entry' block for each extra interaction: ## Entry 2, ## Entry 3 ... -->
