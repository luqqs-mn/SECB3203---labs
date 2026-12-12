# AI USE LOG

<!-- SECB3203 prompt log. Policy: PROPOSED - for approval by the SECB3203 course team before circulation to students. Fill in, then run: python tools/check_ai_log.py AI_USE_LOG.md --assessment <key> -->

- Course: SECB3203
- Assessment: <Lab 2>
- Student name: <Muhammad Luqman Bin Mohd Azmi>
- Matric no: <A24CS0138>
- Group ID: <n/a>
- AI level: <1>
- Tools cited: <UTM format, e.g. OpenAI (2026). ChatGPT (GPT-5). Retrieved 12 October 2026 from https://chat.openai.com>

## Declaration (tick exactly one)

- [ ] NIL RETURN: I did not use any generative AI tool for this assessment.
- [x] I used AI. Every interaction that influenced my work is logged below. The log is true and complete.

## Entry 1

- Date: <2/11/2026, 8.33pm>
- Tool: <Deepseek, DeepSeek [Large language model]. Retrieved 2 November 2026 from https://chat.deepseek.com>
- Purpose: <hint>
- Prompt: <how to solve for find_motif, explained to me the logic behind it and guide me on solving it>
- Output: <The AI explained that i can use a while loop with str.find(motif, start) and told me to move the start index forward by exactly +1 (instead of len(motif)) every time i find a match.>
- Verified by: <I ran python -m pytest to make sure that i passed the test>
- My change: <I wrote the while loop based on the hint, and i added .upper() function to both of the sequences and motif si that it will pass the uppercase requirement>
- Used in: <src/lab02_sequences.py in the find_motif section>

## Entry 2

- Date: <2/11/2026, 9.41pm>
- Tool: <Deepseek, DeepSeek [Large language model]. Retrieved 2 November 2026 from https://chat.deepseek.com>
- Purpose: <debug>
- Prompt: <my pytest is failing and it keeps telling me ModuleNotFoundError for lab02_sequences>
- Output: <The AI said that pytest does not automatically know to look in the src folder, it suggest that i redirect to another subfolder which is lab02>
- Verified by: <i ran the test in the terminal after typing cd lab02 and the error went away>
- My change: <instead of directing into lab02_sequences, i changed the direction into lab02>
- Used in: <src/lab02_sequences.py>

## Entry 3

- Date: <2/11/2026, 10.50pm>
- Tool: <Deepseek, DeepSeek [Large language model]. Retrieved 2 November 2026 from https://chat.deepseek.com>
- Purpose: <test-plan>
- Prompt: <How should i write my own three tests for find_motif in test_lab_02_sequences.py. i need the normal one, boundary one and invalid one>
- Output: <The AI showed me how to use standard assert statements for the normal and boundary cases, and explained how to use with pytest.rasie(ValueError): to test for the empty motif error>
- Verified by: <i ran pytest and all 8 tests passed, i also ran ruff check src and the program showed "All checks passed!">
- My change: <I wrote the test functions myself using the AI's structure and i picked several strings sequences to test the program i wrote>
- Used in: <tests/test_lab02_sequences.py>


<!-- Copy the whole 'Entry' block for each extra interaction: ## Entry 2, ## Entry 3 ... -->
