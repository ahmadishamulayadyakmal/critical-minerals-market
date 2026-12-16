# Data sources

Every number in `data/` traces to one of the sources below. Access date for
all sources: **3 December 2026**. All figures are for the data year **2025**
unless stated otherwise. The 2024 vintage (`*_2024.csv`,
`*_2024_raw.csv`) used USGS Mineral Commodity Summaries 2025, IEA Global
Critical Minerals Outlook 2025 and IEA Global EV Outlook 2025; those files
are retained unchanged for comparison, and the revisions the newer
editions made to the 2024 figures are logged at the end of this file.

## Primary sources

### 1. USGS Mineral Commodity Summaries 2026 (February 2026) — mining
Publisher: U.S. Geological Survey.
Used for: all mine-production tonnages in
`data/raw/mining_production_2025_raw.csv` and
`data/mining_production_2025.csv` (lithium, cobalt, nickel, natural
graphite), including the published world totals.

- Overview: https://www.usgs.gov/centers/national-minerals-information-center/mineral-commodity-summaries
- Lithium chapter (PDF): https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-lithium.pdf
- Cobalt chapter (PDF): https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-cobalt.pdf
- Nickel chapter (PDF): https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-nickel.pdf
- Graphite (Natural) chapter (PDF): https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-graphite.pdf

Notes:
- Figures are USGS estimates for 2025 ("2025e"). The lithium world total
  (290,000 t) excludes US production, which USGS withholds.
- Namibia is absent from the 2025 lithium table: the chapter notes it
  was "temporarily removed from mine production owing to legal
  uncertainties". New Caledonia is absent from the 2025 cobalt table.
- USGS revises the previous year's figures in each new edition, so the
  2024 values in MCS 2026 differ from those in MCS 2025 — see the
  revision log below. This repository always uses the latest edition
  for a given year.
- USGS world totals are rounded. The listed countries therefore do not
  sum to exactly 100% (cobalt sums to ~101.4%, graphite to ~97.1%,
  lithium to ~99.4%, nickel to ~99.6%). Shares in the cleaned tables
  are computed against the published world total and the discrepancy
  is reported by `src/build_data.py`, not hidden. For graphite the
  residual (47,120 t) is unlisted production — the MCS 2026 graphite
  table has no "Other countries" row.

### 2. IEA Global Critical Minerals Outlook 2026 (16 July 2026) — refining
Publisher: International Energy Agency.
Used for: refining shares in `data/raw/refining_shares_2025_raw.csv`
and `data/refining_shares_2025.csv`, the average top-refiner share
(~72% in 2025, a record), and the cathode/anode shares in the
downstream file.

- Report: https://www.iea.org/reports/global-critical-minerals-outlook-2026
- PDF: read from the IEA site and from a mirrored copy of the full
  372-page report at
  https://elettricomagazine.it/wp-content/uploads/2026/07/GlobalCriticalMineralsOutlook2026_compressed.pdf
  (verified: IEA title page, "Global Critical Minerals Outlook 2026",
  the IEA report page and press coverage date the release 16 July 2026; an earlier
  version of this file said May 2026, which is the Global EV Outlook date. The IEA
  corrigendum notice of July 2026 corrects a chart on p.34, graphite mining 2025 (annex
  p.360) and 2030 STEPS lithium demand (annex p.350); it does not touch the refining
  tonnes used here, but the corrected tables were not re-read)

Notes:
- The 2026 Annex publishes full supply tables by country (Annex,
  "Lithium supply", "Nickel supply", "Cobalt supply", "Graphite
  supply"), so the refining shares in this vintage are computed from
  the Annex tonnages against the published world totals, not typed
  from a single top-country percentage. Where the report text and the
  Annex table differ slightly, both are recorded: lithium chemicals —
  text says China's share rose from 70% (2024) to 75% (2025), the
  Annex table implies 235/319 kt = 73.7%, so 74% is used with a 74–75%
  range; cobalt — text says "more than 75%", the Annex table implies
  180/238 kt = 75.6%, so 76% is used with a 75–76% range; graphite —
  text says 94% in 2025, the Annex table implies 2,139/2,266 kt =
  94.4%, so 94.4% is used with a 94–95% range; nickel — text says
  Indonesia holds "just under half" of refined output, the Annex table
  implies 1,681/3,729 kt = 45.1%, so 45.1% is used with a 45–46% range.
- Refining HHI is still reported as a range in
  `data/concentration_2025.csv` (residual excluded vs residual treated
  as one block), but the range is now narrow because the second and
  third refiners are itemised.
- The 2024-vintage figure that Indonesian companies own only about
  10% of domestic nickel processing capacity is **not** repeated in
  GCMO 2026 and is not carried into the 2025 findings. What GCMO 2026
  does say is that Chinese firms hold major positions in Indonesian
  nickel processing and that virtually all refined-nickel supply
  growth in 2023–2025 came from the dominant supplier.
- Cathode shares are reported by chemistry in 2026 (LFP 98% China;
  nickel-based two-thirds China), citing GEVO 2026. There is no single
  blended cathode share for 2025, so the 2024 blended ~85% figure is
  not carried forward; the downstream file has two cathode stages
  instead (`cathode_lfp`, `cathode_nickel_based`).

### 3. IEA Global EV Outlook 2026 (May 2026, revised version) — cells and demand
Publisher: International Energy Agency.
Used for: downstream shares in
`data/raw/downstream_shares_2025_raw.csv` and
`data/downstream_shares_2025.csv`.

- Report: https://www.iea.org/reports/global-ev-outlook-2026
- PDF: https://iea.blob.core.windows.net/assets/857aa690-2a43-453f-9f12-147cc8f0a1dd/GlobalEVOutlook2026.pdf
- Batteries chapter: Chapter 5, "Trends in electric vehicle batteries";
  manufacturing chapter: Chapter 7, "Trends in manufacturing and trade"

Notes:
- EV battery deployment 1.2 TWh in 2025 (+~30% vs 2024); China 60%
  of global deployment, EU almost 15%, US 10%.
- Cell manufacturing capacity more than 4 TWh by end-2025 (+~30% vs
  2024), China over 80% of the total, EU and US 6–7% each. "Over 80%"
  is used as the conservative lower bound (80%) in the tables.
- China produced 80% of the world's battery cells in 2025 (GCMO 2026,
  citing GEVO 2026; GEVO 2026: "over 80% of the total").
- EV battery demand is projected to reach almost 3 TWh by 2030 in both
  the Current Policies and Stated Policies scenarios, up from 1.2 TWh
  in 2025; ~4 TWh (CPS) to almost 5 TWh (STEPS) by 2035.

### 4. UN Comtrade 2025 — bilateral trade volumes (accessed 3 December 2026)
Publisher: United Nations Statistics Division (comtradeplus.un.org).
Used for: the trade volumes on four flows in
`data/raw/supply_chain_flows_raw.csv` and
`data/supply_chain_flows.csv` (F01, F07, F10, F11). Every query is
logged with its exact parameters and returned values in
`data/raw/comtrade_2025_queries.csv` (Q01–Q24); `src/build_data.py`
recomputes each documented flow volume from that audit table.

- Endpoint: UN Comtrade public preview API v1,
  `https://comtradeapi.un.org/public/v1/preview/C/A/HS`
  (annual data, HS 6-digit codes, no API key). Queries are of the form
  `reporterCode / partnerCode / cmdCode / period / flowCode`.
- Method: the **exporter's own record is used as reporter of record**
  where the exporter reports reliably (Australia, Indonesia, China);
  the **importer's mirror record** is used where the exporter does not
  report reliably (Mozambique, Madagascar graphite — see below).
  Values are net weight in kg converted to tonnes, and the primary
  value in US dollars (FOB for exports, CIF/FOB primary value for
  imports) exactly as returned.
- HS codes used: 253090 (mineral substances n.e.s. — the code under
  which Australian spodumene concentrate is reported; it is a broad
  code, so the figure is the reported trade under that code, not a
  spodumene-only census); 750110 (nickel mattes); 250410 (natural
  graphite); 850760 (lithium-ion batteries / electric accumulators).

Documented flows (2025):

| Flow | Volume | Value | HS | Reporter |
| --- | --- | --- | --- | --- |
| F01 Australia → China, lithium (spodumene) | 3,955,745 t | $2,793,403,774 | 253090 | Australia (exporter) |
| F07 Indonesia → China, nickel (matte) | 188,584 t | $1,798,926,768 | 750110 | Indonesia (exporter) |
| F10 Mozambique + Madagascar → China, graphite | 5,132 t (318 t + 4,815 t) | $3,590,683 | 250410 | China (importer mirror) |
| F11 China → USA + Germany, Li-ion batteries | 1,596,998 t (940,999 t + 655,999 t) | $25,276,647,725 | 850760 | China (exporter) |

Notes and discrepancies (all in the audit table):
- **F01:** China records only 1,040,478 t of imports from Australia
  under HS 253090 in 2025 (Q17) against Australia's 3,955,745 t
  (Q01). The Australian figure is used: Australia is the reporter of
  record for its own exports, and ~4 Mt is consistent with the scale
  of Australian spodumene exports. The gap is most likely a
  classification / partial-reporting difference on the Chinese side.
- **F07:** China records 410,744 t of nickel-matte imports from
  Indonesia in 2025 (Q23) against Indonesia's 188,584 t (Q14). The
  Indonesian figure is used as reporter of record; China may record
  other nickel intermediates under the same code. Context (not counted
  in the flow): Indonesia also exported 9,161,064 t of ferronickel
  (HS 720260) to China in 2024 ($13.26bn, Q07) — ferronickel goes
  mostly to stainless steel, not batteries.
- **F10:** Mozambique's own 2024 export record (655 t, Q04) is far
  below China's 2024 mirror (11,770 t, Q20), so the China-recorded
  2025 imports are used for both legs for consistency. Mozambique's
  2025 figure (318 t) collapsed after the Balama mine suspension in
  December 2024 (see node N11).
- **F11:** Germany is the EU proxy — total EU imports of Chinese
  Li-ion batteries are larger than the Germany figure. The domestic
  China leg of this flow has no trade volume.
- **F04 (cobalt) — no volume could be documented.** DRC records 40 kg
  of cobalt ores (HS 260500) exported to the world in 2024 (Q24) and
  China records 78 t of imports from DRC under HS 260500 in 2025
  (Q10) and nothing under HS 282200 (Q11, Q19). The real flow is
  cobalt hydroxide: DRC exported 654,793 t of cobalt oxides /
  hydroxides (HS 282200) to the world in 2024, worth $5.53bn (Q21) —
  but China records only 96 t of HS 282200 imports from the whole
  world in 2024 (Q22), so China classifies its DRC cobalt-hydroxide
  intake under another code, or the openly accessible preview does not
  carry it. Either way the bilateral DRC→China volume is not
  identifiable from the openly accessible Comtrade preview, so F04
  stays qualitative and the DRC world total is recorded instead of a
  bilateral guess.
- The preview API's bilateral records disagree across reporters in
  both directions (F01: exporter > mirror; F07: mirror > exporter),
  so every documented volume should be read as the named reporter's
  record, not as a reconciled bilateral total. 2024 values are
  recorded alongside 2025 in the audit table for comparison.

### 5. Facility locations — documented plant and mine coordinates (accessed 3 December 2026)
Used for: the coordinates of 14 of the 24 nodes in
`data/raw/supply_chain_nodes_raw.csv` and
`data/supply_chain_nodes.csv` (`location_type = facility`,
`documentation_status = documented`). Each facility node names the
facility and the exact published source of its coordinates in the
`location_source` column; no coordinate was guessed or estimated.

Method: coordinates were taken only from publicly documented sources
— Wikipedia facility pages, Mindat.org mineral localities,
company/industry filings (ASX, technical reports), AidData project
records linked to an OpenStreetMap way, and peer-reviewed studies.
Where two independent sources gave coordinates they agree to ~0.01°
or better. Street addresses from company reports were also checked
against OpenStreetMap Nominatim (7 addresses queried on 3 December
2026 — CATL Ningde, Huayou Tongxiang, Ganfeng Xinyu, Jinchuan
Jinchang, LG Energy Solution Ochang, CATL Debrecen, Panasonic
Suminoe): Nominatim returned no entries for any of them, so no
coordinates were derived from addresses.

Documented nodes:

| Node | Facility | Coordinates | Source |
| --- | --- | --- | --- |
| N01 | Greenbushes Lithium Mine, Australia | -33.866, 116.065 | Wikipedia "Greenbushes mine"; IGO/Talison ASX filing corroborates |
| N02 | Salar de Atacama brine operations (SQM/Albemarle), Chile | -23.500, -68.250 | Peer-reviewed salar study (23°30′S 68°15′W) |
| N04 | Bikita Mine, Zimbabwe | -19.959, 31.432 | Mindat.org Bikita locality |
| N05 | Salar de Olaroz mine, Argentina | -23.475, -66.666 | Wikipedia "Salar de Olaroz mine" |
| N06 | Tenke Fungurume Mine, DRC | -10.568, 26.196 | Wikipedia "Tenke Fungurume Mine" |
| N07 | Weda Bay Nickel / IWIP complex, Indonesia | 0.476, 128.001 | Global Energy Monitor wiki (power station on the IWIP site, exact); OreMaps corroborates |
| N08 | Rio Tuba Mine, Philippines | 8.570, 117.419 | Wikipedia "Rio Tuba mine"; Mindat corroborates |
| N09 | Talnakh Cu-Ni deposit (Oktyabrsky), Russia | 69.492, 88.424 | Mindat.org Talnakh deposit |
| N10 | Molo Mine, Madagascar | -24.002, 45.130 | Wikipedia "Molo mine" |
| N11 | Balama Graphite Mine, Mozambique | -13.299, 38.667 | Global Energy Monitor wiki (mine-campus solar farm, exact) |
| N17 | Indonesia Morowali Industrial Park (IMIP) | -2.826, 122.155 | AidData (OSM way 299975400); peer-reviewed study corroborates |
| N18 | Salar de Atacama lithium carbonate plant (SQM), Chile | -23.500, -68.250 | Same salar location as N02; extraction and carbonate plant are co-located |
| N22 | Tesla Gigafactory Nevada, USA | 39.538, -119.440 | Wikipedia "Gigafactory Nevada"; Global Energy Monitor wiki corroborates |
| N24 | Tesla Gigafactory Shanghai, China | 30.870, 121.769 | Wikipedia "Gigafactory Shanghai" |

Country/region-level nodes (10) — kept at centroids, with the reason:

| Node | Why no facility location |
| --- | --- |
| N03 China lithium mining | Production is dispersed across brine (Qinghai/Tibet) and hard-rock (Jiangxi/Sichuan) operations; no single mine represents the 21.4% share |
| N12 Brazil graphite mining | Three Nacional de Grafite plants (Itapecerica, Pedra Azul, Salto da Divisa, Minas Gerais); no published coordinates found for the individual mines |
| N13 China lithium refining | Ganfeng Lithium HQ/plant address is documented (Longteng Road, Xinyu, Jiangxi) but no published plant coordinates found; refining is spread across many plants |
| N14 China cobalt refining | Huayou Cobalt Tongxiang refinery address is documented (No. 18 Wuzhen East Road, Tongxiang, Zhejiang; Wood Mackenzie lists the plant) but no published plant coordinates found |
| N15 China graphite processing | Processing is dispersed across many anode plants (Heilongjiang, Inner Mongolia, Shandong, …); no single representative plant documented |
| N16 China nickel refining | Jinchuan Group (China's largest nickel producer) address is documented (Jinchang, Gansu; nickel smelter at 2 Lanzhou Road) but no published plant coordinates found |
| N19 China cell manufacturing | CATL HQ/manufacturing hub address is documented (No. 2 Xingang Road, Zhangwan, Ningde, Fujian) but no published plant coordinates found |
| N20 South Korea cell manufacturing | LG Energy Solution Ochang Energy Plant (Cheongju) is documented as the mother factory but no published coordinates found |
| N21 Japan cell manufacturing | Panasonic Energy Suminoe factory (Osaka) is documented but no published coordinates found |
| N23 EU cell manufacturing / EV assembly | Regional aggregate across many plants and countries; CATL Debrecen (Southern Industrial Park, Hungary) is documented as Europe's largest new cell plant (production starting 2025) but no published coordinates found |

Representativeness caveats: a facility node marks one named site, not
the whole country's output. N01 (Greenbushes), N07 (Weda Bay), N10
(Molo) and N17 (IMIP) are the largest/representative sites for their
countries, but national totals in the notes cover all sites. N02 and
N18 share one point because brine extraction and carbonate production
are co-located at the Salar de Atacama. N22 marks cell manufacturing
only; US EV assembly (Fremont, Austin) is at separate sites.

## How the raw tables were made

The USGS and IEA publish these tables as PDF, not as downloadable
CSVs. The values in `data/raw/` were transcribed by hand from the PDFs
above on 3 December 2026. `src/build_data.py` re-checks every
transcription: it recomputes all shares from the tonnages, checks the
listed countries against the published world totals, and fails loudly
on any inconsistency. Run `python src/build_data.py --check-only` to
re-run the checks without writing files.

Trade volumes were pulled from the UN Comtrade public preview API on
3 December 2026 (see Section 4); every query and its returned values
are logged in `data/raw/comtrade_2025_queries.csv`, and
`src/build_data.py` recomputes each documented flow volume from that
audit table. Facility coordinates were taken from the published
sources listed per node in Section 5; no coordinate was guessed.

## Revision log (2025 vintage vs 2024 vintage)

### What changed in 2025 (data year 2025 vs 2024, MCS 2025 vintage)
- Lithium world mine production: 240,000 t (2024) → 290,000 t (2025e),
  +31% per the MCS 2026 text; Australia's share fell 36.7% → 31.7%
  while China rose 17.1% → 21.4%; Argentina 18,000 → 23,000 t, Mali
  0 → 9,400 t, Zimbabwe 22,000 → 28,000 t.
- Cobalt world mine production: 290,000 t → 310,000 t; Congo
  220,000 → 230,000 t (share 75.9% → 74.2%); Indonesia 28,000 →
  44,000 t (9.7% → 14.2%).
- Nickel world mine production: 3.7 Mt → 3.9 Mt; Indonesia 2.2 Mt →
  2.6 Mt (59.5% → 66.7%); Australia fell 110,000 → 45,000 t as mines
  went into care and maintenance; Philippines fell 330,000 → 270,000 t.
- Graphite world mine production: 1.6 Mt → 1.8 Mt; China 1.27 Mt →
  1.4 Mt (79.4% → 77.8%); Tanzania more than doubled, 25,000 →
  75,000 t.
- Refining: lithium China 70% → ~74% (75% per IEA text); cobalt China
  ~75% → ~76%; graphite China >90% → 94.4%; nickel Indonesia ~45% →
  45.1%, China ~35% → 31.1%.
- Downstream: cell capacity >3 TWh → >4 TWh, China ~85% → over 80%;
  EV battery demand 950 GWh → 1.2 TWh, China 60% in both years;
  cathode is now split by chemistry (LFP 98%, nickel-based 67%).

### Revisions to the 2024 figures themselves (MCS 2026 vs MCS 2025)
MCS 2026 revises several 2024 values. The retained `*_2024.csv`
files still carry the MCS 2025 vintage; the revisions below are
recorded so the two vintages are not mixed silently.
- Lithium 2024 world total: 240,000 t → 222,000 t. Argentina 18,000 →
  13,800 t; Australia 88,000 → 82,700 t; Chile 49,000 → 48,900 t;
  Zimbabwe 22,000 → 20,000 t; Mali 770 t (new producer, not listed in
  MCS 2025); Namibia removed.
- Cobalt 2024 world total: 290,000 t → 302,000 t. Indonesia 28,000 →
  35,000 t; Congo 220,000 → 226,000 t; Australia 3,600 → 4,780 t;
  Canada 4,500 → 3,350 t; Philippines 3,800 → 3,100 t; Russia 8,700 →
  8,000 t; China 2,000 t (not listed in the MCS 2025 table).
- Nickel 2024 world total: 3,700,000 t → 3,710,000 t. Indonesia
  2,200,000 → 2,310,000 t; Canada 190,000 → 125,000 t ("revised
  significantly based on a Government report"); Australia 110,000 →
  98,000 t; Brazil 77,000 → 67,500 t; Philippines 330,000 → 354,000 t;
  New Caledonia 110,000 → 116,000 t; China 120,000 → 115,000 t
  (estimate); Russia 210,000 → 205,000 t; US 8,000 → 7,490 t.
- Graphite 2024 world total: 1,600,000 t → 1,550,000 t. Mozambique
  75,000 → 39,000 t; India 27,800 → 17,600 t; Korea, Republic of 9,600
  → 1,000 t; Brazil 68,000 → 58,000 t; Canada 20,000 → 11,700 t;
  Madagascar 89,000 → 85,000 t; Tanzania 25,000 → 27,000 t; Vietnam
  2,000 → 500 t.

## Refresh log

- **2026-12-03** — Map upgrade: 14 of 24 nodes moved from country
  centroids to documented facility locations (Section 5; sources
  Wikipedia, Mindat.org, AidData/OSM, peer-reviewed studies, company
  filings — no coordinates guessed; 10 nodes stay country/region
  level with the reason recorded per node). Bilateral trade volumes
  added from UN Comtrade 2025 for 4 of 12 flows (F01 3,955,745 t
  spodumene AUS→CHN; F07 188,584 t nickel matte IDN→CHN; F10 5,132 t
  graphite MOZ+MDG→CHN; F11 1,596,998 t Li-ion batteries CHN→USA+DEU),
  with a full query audit trail in
  `data/raw/comtrade_2025_queries.csv`; F04 cobalt stays qualitative
  (bilateral volume not identifiable in the openly accessible preview).
  Concentration (HHI / top shares) recomputed on the unchanged 2025
  mining/refining data — all values identical to the 2025 vintage.
  Notebook, app and README updated to match the new CSVs.

- **2026-12-03** — Full vintage upgrade 2024 → 2025: USGS MCS 2026
  (Feb 2026), IEA GCMO 2026 (16 Jul 2026), IEA GEVO 2026 (May 2026,
  revised version). New raw files `*_2025_raw.csv`, new cleaned files
  `*_2025.csv`, `src/build_data.py` / notebook / app / README updated
  to the 2025 vintage; 2024 files retained. Monthly check from now on
  is `python src/refresh_data.py` (see `docs/REFRESH.md`).

## What is NOT in this dataset

- 10 of 24 map points are still country/region centroids (integer
  degrees) for visualisation only, labelled
  `documentation_status = country_level` in
  `data/supply_chain_nodes.csv`. They are not mine, refinery, or
  factory locations. The 14 facility nodes are labelled `documented`
  with a named facility and source per node (Section 5).
- 8 of 12 flows carry no bilateral volume: 4 are domestic (no
  cross-border trade exists by definition) and 4 are qualitative
  (F03, F05, F12 multi-destination aggregates; F04 cobalt — the
  bilateral DRC→China volume is not identifiable in the openly
  accessible Comtrade preview, see Section 4). Documented volumes are
  gross weights from the Comtrade preview API and the two sides of a
  flow do not always agree there; the reporter of record is used and
  every discrepancy is logged.
- No prices, no forecasts. All figures are 2025 observed/estimated
  production and shares, except the IEA 2030 demand projection quoted
  in the README, which is labelled as a projection.
