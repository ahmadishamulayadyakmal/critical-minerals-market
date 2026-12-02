# EV Battery Demand Forecast by Chemistry — What LFP vs NMC Means for Nickel

Can the chemistry of the batteries in electric cars change how much
nickel the world needs — and what does that mean for Indonesia, the
country that mines most of it?

Short answer: yes, a lot. By 2030, EV batteries will need between
**719,000 and 1,218,000 tonnes of nickel a year**, and the only thing
that moves the number across that half-a-million-tonne range is which
chemistry wins. Lithium demand barely moves at all — every chemistry
needs lithium. The question is not whether EVs need metals, but
*which* metals, and that is decided by the cathode.

## The setup

- **History (IEA Global EV Outlook 2025):** global electric car sales
  rose from 0.52 million in 2015 to **17.1 million in 2024** (over 20%
  of all car sales). EV battery demand passed **950 GWh in 2024**
  (+25% vs 2023), and total energy-sector battery demand hit 1 TWh.
- **The 2030 anchor (IEA STEPS):** EV battery demand reaches **more
  than 3 TWh in 2030**, up from about 1 TWh in 2024. This repo models
  that as exactly 3,000 GWh — a floor, not a ceiling — reached at a
  constant 21.1%/yr from 950 GWh in 2024.
- **The chemistry split in 2024:** LFP made up nearly half of the
  global EV battery market (model base mix: LFP 48%, NMC 44%, NCA 8%),
  ~75% of China's domestic demand, under 10% in the US, and over 10%
  in the EU. LFP is almost 30% cheaper per kWh than NMC, but its packs
  are about one-fifth less energy-dense by mass.

## Scenarios — same 3,000 GWh in 2030, different chemistry

| Scenario | LFP | NMC | NCA | Story |
|---|---|---|---|---|
| **Base** | 55% | 37% | 8% | LFP keeps gaining slowly from 48% |
| **LFP-dominant** | 65% | 28% | 7% | Cost wins; LFP takes two-thirds of the market |
| **High-nickel NMC** | 40% | 52% | 8% | Range and premium win; NMC regains share outside China |

The mix interpolates linearly from the 2024 base mix to each 2030 mix.
Only the mix differs between scenarios, so every difference in the
results is a pure chemistry effect.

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
- **No recycling, no sodium-ion, no LMFP.** Recycling will take about
  a decade to dent primary demand (IEA), and sodium-ion is not yet
  material in EVs; both would lower primary metal demand, so the
  numbers here are an upper bound on *primary* demand growth.
- **Indonesia's MHP is not all battery-grade, and not all of it stays
  in batteries.** The comparison is about scale, not a supply contract.
- **Post-publication check:** IEA Global EV Outlook 2026 later
  reported 2025 EV battery deployment of 1.2 TWh, close to this
  model's 2025 value of 1,151 GWh (within ~4%). The model was built
  from GEVO 2025 anchors only; the 2026 figure was not an input.

## Data

| File | Contents |
|---|---|
| `data/ev_sales.csv` | Global electric car sales (BEV + PHEV) 2015–2024, IEA |
| `data/battery_demand.csv` | EV battery demand, anchor years 2020/2023/2024, IEA |
| `data/steps_anchors.csv` | STEPS endpoints: 950 GWh (2024), 3,000 GWh (2030) |
| `data/chemistry_shares.csv` | 2024 base mix (model assumption, calibrated to IEA) |
| `data/lfp_share_history.csv` | LFP share 2020/2022/2024 (approximate, IEA) |
| `data/metal_intensity.csv` | Metal per kWh by chemistry (kg/kWh) |
| `data/scenarios_2030.csv` | The three 2030 chemistry mixes |
| `data/indonesia_context.csv` | Indonesia mined Ni, MHP Ni, refined share, HPAL capacity |
| `outputs/scenario_forecast.csv` | GWh by chemistry, 2024–2030, per scenario |
| `outputs/metal_demand.csv` | Implied metal demand (tonnes), per year/scenario/metal |
| `outputs/metal_demand_2030.csv` | 2030 metal demand by scenario |
| `outputs/summary.csv` | Headline numbers, incl. Indonesia comparisons |

Full citations, URLs and access dates: [`data/SOURCES.md`](data/SOURCES.md).
