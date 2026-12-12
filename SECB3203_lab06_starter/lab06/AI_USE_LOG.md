# AI USE LOG

<!-- SECB3203 prompt log. Policy: PROPOSED - for approval by the SECB3203 course team before circulation to students. Fill in, then run: python tools/check_ai_log.py AI_USE_LOG.md --assessment <key> -->

- Course: SECB3203
- Assessment: <Lab 6>
- Student name: <MUHAMMAD LUQMAN BIN MOHD AZMI>
- Matric no: <A24CS0138>
- Group ID: <n/a>
- AI level: <1>
- Tools cited: <Anthropic (2026). Claude. Retrieved 18 November 2026 from https://claude.ai>

## Declaration (tick exactly one)

- [ ] NIL RETURN: I did not use any generative AI tool for this assessment.
- [X] I used AI. Every interaction that influenced my work is logged below. The log is true and complete.

## Entry 1

- Date: <18 November 2026, 11.00am>
- Tool: <Anthropic (2026). Claude. Retrieved 18 November 2026 from https://claude.ai>
- Purpose: <explain, hint>
- Prompt: <For process_directory in batch.py, the spec says "one bad file never stops the batch" im not sure where the try/except is supposed to be. the spec says a new run overwrites the log and never writes into the log of another run, but i dont really understand how to make that happen.>
- Output: <The AI explained that the try/except has to go INSIDE the for loop, so each file gets its own try block and one file raising an exception only ends that iteration, and the loop continues to the next file. for the logging side it explained that logging.basicConfig only configures the root logger once per program, so you can't use it for "one log file per run". Instead you attach a FileHandler in mode="w" to a named logger, and then remove the handler in a finally block, otherwise the next call would end up with two handlers and write duplicate lines.>
- Verified by: <Ran python -m pytest -v and the two visible read_fasta tests passed after my fix. I also tested it by hand on a multi-record file to make sure the last record appeared at the end, not just the first few.>
- My change: <The try/except placement was the main thing that clicked. i looked at the logging docs to understand why addHandler and removeHandler need to be paired, and then typed the code. i also decided to keep the log format as %(levelname)s %(message)s so each line shows the level and the file name like the spec asks.>
- Used in: <src/bio_io.py>

## Entry 2

- Date: <17 November 2026, around 2pm>
- Tool: <Anthropic (2026). Claude. Retrieved 18 November 2026 from https://claude.ai>
- Purpose: <explain, hint>
- Prompt: <im working on read_fasta in bio_io.py for and I dont really get how to keep track of the current record while reading the file line by line, can you explain what state variables I actually need and where each yield should go?>
- Output: <The AI explained that I need two state variables, which is current_id (the id of the record im currently building) and chunks (a list of sequence pieces for that record). it also explained that a generator pauses at each yield and only resumes when the caller asks for the next record, which is why the file does not have to fit in memory all at once.>
- Verified by: <Ran python -m pytest -v and the visible test_batch_survives_one_bad_file test passed. i also ran process_directory twice in a row against data/river and checked that batch1.log had exactly 3 lines the second time, not 6. This confirmed the handler was actually being removed cleanly between runs.>
- My change: <The try/except placement was the main thing that clicked. i looked at the logging docs to understand why addHandler and removeHandler need to be paired, and then typed the code. i also decided to keep the log format as %(levelname)s %(message)s so each line shows the level and the file name like the spec asks.>
- Used in: <src/batch.py>

<!-- Copy the whole 'Entry' block for each extra interaction: ## Entry 2, ## Entry 3 ... -->
