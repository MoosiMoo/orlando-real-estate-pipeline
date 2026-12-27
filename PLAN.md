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

## How a Session Works

1. Guided work: build the next pipeline feature step by step.
2. Discussion: walk through what I built and why each piece works.
3. Practice: short exercises on the new ideas, only if useful.
4. Log entry first, then ONE commit with the code and the log together.

## Pace
- Short, frequent sessions beat long gaps: the 4-week break cost more
  than any hard concept.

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

- Done: Phases 0 to 3 and 5 to 10.
- Phase 4 (pandas) skipped for now: used the csv module and SQL instead.
- Pipeline: prepare → load → validate → report → dashboard.
- V3 is on GitHub.
- Next: Phase 11, the last phase. After that, V3 is complete.

## Current Status

- Done: Phases 0 to 3 and 5 to 10.
- Phase 4 (pandas) skipped for now: used the csv module and SQL instead.
- Pipeline: prepare → load → validate → report → dashboard.
- V3 is on GitHub.
- Next: Phase 11, the last phase. After that, V3 is complete.

## Learning Log

One entry per session: the date and what I learned, in my own words.

### 9-24-26 | Phase 0: tools and setup
- Each project gets its own venv, allowing its own versions of packages without colliding with another project.
- venv stays out of git: it's machine specific, it's huge, and it's rebuildable.
- Every new terminal window starts deactivated
    go to folder and source venv/bin/activate
- git add - adds files for snapshot
- git commit -m " ..." - add your message describing what changed in that snapshot
- A label (the name of the setting): user.name
- A value (what you're setting it to): "Tylice"

### 9-24-26 | Phase 1: variables
- Python had an error but did not show one: the most dangerous kind of error.
    In Python a comma separates values, so a median price should be written 450000, without the comma.
- When I did the math for price per sqft, I had it flipped, saw the output made no sense, and flipped it back.
- Zip codes should be strings. Math is never done with them: a zip is a label, not a number.
    Boston's 02134 would lose its leading zero as a number.

### 9-27-26 | Phase 1: strings
- :.2f shows 2 decimals and :, adds thousands commas. Both are display only:
  they change how the value looks, not the value itself.
- My pipeline depends on this rule: do all math with full values, and round
  only at the end, for display.

### 9-28-26 | Phase 1: lists, loops, if, functions (checkpoint)
- A loop reads like English: "for each ONE in MANY." The name after `for`
  is one item. The name after `in` is the whole list.
- Inside the loop, use the one-item name, not the list name.
  home["price"] = right. homes["price"] or homes[0] = wrong.
- A list of dictionaries = rows of labeled data. Same shape as a CSV.
- Dictionary rows need label: value pairs, and a comma after each row.
- Lines inside a loop run top to bottom. Output comes out in that same order,
  so a label goes AFTER the line it belongs under.
- A function with `return` hands back a value. Call it: result = func(a, b)
- Blank reps show what I actually know vs. what I only followed along with.

### 9-29-26 | Phase 2: reading the Redfin CSV
- CSV = spreadsheet saved as text. Line 1 is the header (labels),
  every other line is one row (values).
- csv.DictReader turns each row into a dictionary. Everything comes in as a
  STRING, even numbers. Zip codes come in as strings for free.
- Filter = loop + if. `if row_zip == "32765":` then .append(row) to a new list.
- Empty list goes ABOVE the loop, or it gets reset every round.
- Rows are not in date order. Sort with .sort(key=get_date).
  YYYY-MM-DD dates sort correctly as text.
- Indentation decides WHEN a line runs: under `for` = every round,
  under `if` = only when true, left edge = once, after the loop.

### 9-30-26 | Phase 2: first real metric, YoY price change
- After sorting: [0] = oldest, [-1] = newest, [-13] = same month a year ago.
- -13 assumes no missing months. Always check the two dates are a year apart.
- float() turns price strings into numbers so I can do math.
- YoY % = (new - old) / old * 100. Did it by hand first, then in code.
- `def` only stores the recipe. Nothing runs until the function is called.
- `return` exits the function right away. Put it after the loop, not inside it.
- Turned it into yoy_change(rows, zip_code) and looped over all 11 zips.
  Up: 32814 +26.9%, 32789 +18.9%, 32801 +13.5%, 34747 +5.2%. Oviedo -11.8%.

### 10-1-26 | Phase 3 + 5: config.py, second metric (2:03 to 2:36 PM, 33 min)
- Blank rep #3: filter + append written clean. Append the whole row, not one field.
- config.py at the project root holds shared settings (ZIP_CODES, REDFIN_CSV).
  ALL CAPS = a setting. Import with: from config import ZIP_CODES, REDFIN_CSV
- First real project file: yoy_report.py (not practice).
- A function only sees what's passed into its parentheses. Each function
  needs its own inputs, like every CMA needs the data + the neighborhood.
- Months of supply = inventory / monthly sales pace.
- BUG FOUND: Redfin homes_sold is a 90-day (3-month) total, not monthly.
  My gut said 0.85 months made no sense for a cooling market, and I was right.
  Fix: inventory / (homes_sold / 3). V1 had this wrong.
- Know what every column means before trusting math on it.
- File layout: imports, load data, functions, then the loop at the bottom.

What the two metrics mean:
- YoY price change: is the median sale price higher or lower than the same
  month last year? + = prices rising, - = prices falling. Bigger number =
  bigger move. One month's median can be skewed by which homes sold.
- Months of supply: how long to sell all listings at the current pace.
  Under 3 = seller's market, 3 to 6 = balanced, over 6 = buyer's market.
  Higher supply = buyers have leverage, downward pressure on prices.
- Together: if they agree (Baldwin Park: +26.9%, 1.8 mo) the signal is strong.
  If they disagree (Downtown: +13.5%, 8.1 mo) dig deeper first.
  Supply often moves first, and prices follow.

### 10-28-26 | Re-entry after 4 weeks (1:04 to 1:36 PM, 32 min)
- Blank rep #4: count_sales(sales, zip_code). Filter + append inside a
  function, return len(matches) after the loop.
- Read a value OUT of a row: row_zip = sale["zip_code"].
  Writing sale = zip_code overwrites the row instead.
- A method needs parentheses to run: matches.append(sale), not matches.append
- A bare `return` hands back None. Return the actual value.
- Calculating isn't showing. Nothing appears without a print.
- Rusty after the break, but the placement (where lines go) held up.

### 11-2-26 | Phase 5: helper function + third metric (3:26 to 3:50 PM)
- Duplicate code = two places to fix bugs. Moved filter + sort into
  get_zip_rows(rows, zip_code), which returns the LIST (not len).
- yoy_change and months_of_supply now call the helper in one line.
- Refactor check: output must be exactly the same before and after.
- Added sale_to_list: under 100% = selling below asking, buyers negotiate.
- % in Python is REMAINDER, not percent. Use * 100. Wrong one = silent bug.
- f-string: one quote after f, one before ). An extra " closes it early.
- Every zip is under 100% sale-to-list. Downtown 94.9% + 8.1 months supply
  says buyer's market, so its +13.5% price jump is likely sales mix.

### 11-7-26 | Phase 6: SQLite (3:17 to 3:49 PM, 32 min)
- A database is a file of tables. SQLite is built into Python: import sqlite3
- conn = sqlite3.connect("file.db") opens it (creates it if missing).
- CREATE TABLE IF NOT EXISTS name (col TYPE, ...): TEXT for text, REAL for decimals.
- INSERT INTO table VALUES (...) adds a row. conn.commit() saves.
- DELETE FROM table clears it, so reruns don't pile up duplicate rows.
- SELECT * FROM table WHERE col = 'x' = my loop + if + append in one line.
- SQL compares with one =. Text in SQL uses single quotes.
- COUNT(*) counts rows. .fetchall() = all rows, .fetchone() = one row.
- SQLite returns rows as tuples: (2,). Use [0] to get the number.
- Placeholders: VALUES (?, ?, ?) plus a tuple of values. Never glue SQL strings.
- Loaded all 1,881 Redfin rows into data/market.db. Count matched the CSV.

### 11-9-26 | Phase 6: SQL sorting + placeholders (7:01 to 7:37 PM, 36 min)
- SELECT col1, col2 picks specific columns instead of *.
- ORDER BY col DESC = sort newest first. LIMIT 1 = keep one row.
  Together = my sort + [-1] in one line.
- OFFSET 12 skips 12 rows first, so LIMIT 1 OFFSET 12 = a year back.
- The database turned price text into numbers because the column is REAL.
- Placeholder ? has NO quotes. '?' in quotes = the literal text "?".
- One-item tuple needs a trailing comma: (zip_code,)
- No match = .fetchone() returns None. None[1] crashes with
  "'NoneType' object is not subscriptable."
- Calling a function isn't printing it. Store the result, then print.
- yoy_change_sql(conn, zip_code) matches my Python results for all 3 zips.

### 11-10-26 | Phase 6 + 7: pipeline files + first validation (3:47 to 4:16 PM)
- Added DATABASE = "data/market.db" to config.py.
- load_redfin.py: real pipeline step at the root. One job: CSV into database.
- DROP TABLE removes the table and its structure. DELETE FROM only empties
  rows. CREATE TABLE IF NOT EXISTS won't add columns to an existing table.
- Loaded 6 columns. INSERT needs one ? per column.
- conn.row_factory = sqlite3.Row makes rows work like dictionaries,
  so row["zip_code"] works and my functions didn't change.
- yoy_report.py now reads from the database. Same output = refactor worked.
- Pipeline: load_redfin.py, then validate.py, then yoy_report.py.
- validate.py: for each zip, COUNT(*) with WHERE zip_code = ?
  All 11 zips OK with 171 rows.
- Don't reuse a name for something else: storing the query in ZIP_CODES
  wiped out my zip list. Query goes INSIDE the loop, once per zip.

### 11-12-26 | Phase 7: date validation + breaking it on purpose (29 min)
- Dates are stored YYYY-MM-DD. Excel only DISPLAYS them as month/day/year.
  Never save the CSV from Excel (it can rewrite dates and drop zip zeros).
- MAX(period_start) = newest month, since YYYY-MM-DD sorts as time order.
- Check: each zip's newest month must match the whole table's newest month.
  If not, BEHIND. A zip ending early would make its YoY compare wrong months.
- Ask a question once if the answer never changes: `latest` goes ABOVE the loop.
- != means "not equal."
- The name after `for` is the loop variable. Reusing it across loops is normal.
  Every line inside must use that SAME name. After a loop ends, the variable
  keeps its last value (that's how 32765 leaked into the second loop).
- In WHERE zip_code = ?, zip_code is the COLUMN. In (zip_code,) it's my variable.
- Broke the data on purpose (deleted Oviedo's newest row). validate.py caught
  it: 170 rows, BEHIND. Reloaded with load_redfin.py and everything was back to OK.
- market.db is DERIVED (rebuildable from the CSV). Source-of-truth databases
  (banks, MLS) can't be rebuilt, which is why they need backups.

### 11-16-26 | Phase 8: min-max scoring (36 min, one pause)
- Metrics have different units (%, months), so you can't add them.
  Min-max scaling puts each on 0 to 100 first.
- score = (value - low) / (high - low) * 100
  Lowest zip = 0, highest = 100, everyone else in between.
- By hand: Lake Nona = (-8.6 - -11.8) / (26.9 - -11.8) * 100 = 3.2 / 38.7 * 100 = 8.3
- Subtracting a negative = adding: 26.9 - (-11.8) = 38.7
- A function for one value needs no loop. The loop calls it once per zip.
- A function needs `return` to hand back its answer.
- min() and max() find the smallest and largest in a list. Don't name
  variables min or max, since those are built-in tools.
- Two loops: loop 1 collects every zip's YoY, then find low/high,
  then loop 2 scores each zip. You can't know min/max until you've seen them all.
- Scores are RELATIVE to my 11 zips. 100 = best of this group, not nationally.

### 11-18-26 | Phase 8: three scores + market temperature (3:07 to 3:34 PM, 27 min)
- Score direction matters. Higher YoY and sale-to-list = hotter.
  LOWER supply = hotter, so flip it: 100 - min_max_score(...)
- Hand check: Oviedo supply (2.6 - 1.8) / (8.1 - 1.8) * 100 = 12.7, flipped = 87.3
- Give each metric its own names (yoy_low, supply_low, stl_low).
  Reusing low/high would overwrite the YoY range.
- Copy-paste slip: stl_score used `change` instead of `stl`. Each score
  line pairs with its own metric variable.
- The variable inside a function stays inside it. Only the returned VALUE
  comes out, and the loop stores it in its own variable.
- Temperature = average of the three scores (equal weights, a choice I made).
- Hottest: Baldwin Park 98. Coldest: Downtown 22. Oviedo has the worst YoY
  but is third-hottest overall, so one metric can mislead.

### 11-19-26 | Phase 9: first tests with pytest (6:43 to 7:13 AM, 30 min)
- A test is code that checks my code: known inputs, known right answer.
- Moved min_max_score into scoring.py so tests can import just the function
  (importing yoy_report.py would run the whole report).
- pip install pytest (into the venv). Run all tests with: pytest
- Test functions start with test_. pytest finds them automatically.
- return = "here's my answer" (does the work).
  assert = "this must be true" (checks the work).
- A test WITHOUT assert checks nothing and always passes. That's a fake pass.
- A failing test is the alarm working. Find out WHY before changing anything.
  Never remove assert to make a failure go away.
- Tests: lowest = 0, highest = 100, middle (Lake Nona) = 8.3.
  Edges pass by design, so the middle test is what proves the formula.
- Decimals aren't exact. Use round(x, 1) == 8.3, not x == 8.3.
- Test the function with fixed numbers, not the report. Report numbers change
  with new data; the formula shouldn't.

### 11-22-26 | Phase 10: one-command pipeline (9:01 to 9:21 AM, 20 min)
- Wrapped each pipeline file's working code in def run():
  Imports stay at the top. Existing functions stay outside run().
- if __name__ == "__main__": run() at the left edge, bottom of the file.
  Run the file directly and it runs. Import it and nothing runs until
  run() is called.
- Code outside a function runs at IMPORT time. The database read had to
  move inside run(), or the report would read before the load refreshed it.
- if __name__ inside run() = nothing ever starts. Keep it at the left edge.
- run_pipeline.py: import each file, then call load_redfin.run(),
  validate.run(), yoy_report.run(). The dot reads as "from."
- python3 run_pipeline.py runs everything in order. Same results as by hand.
- A -journal file next to a .db = an interrupted write. SQLite cleans it up
  on the next run, and my database is rebuildable anyway.

### 11-27-26 | Saving scores + market labels (5:25 to 5:54 PM, 29 min)
- Kept the connection open for all of run(). commit() and close() go ONCE,
  after the loop (4 spaces). Inside the loop, close() ran after zip #1 and
  the next round failed: "Cannot operate on a closed database."
- scores table: DROP + CREATE, then one INSERT per zip inside the loop.
  Pipeline: CSV → redfin table → yoy_report.py calculates (in memory)
  → scores table (results stored, readable later).
- The database stores full decimals. The report rounds only for display.
- elif = "else if." Python checks in order and stops at the first true one,
  so the >= 50 line already knows the value is under 75.
- temperature_label(): 75+ Hot, 50 to 74 Warm, 25 to 49 Cool, under 25 Cold.
  Even 25-point bands. No market reason for uneven cutoffs, since scores are
  relative to my 11 zips. Even quarters are easier to explain to a client.
- Saved the label as a TEXT column in scores.
- Cutoff tests: check exactly at each boundary (75, 74.9, 50, 25, 24.9),
  since that's where >= vs > matters.
- A failing test caught the code (75) and the test (70) disagreeing.
  Decide which one is right before changing either.

### 12-1-26 | Practice: supply_label with elif
- supply_label(months): under 3 Seller's market, 3 to 6 Balanced,
  over 6 Buyer's market.
- `x > 4 < 6` doesn't mean "between 4 and 6." Python reads it as
  x > 4 AND 4 < 6, which is just x > 4. That put 3.5 months in Buyer's market.
- With elif, the earlier check already handled the low end, so the next
  line only needs the upper edge: elif months <= 6
- "Under 3" = < 3, not <= 3. Exactly 3 is Balanced.
- A label function takes whatever value its cutoffs are measured in.
  Temperature cutoffs are on the 0 to 100 score scale (it's the average of
  three scores), so it takes a score. Supply cutoffs are months, so it takes
  months. The supply SCORE is flipped and relative, so Baldwin Park's 100
  would wrongly come out Buyer's market.

### 12-1-26 | Data date + market_type + named INSERT (guided 6:22 to 6:30)
- Report header shows the newest data month (MAX(period_start)), so readers
  know WHEN the numbers are from. Never assume data is current.
- as_of column saves that date in the scores table. Found once before the
  loop, so every zip shares it (validation confirms they all end the same month).
- market_type = supply_label(supply): takes MONTHS, not the supply score.
- Two labels answer different questions: label = hot vs my other zips
  (relative), market_type = seller/buyer by the real 3-and-6 rule (absolute).
- Named INSERT: INSERT INTO scores (col1, col2, ...) VALUES (?, ?, ...)
  Names only, no types. Types belong in CREATE TABLE (builds the table),
  INSERT only fills it.
- Features come from asking "what would a client ask?" first, code second.
  My question: "What city is that zip code?" → next: zip-to-neighborhood
  dictionary in config.py.

### 12-4-26 | Neighborhood names + validation gate (guided 12:45 to 1:13 PM)
- ZIP_NAMES dictionary in config.py: "32827": "Lake Nona", etc.
  ZIP_NAMES[zip_code] = label in, value out (same as row["zip_code"]).
- Added the name to the report line and the scores table (neighborhood TEXT).
- f-string prints exactly what's between the quotes. {a}{b} = no space.
- KeyError = asked a dictionary for a label it doesn't have.
- `in` asks without crashing: "32765" in ZIP_NAMES → True/False.
- Third check in validate.py: every zip in ZIP_CODES has a name.
- # at the start of a line = comment, Python ignores it. Handy for
  switching a line off to test.
- Validation is now a GATE: problems += 1 inside each trouble branch,
  return problems == 0. run_pipeline only runs the report if it's True.
- problems += 1 at the loop level counted every check, so the gate
  would always fail. It belongs inside the branch that found trouble.
- Broke it on purpose: removed Oviedo's name → MISSING NAME →
  "Validation failed. Report not run." No crash.
- GROUP BY + COUNT(*) = summary per group. Market breakdown:
  Hot 1, Warm 4, Cool 5, Cold 1. Seller's 3, Balanced 6, Buyer's 2.

Practice:
- Looping over a dictionary gives the LABELS (zips), not the values.
  Look the value up inside the loop: months = supply[zip_code]
- Using a name before creating it = NameError.
- Counter pattern: counter = 0 above the loop, counter += 1 inside the if,
  print(counter) at the left edge after the loop.
- SQL: COUNT(*) + WHERE counts one group: WHERE label = 'Warm' → 4

### 12-23-26 | Dashboard + fresh Redfin data (guided)
Dashboard:
- build_dashboard.py reads the scores table and writes outputs/dashboard.html.
- Build text with += in a loop, the same pattern as a counter.
- Triple quotes f"""...""" = one string across many lines.
- open(path, "w") writes a file (creates or replaces it). file.write(page).
- CSS styles the page: "these things get these looks."
- In an f-string, a real { or } must be doubled: {{ }}.
- Inside a double-quoted string, use single quotes, or the string ends early.
- LABEL_COLORS dictionary: label in, color out.
- Dashboard runs inside the validation if, so bad data never makes a page.
Fresh data:
- The "Data through" line showed the data was 7 months old.
- Redfin's old 1.5 GB file address now returns 403. Redfin rebuilt its Data
  Center in 2026: download from a form (Zip Codes, Top 50 Metros, All Metrics,
  Trends: None), save as data/redfin_download.csv each month.
- New file: still Rolling 3 Months, so the / 3 supply fix stands. Redfin's own
  MONTHS OF SUPPLY (4.6 for Oviedo) matches my formula (4.56).
- Sale-to-list now comes as a percent (97.76). Divide by 100 to match my pipeline.
- Redfin revises old months, so refresh the whole file, don't just add rows.
- prepare_redfin.py: read download, keep my 11 zips (zip in ZIP_CODES),
  build a new dictionary per row to rename columns, write with csv.DictWriter.
- Pipeline: prepare → load → validate → report → dashboard.
- Current market: no Hot zips, Oviedo #1 (71), Baldwin Park 98 → 63,
  Kissimmee coldest (14), buyer's markets went from 2 to 4.
  ### 12-27-26 | V3 on GitHub + README
- New repo for V3 (MoosiMoo/orlando-real-estate-pipeline), public.
  V0 stays as the "before," so prototype → rebuild tells the story.
- Created the repo EMPTY (no README/.gitignore/license), since my local
  repo already has its history. Hash algorithm SHA-1, to match my local repo.
- git remote add origin <url> connects my repo to GitHub.
  git push -u origin main uploads it. After that, plain git push works.
- .gitignore kept data, database, venv and outputs off GitHub. Only code went up.
- Cleaned PLAN.md for the public repo (original backed up outside the repo).
- README: what it does, how it works, how to run it, why I built it.
- A file isn't on GitHub until it's added, committed AND pushed.
###  Fourth metric: days on market
- A new metric travels through every step: prepare (clean_row + columns),
  load (CREATE TABLE + INSERT), report (function + score), scores table,
  dashboard (header + cell in the same position).
- clean_row and the columns list must match, or DictWriter complains.
- days_on_market(rows, zip_code): same shape as sale_to_list, using the helper.
- Fewer days = homes sell faster = hotter, so flip it like supply:
  dom_score = 100 - min_max_score(dom, dom_low, dom_high)
- Temperature is now the average of FOUR scores.
- College Park (56 days, fastest of my 11) went from 46 Cool to 60 Warm.
  Downtown (96 days) is slowest. Oviedo still #1 (74), Kissimmee last (11).
- Rewrote Phase 11 with a finish line. A plan without a "done when" never ends.