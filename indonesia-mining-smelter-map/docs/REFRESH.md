# Refresh procedure

Data year: **2024** (USGS Minerals Yearbook 2024, Indonesia chapter,
published August 2026). Fleet counts remain the **2023** vintage — the
2024 chapter publishes no new ones. Last full refresh: **3 December
2026**. Next check: **January 2027**.

## Schedule

- **Monthly check** (first week of the month): run
  `python -m src.refresh_data` from the repo root. It reports whether
  the next MYB Indonesia chapter exists. It changes nothing.
- **Full refresh** (only when a newer chapter exists): follow the steps
  below. A new MYB chapter normally appears in **mid-year, roughly a
  year after the data year** (the 2024 chapter came in August 2026, so
  the 2025 chapter is expected around mid-2027).

## Full refresh steps

1. Run the check and note what is new:
   `.venv/bin/python -m src.refresh_data`
2. **New MYB Indonesia chapter**: download the PDF from
   `https://pubs.usgs.gov/myb/vol3/<YYYY>/myb3-<YYYY>-indonesia.pdf`
   and transcribe Table 1 (production) and Table 2 (facilities) into
   new `data/raw/production_2019_<YYYY>.csv` and updated
   `data/raw/facilities.csv`. Keep the old production file as an
   archive; do not rename it. Then:
   - Compare every 2019–<YYYY-1> value with the previous edition. If
     the new edition revises a past value, record the revision in
     `data/SOURCES.md` — do not silently overwrite it.
   - Check Table 2 for rows that moved, closed, or were corrected
     (the 2024 edition corrected Century Metalindo's location and
     confirmed Huafei at IWIP). A row whose location moves outside
     Central Sulawesi, Southeast Sulawesi, or North Maluku leaves the
     map's scope and is removed, with the correction documented.
   - Update the status vocabulary: plants confirmed by the new edition
     get `operating_<YYYY>`; plants that started after the edition's
     coverage get `operating_<start-year>` with their evidence cited.
   - Update `src/build_data.py` (facility count assertion, HPAL
     vintage anchor, production filename) and `src/validate_data.py`
     (counts, anchors, README tokens).
   - Regenerate and re-execute the notebook
     (`.venv/bin/python notebooks/build_notebook.py`, then nbconvert
     `--execute`), update its year columns and HPAL section, and update
     the README headline numbers to match the new CSVs exactly.
   - Update `app/app.py` to read the new production file.
   - Update `data/SOURCES.md`: new access date, new edition URL, and
     a vintage/revision log entry recording what changed versus the
     previous edition.
   - Update `CURRENT_MYB_YEAR` in `src/refresh_data.py`.
3. **Fleet counts**: if the new chapter publishes new fleet counts
   (the 2024 chapter did not), update `data/raw/fleet_2023.csv` —
   rename it to the new vintage year — and the README's fleet section.
4. **Nickel ore production**: check the latest figure by hand
   (Statista is paywalled; MEMR realisation figures appear in ministry
   releases and trade press). Update the README's ore paragraph and
   the RKAB quota note if they moved.
5. **New HPAL start-ups between editions**: check Emerman's HPAL
   tracking and SMM field-trip reporting. A plant that started
   production gets a row with its published capacity (or a blank
   capacity and a note if none was published) — never a guessed
   capacity.
6. Verify everything before pushing: build script passes, validate
   passes, notebook executes with 0 errors, Streamlit app passes
   AppTest (map renders, filters work). Then push via the snapshot-push
   procedure.

## What not to do

- Do not invent a full-year figure for the current year: the new
  edition is the only source of a new data year.
- Do not mix vintages silently: if a new MYB revises a prior year,
  record the revision in `data/SOURCES.md` and keep the old outputs
  as the archived vintage.
- Do not guess plant coordinates: a site is only mapped at a place
  whose geocode is recorded in `data/raw/geocodes.csv`.
- Do not delete old `production_2019_<YYYY>.csv` outputs — they are the
  archive that makes year-on-year comparisons checkable.
