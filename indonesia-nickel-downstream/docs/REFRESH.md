# Refreshing the data — monthly check

Check once a month (first week of the month). The sources are annual
USGS publications, so most months the answer is "nothing new" — the
check exists so a new edition is never missed, and so a silent
transcription error is caught by the pipeline instead of the reader.

## 1. Check what is new

```bash
python src/refresh_data.py
```

It probes the canonical USGS URLs for the next editions (Mineral
Commodity Summaries 2027 Nickel chapter; Minerals Yearbook Indonesia
chapter 2025) and re-runs the build + validation pipeline.

Exit codes: 0 = up to date; 3 = a newer edition exists and needs
transcribing; 2 = an edition could not be checked from this machine
(see below); 1 = the pipeline failed.

**USGS bot protection:** `pubs.usgs.gov` returns HTTP 403 to plain
requests from this VM. A 403 means UNVERIFIABLE, not "not published".
When that happens, verify through the browser fetch — on 2026-12-03
the browser fetch read the MCS 2026 Nickel chapter PDF and the USGS
Indonesia centre page directly, while `curl` from this VM was blocked.

- **2026-12-03 check:** no newer edition exists. MCS 2026 (Feb 2026)
  is still the latest Mineral Commodity Summaries, and the Minerals
  Yearbook Indonesia chapter 2024 (production table data through
  28 Jan 2026) is still the latest Indonesia chapter — confirmed
  against the live USGS Indonesia centre page, whose production table
  matches every 2024 value in `data/` (mined nickel 2,310,000 t;
  NPI Ni 1,600,000 t; MHP Ni 290,000 t; ferronickel Ni 20,103 t;
  raw steel 17,000,000 t). The next editions (MCS 2027, Yearbook
  Indonesia 2025) are not expected before early 2027. Re-running the
  build reproduced every `data/*.csv` byte for byte.

## 2. When a new edition is published

1. Fetch the new chapter PDF (browser fetch if direct download is
   blocked) and transcribe its production table into
   `src/build_clean_data.py` — USGS publishes PDFs, not CSVs, so this
   step is manual. Follow the "latest edition wins" rule in that
   file's docstring when editions disagree on an earlier year.
2. Update `data/SOURCES.md`: new source rows, access date, and a
   revision-log entry for every changed earlier-year value.
3. Re-run the pipeline and the notebook:

   ```bash
   python src/build_clean_data.py
   python src/validate_data.py
   jupyter nbconvert --to notebook --execute notebooks/01_eda_nickel_downstream.ipynb
   ```

4. Update the README headline numbers to match the new CSVs exactly
   (`src/validate_data.py` checks 12 of them automatically — if it
   fails, the README is wrong, not the check).
5. Smoke-test the dashboard (`streamlit run app/app.py`) and commit
   with a message naming the new edition.

## 3. What never changes without a source

- No 2026 full-year data exists until the Yearbook Indonesia 2025
  chapter (expected 2027) or MCS 2027. 2025 figures are USGS
  estimates for mine production and price only — labelled estimates,
  never presented as observed.
- No invented values: blanks in the export file mean "not reported",
  not zero. Reserves are carried only for the anchored years (2019,
  2024, 2025) because USGS revises them heavily between editions.
- Naming rule: this repository is a business-insight analysis. Do not
  reframe it as a career-showcase collection in repo names, READMEs,
  or docs — the standing rule is enforced by `src/validate_data.py`,
  which fails on that wording anywhere in the repo text files.
