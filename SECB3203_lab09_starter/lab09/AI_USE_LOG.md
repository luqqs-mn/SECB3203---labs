# AI USE LOG

<!-- SECB3203 prompt log. Policy: PROPOSED - for approval by the SECB3203 course team before circulation to students. Fill in, then run: python tools/check_ai_log.py AI_USE_LOG.md --assessment <key> -->

- Course: SECB3203
- Assessment: Lab 9
- Student name: Muhammad Luqman Bin Mohd Azmi
- Matric no: A24CS0138
- Group ID: 
- AI level: 1
- Tools cited:  Anthropic (2026). Claude (Claude Sonnet 5.6). Retrieved 27 December 2026 from https://claude.ai

## Declaration (tick exactly one)

- [ ] NIL RETURN: I did not use any generative AI tool for this assessment.
- [x] I used AI. Every interaction that influenced my work is logged below. The log is true and complete.

## Entry 1
- Date: 27 December 2026
- Tool: Claude Sonnet 5.6 (Anthropic), https://claude.ai
- Purpose: debug
- Prompt: "i already have a github repo for this course special for labs. guide me one by one until completion of this lab." / "whats wrong"
- Output: Step plan from the lab brief; explained that Python 3.15 broke the numpy install; gave commands to set up Python 3.13 and commit.
- Verified by: Installed requirements and ran pytest.
- My change: Used Python 3.13 and rebuilt .venv.
- Used in: Environment setup

## Entry 2
- Date: 27 December 2026
- Tool: Claude Sonnet 5.6 (Anthropic), https://claude.ai
- Purpose: review
- Prompt: "here" (with src/tables.py pasted) / "lets continue"
- Output: Hint for load_expression; review of tables.py (row order, blank values, indentation); outline of tests to write.
- Verified by: Ran pytest (9 passed) and ruff check src (no issues).
- My change: Kept my code as it was and did not apply the review suggestions.
- Used in: src/tables.py, tests/test_lab09_tables.py

## Entry 3
- Date: 27 December 2026
- Tool: Claude Sonnet 5.6 (Anthropic), https://claude.ai
- Purpose: generate-text
- Prompt: "suggest what to put on readme" / "Ai log make at most 3 entry will ya"
- Output: Suggested README text and drafted these log entries.
- Verified by: <how you checked them>
- My change: <what you edited>
- Used in: README.md, AI_USE_LOG.md
<!-- Copy the whole 'Entry' block for each extra interaction: ## Entry 2, ## Entry 3 ... -->
