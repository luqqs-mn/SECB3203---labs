# AI USE LOG

<!-- SECB3203 prompt log. Policy: PROPOSED - for approval by the SECB3203 course team before circulation to students. Fill in, then run: python tools/check_ai_log.py AI_USE_LOG.md --assessment <key> -->

- Course: SECB3203
- Assessment: <Lab 4>
- Student name: <full name: MUHAMMAD LUQMAN BIN MOHD AZMI>
- Matric no: <matric: A24CS0138>
- Group ID: <n/a>
- AI level: <1>
- Tools cited: <Anthropic (2026). Claude. Retrieved 14 November 2026 from https://claude.ai>

## Declaration (tick exactly one)

- [ ] NIL RETURN: I did not use any generative AI tool for this assessment.
- [x] I used AI. Every interaction that influenced my work is logged below. The log is true and complete.

## Entry 1

- Date: <13 November 2026, 8.00pm>
- Tool: <Anthropic (2026). Claude. Retrieved 14 November 2026 from https://claude.ai>
- Purpose: <debug>
- Prompt: <My lookup.py raised this error when I ran pytest: `NameError: name 'AMINO_ACIDS' is not defined` at the line `zip(itertools.product(_BASES, repeat=3), AMINO_ACIDS)`. Why?>
- Output: <The starter file defines the amino-acid string as `_AMINO`, not `AMINO_ACIDS`. The name on the right-hand side of `zip` must match a variable that actually exists in the file.>
- Verified by: <Ran `python -m pytest -v` after the change; the collection error disappeared and T3 tests passed.>
- My change: <Replaced `AMINO_ACIDS` with `_AMINO` (the starter's own name). I also fixed two small style issues in the same file (`raise ValueError ("...")` → no space, and `return{}` → `return {}`) so that `ruff check src` was clean.>
- Used in: <src/lookup.py — CODON_TABLE>

## Entry 2

- Date: <14 November 2026, 10.30am>
- Tool: <Anthropic (2026). Claude. Retrieved 14 November 2026 from https://claude.ai>
- Purpose: <debug>
- Prompt: <One of my own tests in tests/test_lab04_own.py fails with `AssertionError: assert [1, 9] == [1.9]` on the line `assert [v.pos for v in sorted_vs[:2]] == [1.9]`. My code looks right — what is wrong?>
- Output: <`1.9` is a single float literal (one point nine); `1, 9` is two separate integers in a list. The test expectation should be `[1, 9]` because the two variants on chromosome "2" have positions 1 and 9>
- Verified by: <Ran `python -m pytest tests/test_lab04_own.py -v` after the fix — all 4 own tests passed. Then ran `python -m pytest -v` — 9 passed total (5 visible + 4 own).>
- My change: <Changed `[1.9]` to `[1, 9]` in my own test. The implementation in panel.py was not changed — the bug was only in my test file.>
- Used in: <tests/test_lab04_own.py — test_sort_variants_chromosome_order_with_x_and_m>
