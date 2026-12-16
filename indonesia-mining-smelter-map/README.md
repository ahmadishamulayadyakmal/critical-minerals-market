# Indonesia Nickel Mining & Smelter Map: Where the Ore Becomes Metal

> **Data as of 3 December 2026: USGS Minerals Yearbook 2024 Indonesia chapter (Aug 2026), fleet counts from the 2023 chapter.**

An interactive map of Indonesia's nickel mining areas, smelters, industrial
parks, and ports in the three provinces that carry the industry —
**Central Sulawesi, Southeast Sulawesi, and North Maluku** — built from
the U.S. Geological Survey's Minerals Yearbook 2024 (Indonesia chapter,
published August 2026) and post-2024 HPAL reporting. Fleet counts
remain the 2023 vintage — the 2024 chapter publishes no new ones.

It asks one question: **where, exactly, does Indonesia's nickel get mined
and processed — and how concentrated is that geography?**

Short answer: very concentrated. Three hubs — Morowali (Central Sulawesi),
Weda Bay and Obi Island (North Maluku) — hold most of the mapped
processing capacity, every mapped smelter sits within 18.7 km
(straight-line) of a port, and the battery route (HPAL) is still a small
minority of the fleet: 3 of 47 plants in 2023.

All numbers below come from the sources in [`data/SOURCES.md`](data/SOURCES.md).
Map points are district-town, village, or island-centroid geocodes from
OpenStreetMap Nominatim — **not plant-gate coordinates** — and sites that
share a place share a point.

## Key findings

### 1. Three hubs carry the industry

| Province | Facilities mapped | RKEF | HPAL | Matte | Class II gross capacity | HPAL Ni capacity |
|---|---:|---:|---:|---:|---:|---:|
| Central Sulawesi | 11 | 6 | 4 | 1 | 4,650 kt/yr | 170,000 t/yr |
| North Maluku | 9 | 5 | 3 | 1 | 3,520 kt/yr | 220,000 t/yr |
| Southeast Sulawesi | 4 | 3 | 0 | 1 | 2,940 kt/yr | 0 |

Central Sulawesi has the most facilities (11 of 24) and Southeast
Sulawesi has **no HPAL plant at all** — its three RKEF smelters (Morosi,
Pomalaa) feed stainless steel, not batteries. North Maluku holds the
largest HPAL nickel capacity (220,000 t/yr) thanks to Obi Island and
Weda Bay. The mapped Class II (RKEF) gross capacity totals
11,110 kt/yr across the three provinces.

### 2. The fleet is overwhelmingly pyrometallurgical

USGS counts **44 Class II smelters** operating in Indonesia in 2023
against **3 HPAL plants**. The Class II fleet consumes a nominal
**210 million tonnes a year of saprolite**; the HPAL plants consume
almost **24 million tonnes a year of limonite**. Another 25 Class II and
6 HPAL plants were under construction, and 28 + 10 in planning.

The Directorate General of Mineral and Coal put 2023 nickel ore
production realisation at **193.5 million tonnes** — so the Class II
fleet's nominal saprolite appetite alone is already at the level of the
country's entire reported ore output. That is the ore constraint behind
the ministry's 2023 plan to limit new Class II construction. Ore
production kept growing: Statista reports about **198.5 million tonnes**
in 2024, and the 2026 RKAB proposal would cut ore output to 250 Mt
(from about 380 Mt of quotas).

### 3. NPI is the volume; the battery route is small but growing fast

Production, tonnes of nickel content (USGS, 2024; 2019 from MYB 2023):

| Product | 2019 | 2023 | 2024 |
|---|---:|---:|---:|
| Mined nickel | 853,000 | 2,030,000 | 2,310,000 |
| Nickel pig iron | 380,000 | 1,390,000 | 1,600,000 |
| Nickel matte | 71,025 | 265,000 | 250,000 |
| Mixed hydroxide precipitate (MHP) | 0 | 180,000 | 290,000 |
| Ferronickel | 25,713 | 21,473 | 20,103 |
| Mined cobalt | 1,100 | 19,000 | 35,000 |
| Cobalt sulfate | 0 | 1,533 | 2,900 |

NPI output in 2024 (1,600,000 t Ni) was **5.5×** MHP (290,000 t Ni),
and ferronickel has shrunk every year since 2020. MHP went from nothing
in 2021 to 290,000 t in 2024 — the HPAL route arriving. Mined cobalt,
recovered as a co-product, rose from 1,100 t (2019) to 35,000 t (2024),
and cobalt sulfate — a new row in the 2024 Yearbook — reached 2,900 t
in 2024 (from 1,533 t in 2023). Nickel matte slipped to 250,000 t in
2024 (from 265,000 t in 2023).

HPAL nickel capacity in the map is **330,000 t/yr from the four plants
in the USGS 2024 vintage** (Obi 100,000; Huafei 120,000; Huayue 60,000;
QMB 50,000), rising to **390,000 t/yr** with the published post-2024
addition (ESG 60,000). The three 2023 plants alone sum to 210,000 t/yr.
Two further HPAL plants (Obi Nickel Cobalt, Meiming) are operating
with capacities not published in the sources read. These three bases (210,000 / 330,000 /
390,000 t/yr) are the rows of the canonical table `../data/indonesia_hpal.csv`; use those names, not
"HPAL capacity" alone.

### 4. Obi Island is the only place that completes the battery chain in-country

In **May 2023** PT Halmahera Persada Lygend completed Indonesia's first
nickel sulfate plant on Obi Island — 240,000 t/yr of nickel sulfate
containing **54,000 t/yr of nickel** — converting MHP into the direct
precursor input for EV battery cathodes. No other mapped site does that
conversion step.

### 5. Processing is port-co-located; mines are the distributed leg

Straight-line distance to the nearest of the 9 listed ports:

- **Every mapped smelter is within 18.7 km of a port**; 22 of 24 are
  mapped at the same place as their port (0.0 km — same town/village
  geocode, not a dock measurement).
- The farthest mine is **69.8 km** from a port (North Konawe mines →
  Kendari Port); the Morowali mines are 6.4 km from IMIP Port.
- The two biggest industrial parks are both coastal by design: IMIP
  (2,000 ha, Bahodopi) and IWIP (5,000 ha, Lelilef, Weda Bay).

## What is in this repository

| File | Contents |
|---|---|
| `data/smelters.csv` | 24 facilities: operator, site, route (RKEF / HPAL / matte), product, capacity, status, coordinates |
| `data/mines.csv` | 10 mining areas: operator, ore type, concession area where published, coordinates |
| `data/parks.csv` | 5 industrial parks: operator, area, year established, notes |
| `data/ports.csv` | 9 ports serving the sites |
| `data/production_2019_2024.csv` | National production by product, 2019–2024 (USGS) |
| `data/fleet_summary.csv` | Fleet counts and ore appetite by route, 2023 (USGS) |
| `data/province_summary.csv` | Computed summary by province |
| `data/distances.csv` | Every site's nearest port and straight-line distance |
| `data/raw/` | The transcribed source tables and the Nominatim geocodes |
| `notebooks/01_mining_smelter_map.ipynb` | Executed analysis: province/route breakdowns, production trends, map |
| `app/app.py` | Streamlit app: interactive map with type/province filters, summary stats |
| `src/build_data.py` | Reproduces `data/` from `data/raw/` (geocode join, province summary, distances) |
| `src/validate_data.py` | Checks every README headline number against the CSVs |

## How to run

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python src/build_data.py        # rebuild data/ from data/raw/
python src/validate_data.py     # verify the README numbers
streamlit run app/app.py        # interactive map
```

## Limitations

- **Points are approximate.** Every coordinate is a district-town,
  village, or island-centroid geocode from OpenStreetMap Nominatim, not
  a plant gate. Sites sharing a place share a point, so 0.0 km distances
  mean "mapped at the same place", and straight-line distances understate
  road and sea distances.
- **Vintage is 2024 for production and facilities, 2023 for the fleet
  counts.** Production and the facility table are the USGS 2024
  position (chapter published August 2026); the fleet counts (44 Class
  II, 3 HPAL) remain the 2023 vintage because the 2024 chapter
  publishes no new fleet counts. Post-2024 HPAL additions are included
  separately and labelled as such; the 2026 count of operating smelters
  is not established here.
- **Capacities are nominal USGS estimates, not throughput.** A plant's
  capacity is not what it produces or consumes.
- **Two HPAL capacities are missing** (Obi Nickel Cobalt, Meiming):
  the plants are operating but no capacity was published in the sources
  read, so the 390,000 t/yr HPAL total is a floor, not a ceiling.
- **One location conflict is now resolved** in `data/SOURCES.md`: a
  secondary HPAL table listed Huafei at IMIP, but the USGS Minerals
  Yearbook 2024 lists it at IWIP (Weda Bay), confirming the three other
  sources this repository followed. The same chapter also corrects an
  earlier USGS error: PT Century Metalindo is not at Pomalaa at all —
  it is at Cikande, Serang, Banten, outside this map's three-province
  scope — so its row has been removed (24 facilities, not 25).
- **Mine rows are areas, not pits.** Concession areas are given only
  where a source states them; the North Konawe row is a regency-level
  mining area mapped at its capital, not a named concession.
- **GNI status is reported, not USGS.** 2026 reporting says PT
  Gunbuster Nickel Industry halted 2 of its 3 smelters amid a PKPU
  (suspension of debt payment) process; it is recorded as a note in
  `data/parks.csv`, not as a change to the 2023 fleet count.
- The before/after story of the 2020 ore export ban is descriptive:
  the ban, Chinese investment, and EV demand overlap, and this map
  does not separate their effects.
