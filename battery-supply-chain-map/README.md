# Global Battery Supply Chain Map

> **Data as of 3 December 2026: USGS MCS 2026, IEA GCMO 2026 (16 Jul 2026), IEA GEVO 2026 (May 2026). Data year 2025 (estimates).**

Where does geographic concentration create the biggest supply risk in the
battery chain — at the mine, at the refinery, or at the cell plant — and
which countries hold the leverage at each stage?

This project maps the global lithium-ion battery supply chain for four
metals (lithium, cobalt, nickel, natural graphite) using open data for
2025, and measures concentration at each stage with top-country shares
and the Herfindahl-Hirschman Index (HHI).

The 2024 vintage is retained in `data/` (`*_2024.csv`) for comparison;
the 2025 files are the current vintage. What changed between vintages
is logged in [`data/SOURCES.md`](data/SOURCES.md) — including
revisions to the 2024 figures themselves in the newer USGS edition.

## Key findings (all figures 2025)

**1. Mining is concentrated in one country per metal — except lithium.**
Congo (Kinshasa) mined 74.2% of the world's cobalt (230,000 of 310,000 t),
Indonesia mined 66.7% of nickel (2.6 of 3.9 Mt), and China mined 77.8% of
natural graphite (1.4 of 1.8 Mt). Lithium is the exception: Australia
leads with 31.7% (92,000 of 290,000 t), followed by China (21.4%) and
Chile (19.3%). Lithium is also the fastest-moving market: world output
rose 31% in 2025 to 290,000 t as new capacity in Argentina, Mali and
Zimbabwe came online. Source: USGS Mineral Commodity Summaries 2026.

**2. Refining is the chokepoint — more concentrated than mining.**
China refines about 74% of lithium chemicals (75% per the IEA text),
about 76% of cobalt, and 94.4% of battery-grade graphite. The IEA's
2026 Annex now publishes a country breakdown for the top refiners, so
these are computed shares, not single top-country estimates as in the
2024 vintage. Across energy minerals, the average top-refiner share
reached a record of about 72% in 2025. Source: IEA Global Critical
Minerals Outlook 2026.

**3. Nickel is the exception that proves the rule — and it is Indonesia.**
After the 2020 ore export ban, Indonesia became the world's largest
nickel refiner with 45.1% of global refined output in 2025, ahead of
China at 31.1%. Indonesia's mined share rose further, to two-thirds of
world output. The caveat is ownership, not geography: Chinese firms
hold major positions in Indonesian nickel processing, and the IEA notes
that virtually all refined-nickel supply growth in 2023–2025 came from
the dominant supplier. Sources: IEA Global Critical Minerals Outlook
2026 for the 45.1% share and the ownership note. The 2024-vintage
estimate that Indonesian companies own only about 10% of domestic
capacity is not repeated in the 2026 Outlook and is not carried here.

**4. Concentration is rising, not falling.**
On the HHI scale (US DOJ bands: <1500 unconcentrated, 1500–2500
moderate, >2500 highly concentrated), cobalt mining scores 5,730,
graphite mining 6,117, nickel mining 4,618, and lithium mining 2,023
(moderate — the only mining stage below the "highly concentrated" line).
Refining HHI ranges are 5,767–5,789 for lithium, 5,847–6,090 for cobalt,
8,920–8,927 for graphite, and 3,013–3,429 for nickel. The ranges are
narrower than in the 2024 vintage because the IEA Annex now itemises
the second and third refiners. Sources: USGS MCS 2026; IEA GCMO 2026;
HHI computed in `notebooks/01_supply_chain_mapping.ipynb`.

**5. Cells are where concentration turns into market power.**
Global battery-cell manufacturing capacity passed 4 TWh in 2025, over
80% of it in China (the EU and US hold 6–7% each); China produced 80%
of the world's battery cells. EV battery demand reached 1.2 TWh in 2025
(+~30% vs 2024), 60% of it in China, and the IEA projects demand of
almost 3 TWh by 2030 under both its Current Policies and Stated Policies
scenarios. Cathode tells the same story by chemistry: China produced
98% of LFP cathode materials and two-thirds of nickel-based cathode
material in 2025. Source: IEA Global EV Outlook 2026.

**6. The physical flows match the concentration story — where they can
be measured.** Australia shipped 3,955,745 t of spodumene concentrate
to China in 2025 ($2.79bn); Indonesia shipped 188,584 t of nickel
matte to China ($1.80bn); China exported 1,596,998 t of lithium-ion
batteries to the US and Germany ($25.28bn). African graphite is the
small flow: China imported only 5,132 t from Mozambique and Madagascar
combined in 2025, after the Balama mine suspension. Source: UN
Comtrade 2025 (HS 253090 / 750110 / 850760 / 250410); every query is
logged in `data/raw/comtrade_2025_queries.csv`. The cobalt flow — the
chain's biggest single-country dependency — has no documented bilateral
volume: the DRC→China hydroxide split is not identifiable in the
openly accessible Comtrade preview.

**7. The map now shows real places, not just countries.** 14 of 24
nodes sit on documented facility locations — Greenbushes, Salar de
Atacama, Bikita, Olaroz, Tenke Fungurume, Weda Bay, Rio Tuba, Talnakh,
Molo, Balama, IMIP Morowali, Giga Nevada and Giga Shanghai — each with
a published source in `data/SOURCES.md`. The other 10 stay at
country/region level, mostly because Chinese refining and cell plants
have documented street addresses but no published coordinates.

**The short version:** the chain is mined in a few countries, refined
mostly in one, and built into cells mostly in the same one. The risk is
not geology — reserves are spread out — it is midstream processing and
cell manufacturing.

## What is in this repo

| Path | Contents |
| --- | --- |
| `data/` | Cleaned CSVs: mining production, refining shares, downstream shares, supply-chain nodes and flows, concentration metrics — `*_2025.csv` is the current vintage; `*_2024.csv` files are retained for comparison |
| `data/raw/` | Hand-transcribed source tables, exactly as published, with source per row (`*_2025_raw.csv` current; `*_2024_raw.csv` retained); `comtrade_2025_queries.csv` is the audit trail of every UN Comtrade query behind the flow volumes |
| `data/SOURCES.md` | Exact source, URL, and access date for every file; revision log |
| `src/build_data.py` | Validates the transcriptions, recomputes all shares, computes HHI, writes `data/` |
| `notebooks/01_supply_chain_mapping.ipynb` | Executed analysis: cleaning, concentration, charts |
| `app/app.py` | Interactive Streamlit app: map, stage/metal filters, flow view |
| `outputs/` | Charts generated by the notebook |
| `src/refresh_data.py` | Monthly edition-availability check (see `docs/REFRESH.md`) |

## How to run

```bash
# 1. Rebuild the cleaned tables from the raw transcriptions (validates everything)
python src/build_data.py

# 2. Re-run the notebook (halts on any cell error)
jupyter nbconvert --to notebook --execute notebooks/01_supply_chain_mapping.ipynb \
    --output 01_supply_chain_mapping.ipynb

# 3. Launch the interactive map
pip install -r app/requirements.txt
streamlit run app/app.py
```

Requires Python 3.10+ and the packages in `requirements.txt`
(pandas, plotly, folium, matplotlib, streamlit).

## How the map works

- **Choropleth:** country share of mine production or refining, by metal.
- **Points:** one marker per country-stage, coloured by stage. 14 of
  24 markers sit on documented facility locations (larger markers —
  mines, refineries, gigafactories, each with a published source in
  `data/SOURCES.md`); the other 10 are approximate country/region
  centroids, labelled as such in the marker popup.
- **Flow view:** a Sankey diagram of the chain (mining → refining →
  cell manufacturing → EV assembly) per metal. Link weights are equal
  (direction only) — the four flows with UN Comtrade 2025 volumes
  (lithium ore Australia→China, nickel matte Indonesia→China, graphite
  Mozambique/Madagascar→China, batteries China→US/Germany) show their
  tonnages as labels; the rest are qualitative or domestic.
- **Concentration table:** top-1 share, top-3 share, and HHI per metal
  and stage.

## Data sources and limitations

- **Mining:** USGS Mineral Commodity Summaries 2026 (February 2026),
  data year 2025 (estimates). See `data/SOURCES.md` for the chapter PDFs.
- **Refining and downstream:** IEA Global Critical Minerals Outlook 2026
  (published 16 July 2026) and IEA Global EV Outlook 2026 (May 2026), data year 2025.
- **Map points are documented where possible, centroids otherwise.**
  14 of 24 nodes are documented facility locations with a published
  source per node (`documentation_status = documented` in
  `data/supply_chain_nodes.csv`); the other 10 are country/region
  centroids (`country_level`), mostly Chinese refining and cell plants
  whose street addresses are documented but whose coordinates are not
  published. No coordinate was guessed.
- **Trade volumes cover 4 of 12 flows** (UN Comtrade 2025, gross
  weights; reporter of record used throughout — see
  `data/SOURCES.md` for the discrepancies between the two sides'
  records). Four flows are domestic (no cross-border trade exists) and
  four remain qualitative, including the DRC→China cobalt flow, whose
  bilateral volume is not identifiable in the openly accessible
  Comtrade preview.
- **Refining shares are IEA estimates, not a census.** The GCMO 2026
  Annex publishes a country breakdown for the top refiners, so refining
  HHI is still reported as a range (residual excluded vs residual as one
  block), but the range is now narrow; the country shares themselves are
  computed from the Annex tonnages in `data/raw/`.
- **USGS world totals are rounded**, so listed-country shares sum to
  97–102% depending on the metal (cobalt 101.4%, graphite 97.1% in
  2025). Shares are computed against the published world total; the
  residual is reported, not hidden.
- **Cathode shares are by chemistry in 2025** (LFP 98% China,
  nickel-based two-thirds China) — the IEA does not publish a single
  blended cathode share for 2025, so the 2024 blended ~85% figure is
  not carried forward. Anode (>90% China) is an IEA figure as reported
  in the 2026 outlooks.
- All figures are 2025 observed/estimated values, except the IEA 2030
  demand projection quoted above, which is labelled as a projection.

## License

MIT. Data remains under the terms of its sources (USGS public domain;
IEA — see the IEA website for reuse terms).
