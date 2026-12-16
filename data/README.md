# Canonical data tables

One table per quantity. Every row carries a `vintage` (the publication edition the value comes from) and a
`source`. Unknown values are empty or named in an `unknown_note` / `capacity_unknown_for` column; nothing is filled in.

Chapters read these tables through `canonical.py` (same column layout the chapter was written for). The values are
built by `build_canonical.py` from the as-transcribed inputs in `inputs/` and checked by `../tests/test_canonical.py`.
Every conflict the build resolved is listed in `CONFLICT_LOG.csv`.

| Table | Rows | Quantity | Canonical source (vintage) | Superseded values |
|---|---|---|---|---|
| `mine_production.csv` | 134 | Mine production by metal and country, 2024 and 2025 | USGS Mineral Commodity Summaries (MCS) 2026 for 2025; 2024 as revised in MCS 2026 where known | MCS 2025 first print stays in the table with `revision_status = superseded_by_mcs2026` or `mcs2025_not_rechecked` |
| `refining_shares.csv` | 25 | Refining share by metal and country, 2024 and 2025 | IEA Global Critical Minerals Outlook (GCMO) 2026, published 16 July 2026, shares computed from annex tonnes where available (`method` column) | Chart readings of the same shares are in `inputs/bmm__refining_shares_*.csv` |
| `annual_prices.csv` | 34 | Annual benchmark price by metal (nickel 2015-2025, others 2020-2025) | USGS MCS editions named per row | none |
| `prices_monthly.csv` | 284 | Monthly nickel and lithium-metal price, Jan 2015 - Oct 2026 | IMF Primary Commodity Price System, downloaded 2026-12-03 | none |
| `nickel_price_crosscheck.csv` | 11 | IMF annual mean vs USGS annual nickel price | IMF is the price series; USGS is a cross-check (largest gap 1.06%, 2025) | n/a |
| `indonesia_nickel_production.csv` | 47 | Indonesia mined nickel 2015-2025 and other products 2019-2024 | USGS Minerals Yearbook Indonesia 2024 chapter (mined nickel 2020-2024), MCS 2026 for 2025 | MCS first prints in `indonesia_nickel_vintage_history.csv` |
| `indonesia_nickel_vintage_history.csv` | 7 | Mined nickel as first printed in each MCS edition | MCS 2021-2026 | differs from canonical in 2020-2022 (771 vs 767 kt, 1,040 vs 1,069 kt, 1,580 vs 1,579 kt) |
| `indonesia_hpal.csv` | 3 | HPAL nickel capacity on three named bases | `indonesia-mining-smelter-map/data/smelters.csv` | one number per basis: 210,000 / 330,000 / 390,000 t Ni per year |

## Resolved conflicts

| Register ID | Quantity | Before | Canonical now |
|---|---|---|---|
| D10 | Indonesia mined nickel 2020-2022 | 767/1,069/1,579 kt (Minerals Yearbook) vs 771/1,040/1,580 kt (MCS first prints) | Yearbook values; MCS values kept as vintage history |
| D11 | Mine production 2024 | MCS 2025 values (e.g. Indonesia nickel 2,200,000 t, 59.5%) vs MCS 2026 (2,310,000 t, 62.3%) | MCS 2026 where known; MCS 2025 rows marked, never mixed silently |
| D12 | China lithium refining share 2025 | 75% vs 74.0% | 74.0% (235 of 319 kt, IEA annex) |
| D13 | Cobalt, nickel, graphite refining 2025 | China cobalt 75 vs 76.0; Indonesia nickel 46 vs 45.1; China nickel 32 vs 31.1; graphite 94 vs 94.4 | Computed values. The 2024-labelled share in the old `indonesia_context.csv` is gone (file removed) |
| D14 | IEA GCMO 2026 date | "Jul 2026" vs "May 2026" | 16 July 2026 (iea.org report page and press coverage). May 2026 is the Global EV Outlook 2026 date |
| D15 | HPAL capacity | 210,000 vs 390,000 t/yr, both called "HPAL capacity" | Three named bases with plant counts and unknown capacities listed |
| D16 | Nickel annual price | USGS LME cash vs IMF annual mean, up to 1.06% apart | IMF series for price work; USGS is a labelled cross-check |
| D19 | "Data as of" | missing | Stamped in every chapter README |

## Known limits

- 2024 country values other than nickel Indonesia and manganese are still at the MCS 2025 vintage
  (`revision_status = mcs2025_not_rechecked`). MCS 2026 revised the 2024 world totals; country values for lithium,
  cobalt and graphite are unknown at the new vintage.
- Manganese refining (China 95%) is a chart reading with a range (90-96%); there are no annex tonnes in the inputs.
- The IEA corrigendum of July 2026 corrects a chart on p.34, graphite mining 2025 (annex p.360) and 2030 STEPS lithium
  demand (annex p.350). It does not touch the refining tonnes used here. The corrected tables were not re-read.
