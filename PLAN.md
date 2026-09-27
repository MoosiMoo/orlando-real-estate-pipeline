# V3 Plan: Orlando Real Estate Pipeline, Written by Me

## Why V3 Exists

V0 proved the idea. V1 cleaned it up. V3 is about ownership: I write every line,
I can explain every line, and I understand why each piece exists.

## Ground Rules

1. I type the code. Claude explains, asks questions, and reviews. No code dumps.
2. One concept per session.
3. Trace it by hand before running it.
4. Before moving on, I explain it back in plain English.
5. V1 is the answer key. I only look at V1 code after writing my own version.
6. V1's docs are the spec: `project_definition.md`, `metric_definitions.md`,
   `data_sources.md`, `database/schema.sql`.
7. Start with 1 zip code, then grow to 11.

## How a Session Works (60 to 90 minutes)

1. Recap last session in two or three sentences, from memory.
2. Learn one new idea with a tiny example.
3. Work it by hand on paper with a few real rows.
4. Write the code myself.
5. Run it and compare to the hand result.
6. Explain it back, then add a line to the Learning Log below.

## Pace

About 2 to 3 hours a week, so 2 sessions. Most phases take 2 to 4 sessions.
Expect roughly 5 to 6 months to reach a working pipeline. Slow is on purpose.

## Phases

### Phase 0: Tools and Setup
- Learn: what a terminal, folder path, virtual environment, and git are for.
- Build: a venv, a git repo, and a `hello.py` that prints something.
- Done when: I can create and activate a venv and commit a file without notes.

### Phase 1: Python Basics, Using Real Estate Examples
- Learn: variables, strings, numbers, lists, dictionaries, if/else, for loops, functions.
- Build: small practice files using made-up home prices and zip codes.
- Done when: I can write a function that takes two prices and returns percent change.

### Phase 2: Reading the Data
- Learn: files, CSVs, what a row and a column are.
- Build: read the Redfin CSV (already on disk from V1) and print rows for one zip.
- Done when: I can find the latest median sale price for 32765 with my own code.

### Phase 3: config.py
- Learn: one source of truth, importing from another file.
- Build: `config.py` with the 11 zip codes and file paths.
- Done when: I can explain how this prevents V0's 10 vs 11 zip code bug.

### Phase 4: pandas
- Learn: DataFrames, filtering, sorting, grouping.
- Build: redo Phase 2 with pandas, then do it for all 11 zips.
- Done when: I can explain what my pandas code does line by line.

### Phase 5: First Metrics
- Learn: turning a formula from `metric_definitions.md` into a function.
- Build: price change year over year and months of supply, first by hand, then in code.
- Done when: my code matches my hand calculations.

### Phase 6: SQLite and SQL
- Learn: tables, rows, SELECT, WHERE, INSERT, why a database beats a pile of CSVs.
- Build: create the database from a simplified schema and load Redfin rows.
- Done when: I can write a SQL query that answers a real market question.

### Phase 7: Validation
- Learn: checking data before trusting it, raising errors, the phantom future metrics bug.
- Build: checks for missing zips, empty fields, and the data window.
- Done when: I can break the data on purpose and watch my check catch it.

### Phase 8: Scoring
- Learn: min-max normalization and weighted scores, by hand first.
- Build: market temperature score, then buyer, seller, investor scores.
- Done when: I can explain why a zip got its score.

### Phase 9: Tests
- Learn: pytest, and why tests are proof, not busywork.
- Build: tests for my metric and scoring functions.
- Done when: I can write a test that fails, then fix the code so it passes.

### Phase 10: Pipeline and Dashboard
- Learn: tying stages together, logging, generating HTML from data.
- Build: `run_pipeline.py` and a simple dashboard.
- Done when: one command runs everything and I can explain each stage.

### Phase 11: Beyond V1
- Census data, distressed property data, AI summaries, ML classification.
- Plan this once Phase 10 is done.

## Current Status

- Phase: 1 (in progress)
- Next session: Phase 1, part 2: strings

## Learning Log

Add one entry per session: date, what I learned, and one question I still have.

| Date | Phase | What I learned (my words) | Open question |
|---|---|---|---|
### 9-24-26 | phase 0: 
                    -each projects get its own venv allowing for its own versions of applications not colliding with another project.
                    -venv stays out of git its machine specific, its huge, and its rebuildable. 
                    -Every new terminal window starts deactivated
                        go to folder and source venv/bin/activate
                    -git add - adds files for snapshot
                    -git commit -m " ..." - add your message decribing what changed in that snapshot
                    -A label (the name of the setting): user.name
                    -A value (what you're setting it to): "Tylice"   
            | phase 1: variables 
                    -Python had an error but did not give one, most dangerous kinds of errors. 
                        Python a comma separates values so for median price 450000 should be written as so without comma
                    -when i did the math for price per sqft, i had them flipped and saw the output made no sense and flipped it automatically.
                    -In this phase also learned that using zip codes as strings is important. Math is never done with it is a label not a number. 
                        Boston zip code 02134 would lose leading zero throwing an error.
9-27-26             the code :.2f formats numbers to show 2 decimals, :, adds thousands commas both being for display only
                    if you use those it will not change the value just the display my pipeline depends on a specific rule in relation
                        do all math with full values and round only at the end for display
                    Why does this machine care if i have an open question? this log is already alot it feels like. just my temporary feelings
                        