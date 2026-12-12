# AI USE LOG

<!-- SECB3203 prompt log. Policy: PROPOSED - for approval by the SECB3203 course team before circulation to students. Fill in, then run: python tools/check_ai_log.py AI_USE_LOG.md --assessment <key> -->

- Course: SECB3203
- Assessment: <Lab: Lab 3>
- Student name: <full name: MUHAMMAD LUQMAN BIN MOHD AZMI>
- Matric no: <matric: A24CS0138>
- Group ID: <n/a>
- AI level: <1>
- Tools cited: <UTM format, e.g. OpenAI (2026). ChatGPT (GPT-5). Retrieved 12 October 2026 from https://chat.openai.com>

## Declaration (tick exactly one)

- [ ] NIL RETURN: I did not use any generative AI tool for this assessment.
- [X] I used AI. Every interaction that influenced my work is logged below. The log is true and complete.

## Entry 1

- Date: <4/11/2026, 8.20PM>
- Tool: <Tool name, version, access date and URL (UTM citation format)>
- Purpose: <debug, hint>
- Prompt: <I need to write my own tests in test_lab03_own.py for classify_read and trim_low_quality. how do i test these functions so i answer the question properly>
- Output: <The AI suggested testing the exact limits: length 500 (should pass), 11 N bases (should review), and a trim test where the quality score equals the threshold to ensure it is kept, not cut. It also reminded me to test the empty list for the trim function.>
- Verified by: <I ran python -m pytest and all the tests passed. I also ran ruff check src and it said "All checks passed!">
- My change: <I wrote the test functions myself using assert statements for classify_read function. For the trim test, I specifically used a list that was given in the example in the question.>
- Used in: <tests/test_lab03_own.py>

<!-- Copy the whole 'Entry' block for each extra interaction: ## Entry 2, ## Entry 3 ... -->
