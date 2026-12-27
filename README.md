# Orlando Real Estate Pipeline

## What it does
A Python pipeline that scores 11 Orlando zip codes on market temperature using Redfin data.

It produces an Orlando Market Dashboard and a scores table. For each zip code, the dashboard shows its temperature, label (Hot, Warm, Cool or Cold), and market type (seller's, balanced or buyer's market).

## How it works
There are 5 steps in the pipeline:
- **Prepare:** keeps my 11 zip codes from Redfin's download and renames the columns.
- **Load:** puts the data into a SQLite database.
- **Validate:** checks that every zip code is there, ends on the same newest month, and has a neighborhood name. If any check fails, the pipeline stops.
- **Report:** calculates year-over-year price change, months of supply and sale-to-list ratio, scores each zip code from 0 to 100, and saves the results to the scores table.
- **Dashboard:** builds an HTML page from the scores table.

## How to run it
Monthly I manually download Redfin data from the [Redfin Data Center](https://redfin.com/news/data-center/downloads/):
1. Housing Market Tracker, Monthly
2. Geography: Zip Codes. Coverage: Zip Codes in Top 50 Metros
3. All Metrics, Trends: None, the longest date range available
4. Save the file as `data/redfin_download.csv`

Then run:

```
python3 run_pipeline.py
```

The dashboard is written to `outputs/dashboard.html`. To run the tests: `pytest`

## Why I built it
I created this pipeline originally as something to help someone close to me. She is a realtor who thrives on quick access to things. I thought what would be better than to help her achieve greatness in a way I am good at: creating her a dashboard where she can see the market of zip codes in areas where she would like to sell or help clients buy homes.

This went from a quick vibe code project to me wanting to actually push myself further and challenge myself as well. Not only were there issues with V0, but bugs and code I did not truly understand. That led me to code everything on my own from scratch with AI as my tutor: not only writing the code myself but building a real understanding of it while learning Python.

One example of what I learned: my first months of supply number for Oviedo came out to 0.85 months which made no sense for a cooling market. Digging in I found that Redfin's homes sold is a 3-month total not monthly. Fixing it gave about 2.6 months and Redfin's own months of supply numbers later matched my formula.

This project has a special place in my heart because it's the first project I've put this much time into.

See [PLAN.md](PLAN.md) for my day-by-day learning log.
