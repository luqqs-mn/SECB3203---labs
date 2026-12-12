# AI USE LOG

<!-- SECB3203 prompt log. Policy: PROPOSED - for approval by the SECB3203 course team before circulation to students. Fill in, then run: python tools/check_ai_log.py AI_USE_LOG.md --assessment <key> -->

- Course: SECB3203
- Assessment: Lab 8
- Student name: Muhammad Luqman bin Mohd Azmi
- Matric no: A24CS0138
- Group ID: N/A
- AI level: 1
- Tools cited: Anthropic (2026). Claude. Retrieved 12 December 2026 from https://claude.ai

## Declaration (tick exactly one)

- [ ] NIL RETURN: I did not use any generative AI tool for this assessment.
- [X] I used AI. Every interaction that influenced my work is logged below. The log is true and complete.

## Entry 1

- Date: 12 December 2026, around 9am
- Tool: Anthropic (2026). Claude. Retrieved 12 December 2026 from https://claude.ai
- Purpose: explain, hint
- Prompt: I'm doing Lab 8 and the lecture slides already gave us the exact code for the four functions. I pasted the code into arrays.py but honestly I don't fully get how axis=1 and keepdims=True work in zscore_rows. Why do we need keepdims=True for the math to work?
- Output: It explained that when you take the mean along axis=1, the shape goes from (12, 6) down to (12,). You can't subtract a (12,) from a (12, 6) because the numbers line up against the wrong axis. keepdims=True keeps it as (12, 1), which broadcasts down the columns of each row correctly.
- Verified by: I tested the shapes in the terminal and then ran python -m pytest to make sure zscore_rows passed. I also wrote my own tests using a non-square matrix and a row of identical numbers to prove the 0.0 and nan part works.
- My change: I typed the functions from the slides into my own file. The explanation helped me understand why the `np.divide(..., out=np.zeros_like(x), where=std > 0)` line is written that way instead of just dividing normally. I wrote the test file myself.
- Used in: src/arrays.py — zscore_rows

## Entry 2

- Date: 12 December 2026, around 10.30pm
- Tool: Anthropic (2026). Claude. Retrieved 12 December 2026 from https://claude.ai
- Purpose: explain
- Prompt: For the top_variable function, I don't get why the ranking changes when we use raw counts vs log2p(cpm(counts)). If the most variable gene is just the one with highest variance, why does normalising change the answer?
- Output: It explained that raw counts are mostly dominated by which gene just naturally has the biggest numbers, or which sample was sequenced deeper. After cpm and log2, that scale difference is gone, so the variance actually reflects which gene changes the most between control and stress conditions, not just which one is biggest.
- Verified by: Ran a quick Python script to print the top 3 genes from both versions and compared how the list changes.
- My change: I didn't change the code because the lecture notes were already correct. I just used this to understand the biology behind it, so I can explain it in the Q&A.
- Used in: src/arrays.py — top_variable 