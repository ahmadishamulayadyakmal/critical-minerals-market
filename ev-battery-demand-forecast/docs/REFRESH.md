# Data refresh — schedule and procedure

## Schedule

**Monthly check, first week of each month.** The check is a human
review driven by `src/refresh_data.py`; nothing here runs on a cron
job or auto-publishes. Each monthly run:

1. Run `python src/refresh_data.py` from the repo root. It prints the
   vintages currently in `data/`, probes whether the source pages
   answer, and re-runs the full pipeline
   (`build_data` → `forecast` → `validate_data`).
2. Read the source pages it lists and confirm, for each one, whether a
   **new edition** exists — a new edition means a new report year or
   version, not just a page that loads. Record the outcome in
   `data/SOURCES.md` (vintage log), even when the answer is "no new
   edition".
3. If a new edition exists, transcribe its figures by hand into
   `src/build_data.py` (never by scraping numbers into a CSV
   directly), update `data/SOURCES.md` with the exact source, URL and
   access date, re-run the pipeline, update the README headline
   numbers to match the new outputs exactly, and re-run
   `src/validate_data.py` until it passes.

## Sources and their publication rhythm

| Source | New edition | What to look for |
|---|---|---|
| IEA Global EV Outlook | May each year | New report year; EV sales, battery deployment, LFP share, STEPS 2030 figure |
| IEA Global Critical Minerals Outlook | ~July each year | Indonesia refined-nickel share, LFP history |
| USGS Mineral Commodity Summaries | January each year | Nickel mine production estimates (Indonesia, world) |
| USGS Minerals Yearbook (Indonesia chapter) | Irregular, ~2 years lag | Mined nickel / MHP actuals |
| World Steel in Figures | June each year | (Context only for this repo) |

## Rules (non-negotiable)

- **Real data only.** No invented numbers, no guessed prices, no
  guessed splits. If a split is not published (e.g. the 2025 BEV/PHEV
  split), leave the cells blank and say so.
- **Estimates are labelled estimates.** A 2025 figure that is an
  estimate stays labelled as one; do not present it as reported.
- **Do not invent a current-year full-year figure.** While a year is
  still in progress, only use published forecasts or partial-year
  figures, clearly labelled as such.
- **Do not change the scenario anchor silently.** The 3,000 GWh 2030
  STEPS anchor is a modelling choice. If a new GEVO edition revises
  the 2030 figure, record the old and new values in `data/SOURCES.md`
  and the README, and only then decide whether the anchor moves.
- **Record the model-vs-reported check.** Every refresh, compare the
  model's value for the latest reported year against the reported
  figure and record the gap honestly (2025: model 1,151 GWh vs
  reported 1,200 GWh, −4.1%).
- **Lithium labelling.** Lithium in this repo is ELEMENTAL lithium
  (t Li); LCE = t Li × 5.323. The IMF `PLITH` price series is lithium
  METAL, 99% — not lithium carbonate. Keep that distinction prominent
  everywhere a lithium figure appears.
- **Labelling rule.** Never describe the project as a career-showcase
  item in repo names, READMEs or docs — lead with the case itself.
- **No large raw datasets or binaries** in the repo. Transcribed
  tables only.

## Last refresh

3 December 2026 — GEVO 2026 (May 2026) 2025 figures added; STEPS
anchor kept at 3,000 GWh; USGS MCS 2026 2025 estimates noted, not
swapped in. See the vintage log at the top of `data/SOURCES.md`.

## Upgrade — 3 December 2026 (same day, separate change)

Recycling, sodium-ion/LMFP scenarios and a regional split were added
on top of the refreshed data (see the vintage log and `SOURCES.md`
§5–§7). The anchor and the first three scenarios are untouched, so
their 2030 numbers are unchanged. New inputs are labelled in their
CSVs: `repo_assumption` where the repo assumes a share the IEA does
not publish (2030 recycling shares, LMFP shares, regional mixes),
`iea_observed_2024_anchor_2030` where an IEA observation anchors a
2030 value. The monthly check above still applies; in particular,
watch for an IEA 2030 recycling share (none exists yet) and for any
published LMFP share forecast.
