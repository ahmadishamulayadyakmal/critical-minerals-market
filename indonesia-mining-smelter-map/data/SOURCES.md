# Data sources

All figures in `data/` are transcribed from the publications below. Nothing
is modelled, interpolated, or estimated by this repository except the
derived columns documented in `src/build_data.py` (province summary,
nearest port, straight-line distance). Access date for every source:
**3 December 2026**.

## Vintage and revision log (2023 edition → this edition)

This edition moves production and the facility table from the USGS
Minerals Yearbook 2023 to the **Minerals Yearbook 2024 (Indonesia
chapter, published August 2026)**. The 2023-vintage outputs
(`data/production_2019_2023.csv`, built from MYB 2023) are retained in
`data/` as the archived previous vintage; the current tables are
`data/production_2019_2024.csv` and the rebuilt `data/smelters.csv`.

- **No revisions to 2020–2023 production.** MYB 2024's Table 1
  reproduces the 2020–2023 values exactly as MYB 2023 published them
  (mined nickel 2,030,000 t in 2023; NPI 1,390,000 t; MHP 180,000 t).
  The 2019 column is carried from MYB 2023, which MYB 2024 drops.
- **New 2024 column** (all USGS estimates): mined nickel 2,310,000 t;
  NPI 1,600,000 t Ni (about 11,000,000 t gross); matte 250,000 t;
  MHP 290,000 t; ferronickel 20,103 t Ni (about 101,000 t gross);
  mined cobalt 35,000 t.
- **New product row: cobalt sulfate** (refinery production), 1,533 t Co
  in 2023 and 2,900 t Co (est.) in 2024. MYB 2023 had no such row.
- **Fleet counts are unchanged and remain the 2023 vintage.** MYB 2024
  publishes no new fleet counts: 44 Class II smelters and 3 HPAL plants
  operating, 210 Mt/yr saprolite and ~24 Mt/yr limonite appetite, 25 +
  6 under construction and 28 + 10 in planning are all still the 2023
  figures (MYB 2023, p.12.2, quoted in the 2024 chapter's narrative).
- **Facility table: one row removed, one confirmed, two started.**
  See the Century Metalindo correction and the Huafei note below.

## Primary source — the smelter fleet

### USGS Minerals Yearbook 2024, Indonesia chapter (August 2026)

| File | What it supports | URL |
|---|---|---|
| `smelters.csv` (14 RKEF, 3 matte, 4 HPAL rows dated 2024), `fleet_summary.csv`, `production_2019_2024.csv` | Table 1 production 2020–2024; Table 2 structure of the industry (facility, location, estimated annual capacity); narrative (Indonesia #1 mined nickel at 62% of global output, #2 mined tin at 19%, #2 mined cobalt at 12%; GDP growth 5.0%, nominal GDP USD 1.4 trillion; total exports USD 265 bn; NPI + ferronickel exports USD 14.1 bn; MEMR considering a moratorium on new NPI/ferronickel smelters; MIND ID raised its Vale Indonesia stake to 34%) | https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-indonesia.pdf |
| `production_2019_2024.csv` (2019 column) | Table 1 production 2019, from the previous edition (MYB 2023) | https://pubs.usgs.gov/myb/vol3/2023/myb3-2023-indonesia.pdf |
| `production_2019_2024.csv` (cross-check) | Same tables, reproduced with commentary | https://www.teramine.id/en/news/nickel-smelter-indonesia |

The previous edition (MYB 2023, June 2025) remains the source for the
2019 production column and for the fleet counts, which MYB 2024 does
not republish.

U.S. Geological Survey publications are U.S. government works in the
public domain. The Yearbook chapter cites Badan Pusat Statistik (BPS) for
trade values and the Directorate General of Mineral and Coal (MEMR) for
the 2023 ore-production realisation of 193.5 million tonnes and the
mine-integrated smelter count.

**Capacity units, read carefully.** Table 2 capacities for ferronickel /
NPI smelters are nominal annual capacity in thousand tonnes **gross
weight** (recorded here in `capacity_kt_gross_per_year`); HPAL and matte
capacities are in tonnes of **nickel content**
(`capacity_t_ni_per_year`, cobalt in `capacity_t_co_per_year`). Capacity
is not throughput: a plant's capacity is not what it eats or produces.

## Post-2024 HPAL additions (3 rows in `smelters.csv`)

The USGS 2024 vintage records 4 HPAL plants. Three more started production
in 2025 and are included with `status = operating_2025` (ESG, Meiming)
or `operating_post2023` (Obi Nickel Cobalt, start date not published):

| Facility | Evidence |
|---|---|
| PT Huafei Nickel Cobalt (IWIP, Weda Bay) | **Now in the USGS 2024 vintage** (Table 2: 120,000 t Ni, 15,000 t Co at IWIP) — see the resolved location note below. Also SMM field-trip report 2025 (construction Feb 2022, commissioned Jul 2023): https://news.metal.com/newscontent/103374085-the-fifth-stop-of-2025-smm-indonesia-nickel-field-trip---indonesia-weda-bay-industrial-park ; also Emerman 2026 and CREA/GEM 2026 |
| PT Obi Nickel Cobalt (Obi Island) | Emerman 2026, listing the seven HPAL projects: https://www.pacni.gov.uk/files/pacni/2026-09/filtered_tailings_in_indonesia.pdf (capacity not published in sources read — left blank) |
| PT ESG New Energy Material (IMIP) | Emerman 2026 (started production Jan 2025); capacity 60,000 t Ni / 7,000 t Co per the SMM project table reproduced at https://idn-2026.metal.com/sharing/nickel_indonesia_en.html |
| PT Meiming New Energy Material (IMIP) | Emerman 2026 (started Q1 2025; capacity not published in sources read — left blank) |

**Location discrepancy, resolved.** One secondary HPAL table
(metal.com, above) listed Huafei at IMIP; the SMM field-trip report, the
CREA/GEM captive-coal report, and Emerman 2026 all place Huafei at the
Weda Bay Industrial Park (IWIP). The USGS Minerals Yearbook 2024 now
lists Huafei at IWIP as well, confirming the latter three. The conflict
is recorded here for the record; the repository follows IWIP.

**Century Metalindo correction.** The MYB 2022 and MYB 2023 chapters
wrongly listed PT Century Metalindo's ferronickel plant at Pomalaa
(Kolaka, Southeast Sulawesi). MYB 2024 corrects it to Cikande, Serang,
Banten. The correction is confirmed independently: the company registry
gives its head office and factory at Kawasan Industri Modern Cikande,
Banten, with ore shipped from Kolaka and processed in Serang, Banten,
and the MEMR 2022 table lists "Century Metalindo FeNi 25 Banten".
Banten is outside this map's three-province scope (Central Sulawesi,
Southeast Sulawesi, North Maluku), so the row has been **removed**:
24 facilities (14 RKEF) instead of 25 (15 RKEF); Southeast Sulawesi
falls from 5 to 4 facilities and its Class II gross capacity from
2,990 to 2,940 kt/yr; mapped Class II gross capacity falls from 11,160
to 11,110 kt/yr; smelters mapped at 0.0 km from a port fall from 23 of
25 to 22 of 24. The removal is a correction of a USGS error, not a
plant closure — nothing about Century Metalindo's actual operation
changed.

## Industrial parks, mines, ports

| File | Source |
|---|---|
| `parks.csv` — IMIP | Wikipedia, "Morowali Industrial Park": https://en.wikipedia.org/wiki/Morowali_Industrial_Park (2,000 ha; Bahodopi; seaport, airport, 2 GW coal power; 50 companies, USD 34.3 bn investment by Dec 2024) |
| `parks.csv` — IWIP | SMM field-trip report 2025 (groundbreaking 2018; smelting from Apr 2020; 14 power units, 4.5 GW designed, ~3.7 GW operational): https://news.metal.com/newscontent/103374085-the-fifth-stop-of-2025-smm-indonesia-nickel-field-trip---indonesia-weda-bay-industrial-park ; Climate Rights International, "Nickel Unearthed": https://cri.org/reports/nickel-unearthed/ (5,000 ha, Lelilef village) |
| `parks.csv` — Morosi / Obi / North Morowali | USGS MYB 2023 Table 2 (facility locations); Cabinet Secretariat (Setkab) GNI inauguration remarks, 27 Dec 2021: https://setkab.go.id/en/remarks-of-president-of-the-republic-of-indonesia-at-the-inauguration-of-pt-gnis-nickel-smelter-in-morosi-industrial-estate-konawe-regency-southeast-sulawesi-province-27-december-2021/ |
| `mines.csv` — Morowali concession | Carnegie Endowment, "How Indonesia Used Chinese Industrial Investments to Turn Nickel into the New Gold" (2023): https://carnegieendowment.org/research/2023/04/how-indonesia-used-chinese-industrial-investments-to-turn-nickel-into-the-new-gold (Sulawesi Mining Investment concession 47,040 ha) |
| `mines.csv` — Weda Bay concession | Project Multatuli (2024), citing Eramet: https://storiesfromindonesia.com/2024/02/13/elections-china-downstream-the-tentacles-of-indonesias-nickel-oligarchy-by-project-multatuli-part-5/ (concession 45,065 ha; resources 634.9 Mt ore) |
| `mines.csv` — Pomalaa / Gebe / Buli (Antam) | PT Aneka Tambang Tbk company reports and reserves statements (Pomalaa mine ~7,589 ha, 2007 vintage; Gebe and Buli mines; FeNi I–III at Pomalaa) |
| `mines.csv` — North Konawe row | Regency-level mining area, not a single named concession; mapped at the regency capital (Wanggudu). Included to show that nickel mining extends beyond the three hub regencies; see "Limitations" in the README. |
| `ports.csv` | Park and company sources above; Pomalaa port (6 m draft, ore and ferronickel loading) per Antam company reporting; Kendari, Bungku, Kolonodale and Gebe Island ports are the named ports serving those areas per OpenStreetMap |

## Geocoding

All coordinates come from OpenStreetMap Nominatim
(https://nominatim.openstreetmap.org, accessed 3 Dec 2026) for the
district town, village, or island named in `data/raw/geocodes.csv`.
Precision is recorded per point (`village`, `district town`, `city`,
`island centroid`). **No point is a plant-gate coordinate.** Sites that
share a place (for example the IMIP tenants at Fatufia) share its
geocode, so a 0.0 km distance to the park's port means "mapped at the
same place", not "at the dock".

## Per-file notes

### `smelters.csv`
- 24 rows: 14 RKEF, 7 HPAL, 3 matte. The 3 matte rows are the
  nickel-in-matte capacities from USGS Table 2 (Vale Sorowako is outside
  the three-province scope and is excluded; the matte rows here are
  Tsingshan Morowali, Huake Weda Bay, and Antam Pomalaa).
- `status`: `operating_2023` (USGS 2023 vintage), `operating_2024`
  (Huafei, confirmed at IWIP by MYB 2024), `operating_2025` (ESG and
  Meiming, started Jan / Q1 2025), `operating_post2023` (Obi Nickel
  Cobalt, start date not published), `not_operating_2024` (PT Fajar
  Bhakti Lintas Nusantara, recorded by MEMR in Jan 2024 as not operating
  because of high costs, including coking coal).
- Blanks mean "not published in the sources read", not zero.

### `mines.csv`
- 10 rows at district / regency / island level. These are mining areas,
  not individual pits; concession areas are given only where a source
  states them (Morowali 47,040 ha; Weda Bay 45,065 ha; Pomalaa ~7,589 ha).

### `distances.csv`
- Straight-line (haversine) distance from each site's geocode to the
  nearest of the 9 listed ports. Road and sea distances are longer;
  no road/sea routing data was used.
