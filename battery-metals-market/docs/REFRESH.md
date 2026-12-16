# Refresh procedure

Data year: **2025** (USGS MCS 2026, IEA GCMO 2026, IEA GEVO 2026).
Last full refresh: **3 December 2026**. Next check: **January 2027**.

## Schedule

- **Monthly check** (first week of the month): run
  `python -m src.refresh_data` from the repo root. It reports whether
  a newer USGS, IEA or IMF edition exists. It changes nothing.
- **Full refresh** (only when a newer edition exists): follow the steps
  below. A new MCS edition normally appears in **February** (data year
  = previous year), a new IEA Critical Minerals Outlook in **May–July**,
  a new IEA Global EV Outlook in **May**. IMF monthly prices appear
  about six weeks after the month ends (October 2026 data was published
  10 November 2026).

## Full refresh steps

1. Run the check and note what is new:
   `.venv/bin/python -m src.refresh_data`
2. **IMF monthly prices** (lightest update — do this whenever a new
   month appears): bump `END` in `src/download_data.py` to the new
   latest month, re-run `.venv/bin/python -m src.download_data`, and
   update the "Oct 2026" price figures in the README and the notebook
   (the notebook prints the latest month dynamically; its verification
   cell asserts the latest month's values, so update those two
   assertions too).
3. **New USGS MCS edition** (February): download the five chapter PDFs
   from `https://pubs.usgs.gov/periodicals/mcs<YYYY>/` and transcribe
   the production and reserves tables into new
   `data/raw/mine_production_<YYYY-1>_raw.csv` and
   `data/raw/reserves_<YYYY-1>_raw.csv` files, plus the annual prices
   into `data/raw/annual_prices_raw.csv` (keep the 2020 column from
   the previous edition — MCS does not republish it). Keep the old
   `*_2025_raw.csv` files as archives; do not rename them. Then:
   - Update `src/build_data.py` to read the new raw files and write
     `data/*_<YYYY-1>.csv` (and update the text cross-checks — the
     USGS text percentages change each year).
   - Update `data/raw/refining_shares_<YYYY-1>_raw.csv` from the new
     IEA outlook (see step 4) and re-run the build.
   - Run `.venv/bin/python -m src.build_data` — every check must pass.
     If a check fails, the transcription is wrong or the USGS text
     disagrees with its own table; disclose the gap in
     `data/SOURCES.md` rather than forcing the numbers to match.
   - Regenerate and re-execute the notebook
     (`.venv/bin/python notebooks/build_notebook.py`, then nbconvert
     `--execute`), update its verification assertions to the new
     headline shares, and update the README headline numbers to match
     the new CSVs exactly.
   - Update `app/app.py` to read the new `*_YYYY.csv` files.
   - Update `data/SOURCES.md`: new access date, new edition URLs, and
     a vintage/revision log entry recording what changed versus the
     previous edition (including any revised prior-year values).
   - Update the `CURRENT` dict in `src/refresh_data.py` to the new
     edition years.
4. **New IEA Critical Minerals Outlook** (May–July): read the refining
   shares from the new edition's chapter text and charts, write a new
   `data/raw/refining_shares_<YYYY>_raw.csv` with a low/high range
   per share (chart readings are approximate), and re-run the build.
   If the IEA adds a refining share for a metal that had none (as it
   did for manganese in GCMO 2026), remove the reweighting logic for
   that metal in `src/build_data.py`.
5. **New IEA Global EV Outlook** (May): update the demand-context
   figures in the README and `data/SOURCES.md` (battery deployment,
   cell-production share, LFP share).
6. Verify everything before pushing: build script passes, notebook
   executes with 0 errors, Streamlit app passes AppTest for all five
   metals (see README "How to run"), and every README number matches
   the CSVs. Then push via the snapshot-push procedure.

## What not to do

- Do not invent a full-year figure for the current year: USGS/IEA
  estimates are labelled "est." and the new edition is the only source
  of a new data year.
- Do not mix vintages silently: if a new MCS revises a prior year,
  record the revision in `data/SOURCES.md` and keep the old outputs
  as the archived vintage.
- Do not delete old `*_2024.csv` / `*_2025.csv` outputs — they are the
  archive that makes year-on-year comparisons checkable.
