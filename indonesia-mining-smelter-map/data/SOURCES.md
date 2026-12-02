# Data sources

All figures in `data/` are transcribed from the publications below. Nothing
is modelled, interpolated, or estimated by this repository except the
derived columns documented in `src/build_data.py` (province summary,
nearest port, straight-line distance). Access date for every source:
**2 December 2026**.

## Primary source — the smelter fleet

### USGS Minerals Yearbook 2023, Indonesia chapter (advance release, June 2025)

| File | What it supports | URL |
|---|---|---|
| `smelters.csv` (15 RKEF, 3 matte, 3 HPAL rows dated 2023), `fleet_summary.csv`, `production_2019_2023.csv` | Table 1 production 2019–2023; Table 2 structure of the industry (facility, location, estimated annual capacity); fleet counts (44 Class II, 3 HPAL) and ore consumption (210 Mt saprolite, ~24 Mt limonite) | https://pubs.usgs.gov/myb/vol3/2023/myb3-2023-indonesia.pdf |
| `production_2019_2023.csv` (cross-check) | Same tables, reproduced with commentary | https://www.teramine.id/en/news/nickel-smelter-indonesia |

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

## Post-2023 HPAL additions (4 rows in `smelters.csv`)

The USGS 2023 vintage records 3 HPAL plants. Four more started production
in 2023–2025 and are included with `status = operating_post2023`:

| Facility | Evidence |
|---|---|
| PT Huafei Nickel Cobalt (IWIP, Weda Bay) | SMM field-trip report 2025 (construction Feb 2022, commissioned Jul 2023; designed 120,000 t Ni, 15,000 t Co): https://news.metal.com/newscontent/103374085-the-fifth-stop-of-2025-smm-indonesia-nickel-field-trip---indonesia-weda-bay-industrial-park ; also Emerman 2026 and CREA/GEM 2026 |
| PT Obi Nickel Cobalt (Obi Island) | Emerman 2026, listing the seven HPAL projects: https://www.pacni.gov.uk/files/pacni/2026-09/filtered_tailings_in_indonesia.pdf (capacity not published in sources read — left blank) |
| PT ESG New Energy Material (IMIP) | Emerman 2026 (started production Jan 2025); capacity 60,000 t Ni / 7,000 t Co per the SMM project table reproduced at https://idn-2026.metal.com/sharing/nickel_indonesia_en.html |
| PT Meiming New Energy Material (IMIP) | Emerman 2026 (started Q1 2025; capacity not published in sources read — left blank) |

**Location discrepancy, disclosed.** One secondary HPAL table
(metal.com, above) lists Huafei at IMIP; the SMM field-trip report, the
CREA/GEM captive-coal report, and Emerman 2026 all place Huafei at the
Weda Bay Industrial Park (IWIP). This repository follows the latter
three and records the conflict here.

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
(https://nominatim.openstreetmap.org, accessed 2 Dec 2026) for the
district town, village, or island named in `data/raw/geocodes.csv`.
Precision is recorded per point (`village`, `district town`, `city`,
`island centroid`). **No point is a plant-gate coordinate.** Sites that
share a place (for example the IMIP tenants at Fatufia) share its
geocode, so a 0.0 km distance to the park's port means "mapped at the
same place", not "at the dock".

## Per-file notes

### `smelters.csv`
- 25 rows: 15 RKEF, 7 HPAL, 3 matte. The 3 matte rows are the
  nickel-in-matte capacities from USGS Table 2 (Vale Sorowako is outside
  the three-province scope and is excluded; the matte rows here are
  Tsingshan Morowali, Huake Weda Bay, and Antam Pomalaa).
- `status`: `operating_2023` (USGS vintage), `operating_post2023`
  (started 2023–2025), `not_operating_2024` (PT Fajar Bhakti Lintas
  Nusantara, recorded by MEMR in Jan 2024 as not operating because of
  high costs, including coking coal).
- Blanks mean "not published in the sources read", not zero.

### `mines.csv`
- 10 rows at district / regency / island level. These are mining areas,
  not individual pits; concession areas are given only where a source
  states them (Morowali 47,040 ha; Weda Bay 45,065 ha; Pomalaa ~7,589 ha).

### `distances.csv`
- Straight-line (haversine) distance from each site's geocode to the
  nearest of the 9 listed ports. Road and sea distances are longer;
  no road/sea routing data was used.
