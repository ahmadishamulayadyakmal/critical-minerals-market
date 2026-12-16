# EV Battery Demand Forecast by Chemistry — What LFP vs NMC Means for Nickel

> **Data as of 3 December 2026: IEA Global EV Outlook 2026 (May 2026) anchors, USGS 2024 Indonesia values. Forecast horizon 2030.**

Can the chemistry of the batteries in electric cars change how much
nickel the world needs — and what does that mean for Indonesia, the
country that mines most of it?

Short answer: yes, a lot. By 2030, EV batteries will need between
**719,000 and 1,218,000 tonnes of nickel a year**, and the only thing
that moves the number across that half-a-million-tonne range is which
chemistry wins. Lithium demand barely moves at all — every chemistry
needs lithium. The question is not whether EVs need metals, but
*which* metals, and that is decided by the cathode.

Two extensions added in December 2026 change the edges of that
answer without changing its centre. **Recycling** can only meet a
small share of 2030 demand (2% of lithium, 3% of nickel, 5% of
cobalt in the central case) — the EV fleet is too young for
end-of-life batteries to matter yet. **Sodium-ion** is the one
chemistry that cuts lithium too: at the IEA's ceiling of 10% of EV
batteries it takes 2030 lithium demand down to 241,590 t. And the
**regional split** shows the nickel is not where the batteries are:
China builds 49% of 2030 EV batteries but needs only 18% of the
nickel, while Europe builds 18% and needs 36%.

## The setup

- **History (IEA Global EV Outlook 2025/2026):** global electric car
  sales rose from 0.52 million in 2015 to **17.1 million in 2024**
  (over 20% of all car sales) and **exceeded 20 million in 2025**
  (25% of all car sales). EV battery demand passed **950 GWh in 2024**
  (+25% vs 2023), reached **1.2 TWh in 2025** (+almost 30%), and total
  energy-sector battery demand hit 1 TWh in 2024.
- **The 2030 anchor (IEA STEPS):** EV battery demand reaches **more
  than 3 TWh in 2030** (GEVO 2025; GEVO 2026 says "almost 3 TWh" —
  the anchor is kept at exactly 3,000 GWh, see `data/SOURCES.md`),
  up from about 1 TWh in 2024. This repo models that as exactly 3,000
  GWh — a floor, not a ceiling — reached at a constant 21.1%/yr from
  950 GWh in 2024.
- **The chemistry split:** LFP made up nearly half of the global EV
  battery market in 2024 (model base mix: LFP 48%, NMC 44%, NCA 8%),
  ~75% of China's domestic demand, under 10% in the US, and over 10%
  in the EU — and **over 55% globally in 2025** (IEA GEVO 2026). That
  already exceeds the base scenario's 2030 mix (55% LFP), so the base
  scenario is now conservative on LFP; the LFP-dominant scenario
  (65% by 2030) is closer to the observed trajectory. The scenario
  mixes are kept unchanged so the 2030 numbers stay comparable.

## Scenarios — same 3,000 GWh in 2030, different chemistry

| Scenario | LFP | NMC | NCA | LMFP | Na-ion | Story |
|---|---|---|---|---|---|---|
| **Base** | 55% | 37% | 8% | 0% | 0% | LFP keeps gaining slowly from 48% |
| **LFP-dominant** | 65% | 28% | 7% | 0% | 0% | Cost wins; LFP takes two-thirds of the market |
| **High-nickel NMC** | 40% | 52% | 8% | 0% | 0% | Range and premium win; NMC regains share outside China |
| **Sodium-ion + LMFP** | 48% | 32% | 5% | 10% | 5% | LMFP takes mid-range share from NMC; sodium-ion takes entry-level share from LFP |
| **Sodium-ion + LMFP (high)** | 42% | 30% | 5% | 13% | 10% | Sodium-ion at the IEA's <10% ceiling; the low-nickel, low-lithium edge case |

The mix interpolates linearly from the 2024 base mix to each 2030 mix.
Only the mix differs between scenarios, so every difference in the
results is a pure chemistry effect. The first three scenarios keep
LMFP and sodium-ion at zero, so their published 2030 metal numbers
are unchanged by this upgrade.

## Key findings

### 1. Nickel demand in 2030 spans half a million tonnes — chemistry decides

| Scenario | Nickel 2030 | vs 2024 (336 kt) | Cobalt 2030 |
|---|---:|---:|---:|
| LFP-dominant | **719,040 t** | 2.1x | 97,020 t |
| Base | **920,910 t** | 2.7x | 123,330 t |
| High-nickel NMC | **1,218,360 t** | 3.6x | 160,680 t |

The spread between the LFP and high-nickel worlds is **499,320 t of
nickel a year** — more than Indonesia produced as MHP in 2024.

### 2. For Indonesia, even the LFP world needs a lot of nickel

2030 EV-battery nickel demand is **31–53% of Indonesia's entire 2024
mined nickel output (2,310,000 t)**, and **2.5–4.2x Indonesia's 2024
MHP output (290,000 t Ni)** — the HPAL intermediate that feeds
batteries. In other words: even if LFP wins, Indonesia would have to
more than double its battery-route (HPAL/MHP) output to supply the
world's EV-battery nickel alone. If high-nickel NMC wins, it would
have to quadruple it. Indonesia's advantage is real, but it is an
advantage in *volume*, not a guarantee: the battery route is still a
minority of what Indonesia mines, and most of its nickel still goes to
stainless steel.

### 3. Lithium barely notices the chemistry war

Lithium demand in 2030 is **271,020–280,080 t of elemental lithium
(1.44–1.49 Mt LCE)** across all three scenarios — a range of only
about 3%. Every chemistry needs lithium, so the chemistry fight moves
nickel and cobalt, not lithium. (Lithium is reported here as elemental
Li; LCE = Li x 5.323. See `data/SOURCES.md` for the metal-vs-carbonate
labelling note.)

### 4. Cobalt follows nickel, but from a smaller base

Cobalt demand in 2030 is 97,020–160,680 t, vs 44,574 t implied in
2024. LFP uses no cobalt at all, so the LFP scenario cuts cobalt
demand by 40% relative to the high-nickel scenario.

### 5. The growth itself is the bigger story

EV battery demand grows 3.2x from 2024 to 2030 in every scenario.
Chemistry decides the *mix* of metals; the sheer growth decides the
*scale*. Even the most nickel-friendly scenario for Indonesia still
needs the battery market to triple first.

### 6. Recycling barely dents 2030 demand — the fleet is too young

Recycling is the most quoted reason the metal numbers might be too
high, and in 2030 it is not: in the central case, secondary supply
meets **2% of lithium, 3% of nickel and 5% of cobalt** demand in
2030. The reason is timing, not technology. The IEA finds that
manufacturing scrap still makes up two-thirds of available battery
recycling feedstock in 2030, and that end-of-life EV batteries only
take over as the largest source from 2035 — the cars being sold now
will not reach recyclers in volume until the 2030s. Lithium's
secondary share even *falls* by 0.5 percentage points from 2024 to
2030 in the IEA's analysis, because lithium demand grows faster than
recycling volumes.

| Metal | 2030 demand (base) | Secondary, central | Primary still needed | Secondary range |
|---|---:|---:|---:|---:|
| Lithium (elemental) | 274,680 t | 5,494 t (2%) | 269,186 t | 2,747–10,987 t |
| Nickel | 920,910 t | 27,627 t (3%) | 893,283 t | 18,418–46,046 t |
| Cobalt | 123,330 t | 6,167 t (5%) | 117,164 t | 3,700–9,866 t |

The 2030 shares above are **explicit repo assumptions, not IEA
figures** — the IEA publishes no 2030 secondary-supply share for
battery metals. They are bounded by the IEA's 2040 anchors
(lithium ~7%, nickel ~7%, cobalt ~12% of global demand in STEPS/APS)
and by the IEA's finding that recycling could meet 20–30% of
lithium, nickel and cobalt demand by 2050. In other words, recycling
is a 2040s story, not a 2030 one — and the 2030 numbers in this repo
are, to within a few percent, primary-demand numbers. Full
assumptions and sources: `data/recycling_assumptions.csv`,
`outputs/recycling_2030.csv`, `data/SOURCES.md` §5.

### 7. Sodium-ion and LMFP: the chemistries that cut lithium and nickel

Two chemistries sit outside the original LFP/NMC/NCA trio, and both
push metal demand down — in different ways.

- **Sodium-ion** uses no lithium at all. The IEA expects it to stay
  below 10% of EV batteries by 2030, with cell capacity at just over
  1% of lithium-ion capacity today and announced 2030 projects at
  about 7%; IRENA puts sodium-ion manufacturing capacity at 70 GWh
  in 2025 rising to nearly 400 GWh by 2030. Its cells reach up to
  175 Wh/kg against up to 205 for LFP and 265 for NMC (IEA 2026),
  and production costs could be ~30% below LFP (IEA 2024) — but at
  current lithium prices it struggles to compete with LFP.
- **LMFP** (lithium manganese iron phosphate, LiMn₀.₆Fe₀.₄PO₄) is
  LFP with manganese swapped in for some iron: 15–20% higher energy
  density than LFP at ~3.7 V instead of ~3.2 V, still zero nickel and
  zero cobalt. CATL's M3P LMFP cell is in production (192–205 Wh/kg)
  and BYD's second-generation Blade battery uses LMFP. Its metal
  cost is manganese, not nickel: ~366 g Mn per kWh by stoichiometry,
  against ~77 g Li per kWh.

| Scenario (2030) | Nickel | Lithium (elemental) | Cobalt | Manganese |
|---|---:|---:|---:|---:|
| Base | 920,910 t | 274,680 t | 123,330 t | 88,800 t |
| Sodium-ion + LMFP | **751,560 t** | **256,020 t** | **99,180 t** | 186,600 t |
| Sodium-ion + LMFP (high) | **711,900 t** | **241,590 t** | **94,200 t** | 214,740 t |

Three things stand out. First, the high sodium/LMFP case has the
**lowest nickel demand of any scenario** (711,900 t — below even
LFP-dominant's 719,040 t) and the lowest cobalt. Second, it is the
**only** scenario that moves lithium materially: 241,590 t, 12%
below base, because sodium-ion is the only chemistry here that
contains no lithium at all. Third, it trades nickel for manganese:
manganese demand more than doubles to 214,740 t. Sodium-ion is
modelled on the nickel-free archetype (Prussian-blue/polyanionic
cathode, hard-carbon anode — no graphite either); layered-oxide
sodium-ion variants do contain nickel, so this is the low-nickel
edge of the sodium-ion range. The LMFP share (10–13%) is a repo
assumption — no published LMFP share forecast was found — and the
10% sodium-ion share is the IEA's ceiling, used as the upper bound.

### 8. Where the batteries are is not where the nickel is

The global mix hides a sharp regional split. China builds most of
the world's EV batteries, but its batteries are mostly LFP; Europe
and the US build fewer batteries, but theirs are mostly nickel
chemistries. The regional lens below applies each region's own 2030
chemistry mix (repo assumptions calibrated to IEA observations:
China LFP ~75% of domestic demand in 2024; US LFP below 10%;
EU LFP over 10%) to its share of the 3,000 GWh STEPS total
(China just under 50%, US under 10%, EU growing — IEA GEVO 2025).

| Region | EV batteries 2030 | Share | 2030 mix (LFP / NMC / NCA / LMFP / Na-ion) | Nickel 2030 | Lithium 2030 |
|---|---:|---:|---|---:|---:|
| China | **1,470 GWh** | 49% | 70 / 12 / 0 / 11 / 7 | 116,600 t | 118,232 t |
| Europe | 540 GWh | 18% | 25 / 58 / 7 / 7 / 3 | 236,509 t | 48,994 t |
| United States | 270 GWh | 9% | 10 / 72 / 10 / 5 / 3 | 149,558 t | 25,113 t |
| Rest of world | 720 GWh | 24% | 55 / 30 / 3 / 7 / 5 | 159,624 t | 61,265 t |

China builds 49% of 2030 EV batteries but needs only **18% of the
nickel** in this lens; Europe builds 18% of the batteries and needs
**36% of the nickel** — more than twice China's nickel on a third
of the gigawatt-hours. The US, at 9% of batteries, needs 23% of the
nickel. The regional lens implies a global 2030 mix of
LFP 52.9 / NMC 30.0 / NCA 2.9 / LMFP 8.8 / Na-ion 5.4 and global
nickel demand of **662,292 t** — below the global base scenario's
920,910 t, because the regional mixes already embed LMFP/sodium-ion
uptake and a lower NMC share. Treat the two lenses as a
cross-check, not a revision: the regional mixes are assumptions,
and the global scenarios remain the headline. Full tables:
`data/regional_shares.csv`, `data/regional_mix_2030.csv`,
`outputs/regional_2030.csv`, `data/SOURCES.md` §7.

## How to run

```bash
pip install -r requirements.txt
python -m src.build_data     # rebuild data/ from the transcribed tables
python -m src.forecast       # build the scenarios -> outputs/
streamlit run app/app.py     # dashboard: pick a scenario, see the metals
```

## Method and limitations — read before quoting the numbers

- **This is a scenario model, not a statistical forecast.** Total
  demand is anchored on the IEA STEPS endpoints (950 GWh in 2024,
  >3 TWh in 2030); there is no fitted time-series model, because the
  IEA scenario *is* the forecast. The 21.1%/yr path between the
  anchors is a smooth interpolation, not a prediction of any single
  year's growth.
- **Metal intensities are active-material minima** from cathode
  stoichiometry (ICCT / Argonne GREET family): NMC811 ~661 g Ni,
  ~83 g Co, ~98 g Li per kWh; LFP ~86 g Li per kWh, no Ni/Co; NCA
  ~780 g Ni, ~130 g Co per kWh. Real cells hold somewhat more, so
  implied metal demand is a LOWER BOUND — but the bound is the same
  for every scenario, so the scenario *differences* are robust.
- **The 2024 chemistry mix (LFP 48 / NMC 44 / NCA 8) is a model base
  mix**, calibrated to the IEA observation that LFP made up nearly
  half of the market. The NMC/NCA split is an assumption.
- **No recycling, no sodium-ion, no LMFP — now added, with limits.**
  Recycling (§6 above), sodium-ion/LMFP (§7) and the regional split
  (§8) are now in the model, but each carries its own caveat: the
  2030 recycling shares are repo assumptions bounded by IEA 2040
  anchors (no IEA 2030 share exists); the LMFP share is a repo
  assumption (no published forecast found); the regional mixes are
  repo assumptions calibrated to IEA observations. The numbers in
  §§1–5 are an upper bound on *primary* demand growth only to within
  the few percent recycling covers in 2030.
- **Sodium-ion is modelled nickel-free.** Layered-oxide sodium-ion
  variants contain nickel; the zero-nickel figure is the
  Prussian-blue/polyanionic archetype, i.e. the low-nickel edge.
- **Indonesia's MHP is not all battery-grade, and not all of it stays
  in batteries.** The comparison is about scale, not a supply contract.
- **2025 check against reported data:** IEA Global EV Outlook 2026
  reported 2025 EV battery deployment of 1.2 TWh, against this
  model's 2025 value of 1,151 GWh — the model runs **4.1% below**
  the reported figure. The model was built from GEVO 2025 anchors
  only; the 2026 figure was not an input, and the anchor was not
  re-fitted to close the gap (see `data/SOURCES.md` vintage log).
  LFP's 2025 share (over 55%) already exceeds the base scenario's
  2030 mix — see "The setup" above.

## Data

| File | Contents |
|---|---|
| `data/ev_sales.csv` | Global electric car sales (BEV + PHEV) 2015–2025, IEA (2025 BEV/PHEV split not published — blank) |
| `data/battery_demand.csv` | EV battery demand, anchor years 2020/2023/2024/2025, IEA (2025: 1,200 GWh reported) |
| `data/steps_anchors.csv` | STEPS endpoints: 950 GWh (2024), 3,000 GWh (2030) |
| `data/chemistry_shares.csv` | 2024 base mix (model assumption, calibrated to IEA) |
| `data/lfp_share_history.csv` | LFP share 2020/2022/2024/2025 (approximate, IEA; 2025 over 55%) |
| `data/metal_intensity.csv` | Metal per kWh by chemistry (kg/kWh), incl. LMFP and sodium-ion |
| `data/scenarios_2030.csv` | The five 2030 chemistry mixes (three original + two sodium-ion/LMFP) |
| `data/recycling_assumptions.csv` | 2030 secondary-supply shares (repo assumptions bounded by IEA 2040 anchors) |
| `data/regional_shares.csv` | Regional share of global EV battery demand, 2024 and 2030 |
| `data/regional_mix_2030.csv` | Regional chemistry mix in 2030 (repo assumptions, IEA-calibrated) |
| `../data/indonesia_nickel_production.csv` | Indonesia mined Ni and MHP Ni (canonical, shared by all chapters; used for the 2030-vs-2024 comparison) |
| `outputs/scenario_forecast.csv` | GWh by chemistry, 2024–2030, per scenario |
| `outputs/metal_demand.csv` | Implied metal demand (tonnes), per year/scenario/metal |
| `outputs/metal_demand_2030.csv` | 2030 metal demand by scenario |
| `outputs/summary.csv` | Headline numbers, incl. Indonesia comparisons and primary demand after central-case recycling |
| `outputs/recycling_2030.csv` | Secondary vs primary metal demand in 2030, per scenario/metal (central/low/high) |
| `outputs/regional_2030.csv` | EV battery demand and metal demand by region in 2030, with implied global cross-check |

Full citations, URLs and access dates: [`data/SOURCES.md`](data/SOURCES.md).
