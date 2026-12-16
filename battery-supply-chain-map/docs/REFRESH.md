# Refreshing the data — monthly check

Check once a month (first week of the month). The sources are annual
publications (USGS in February, IEA in May), so most months the answer
is "nothing new" — the check exists so a new edition is never missed,
and so a transcription error is caught by validation instead of the
reader.

## 1. Check what is new

```bash
python src/refresh_data.py
```

It probes the canonical URLs for the next editions (USGS MCS 2027
chapters; IEA GCMO 2027; IEA GEVO 2027) and re-runs the validation
pipeline.

Exit codes: 0 = up to date; 3 = a newer edition exists and needs
transcribing; 2 = an edition could not be checked from this machine
(see below); 1 = validation failed.

**Bot protection:** `pubs.usgs.gov` returns HTTP 403 to plain requests
from this VM. A 403 means UNVERIFIABLE, not "not published". When
that happens, verify through the browser fetch — on 2026-12-03 the
browser fetch read all four MCS 2026 chapter PDFs directly, while
`curl` from this VM was blocked.

- **2026-12-03 check:** full vintage upgrade 2024 → 2025 completed
  (USGS MCS 2026, IEA GCMO 2026, IEA GEVO 2026). No 2026 data year
  exists yet: the next editions (MCS 2027, GCMO 2027, GEVO 2027) are
  not expected before early/mid 2027.

## 2. When a new edition is published

1. Fetch the new PDFs (browser fetch if direct download is blocked)
   and transcribe the tables into **new** raw files,
   `data/raw/mining_production_YYYY_raw.csv`,
   `data/raw/refining_shares_YYYY_raw.csv`,
   `data/raw/downstream_shares_YYYY_raw.csv` — never overwrite the
   previous vintage's raw files. For mining, transcribe the USGS
   "World Mine Production and Reserves" table; for refining, the IEA
   GCMO Annex supply tables (tonnages, then compute shares against
   the published world total); for downstream, the GEVO batteries and
   manufacturing chapters (plus GCMO for cathode/anode chemistry
   splits). Put the tonnages behind every share in the `notes`
   column so a later reader can recompute it.
2. Point `src/build_data.py` at the new raw files and output names,
   update the year constant, and update the docstring notes (worst
   share-sum case, refining breakdown availability).
3. Update the node/flow notes in `data/raw/supply_chain_nodes_raw.csv`
   and `data/raw/supply_chain_flows_raw.csv` to the new year's
   figures where they cite a number. Facility nodes keep their
   documented coordinates unless a source publishes a correction;
   trade volumes are re-pulled from the UN Comtrade preview API for
   the new year and logged in `data/raw/comtrade_YYYY_queries.csv`
   (reporter of record first, mirror where the exporter does not
   report reliably; `src/build_data.py` recomputes each documented
   flow from the audit table). Never guess a coordinate or a volume:
   a node or flow that cannot be documented stays country-level /
   qualitative, with the reason recorded per row.
4. Run the build and check the warnings — a share sum outside
   99–101% is expected for USGS rounding, but read the warning: a
   bigger gap means a transcription error.

   ```bash
   python src/build_data.py
   ```

5. Update `data/SOURCES.md`: new source rows, access date, a
   revision-log entry for the year-on-year changes **and** for every
   revision the new edition made to the previous year's figures.
   Retain the previous vintage's `*_YYYY.csv` files; the README names
   the current vintage and points at the retained files.
6. Update the README headline numbers to match the new CSVs exactly,
   re-execute the notebook, regenerate the charts, and smoke-test the
   app (`streamlit run app/app.py`).
7. Commit with a message naming the new editions and the data year.

## 3. What never changes without a source

- No invented values: if an edition has not published a figure, the
  series ends at the last published year. 2025 figures are USGS
  estimates — labelled estimates, never presented as observed.
- Shares are always computed from published tonnages against the
  published world total; the residual is reported, never hidden.
- Cathode shares follow the IEA's reporting: by chemistry when the
  IEA splits them (as in 2025), blended only when the IEA publishes
  a blended share. Never blend chemistries yourself.
- Refining HHI stays a range (residual excluded vs as one block)
  because the residual is never a single country.
- Naming rule: this repository is a business-insight analysis. Do not
  reframe it as a career-showcase collection in repo names, READMEs,
  or docs.
