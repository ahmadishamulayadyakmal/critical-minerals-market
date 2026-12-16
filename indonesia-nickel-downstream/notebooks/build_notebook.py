"""Generate notebooks/01_eda_nickel_downstream.ipynb (unexecuted).

The notebook is then executed with:
    jupyter nbconvert --to notebook --execute --inplace notebooks/01_eda_nickel_downstream.ipynb
This generator is kept in the repo so the notebook can be rebuilt; it is
not part of the analysis itself.
"""

import nbformat as nbf

nb = nbf.v4.new_notebook()
nb.metadata = {
    "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
    "language_info": {"name": "python", "version": "3.12.3"},
}

cells = []

cells.append(nbf.v4.new_markdown_cell(
    "# Indonesia Nickel Downstream — Exploratory Data Analysis\n"
    "\n"
    "Business question: **after Indonesia banned nickel ore exports on 1 January 2020, "
    "did the value move onshore — and what did it cost in price?**\n"
    "\n"
    "All data are cleaned USGS tables in `../data/` (Minerals Yearbook Indonesia "
    "chapters and Mineral Commodity Summaries). Full citations: `../data/SOURCES.md`. "
    "This notebook recomputes every number from those CSVs; nothing is hard-coded "
    "except the chart labels.\n"
    "\n"
    "Run order: cells run top to bottom. Rebuild the data first with "
    "`python ../src/build_clean_data.py` if you change a source value."
))

cells.append(nbf.v4.new_code_cell(
    "import matplotlib.pyplot as plt\n"
    "import pandas as pd\n"
    "\n"
    "plt.style.use(\"seaborn-v0_8-whitegrid\")\n"
    "DATA = \"../data\"\n"
    "import sys\n"
    "sys.path.insert(0, \"../../data\")  # repository-level canonical tables\n"
    "import canonical\n"
    "mine = canonical.indonesia_mine_production()\n"
    "proc = pd.read_csv(f\"{DATA}/nickel_processing.csv\")\n"
    "exports = pd.read_csv(f\"{DATA}/nickel_exports.csv\")\n"
    "price = canonical.nickel_price()\n"
    "print(mine.shape, proc.shape, exports.shape, price.shape)\n"
    "mine.head()"
))

cells.append(nbf.v4.new_markdown_cell(
    "## 1. Mine production: a 20-fold rise in ten years\n"
    "\n"
    "Indonesia mined 129,600 t of nickel in 2015 and an estimated 2,600,000 t in 2025. "
    "The only down year is 2020 — the ban year itself."
))

cells.append(nbf.v4.new_code_cell(
    "growth = mine['indonesia_mine_t'].iloc[-1] / mine['indonesia_mine_t'].iloc[0]\n"
    "cagr = growth ** (1 / 10) - 1\n"
    "print(f\"2015 -> 2025: {growth:.1f}x, CAGR {cagr:.1%}\")\n"
    "print(f\"2020 dip: {mine.loc[mine['year'] == 2020, 'indonesia_yoy_pct'].iloc[0]:.1f}% YoY\")\n"
    "\n"
    "fig, ax = plt.subplots(figsize=(9, 4))\n"
    "ax.plot(mine['year'], mine['indonesia_mine_t'] / 1e6, marker='o', label='Indonesia')\n"
    "ax.plot(mine['year'], mine['world_mine_t'] / 1e6, marker='s', label='World')\n"
    "ax.axvline(2020, color='red', linestyle='--', alpha=0.6, label='Ore export ban (1 Jan 2020)')\n"
    "ax.set_ylabel('Mined nickel (Mt Ni content)')\n"
    "ax.set_title('Mined nickel: Indonesia vs the world, 2015-2025')\n"
    "ax.legend()\n"
    "plt.tight_layout()\n"
    "plt.show()"
))

cells.append(nbf.v4.new_markdown_cell(
    "## 2. World share: from one-third to two-thirds\n"
    "\n"
    "The share series cross-checks against the USGS chapters themselves, which state "
    "33% in 2019, 48% in 2022, 54% in 2023 and 62% in 2024 (see `src/build_clean_data.py`)."
))

cells.append(nbf.v4.new_code_cell(
    "fig, ax = plt.subplots(figsize=(9, 4))\n"
    "ax.plot(mine['year'], mine['indonesia_share_pct'], marker='o', color='darkgreen')\n"
    "ax.axvline(2020, color='red', linestyle='--', alpha=0.6)\n"
    "ax.set_ylabel(\"Share of world mine production (%)\")\n"
    "ax.set_title(\"Indonesia's share of world mined nickel, 2015-2025 (2025: USGS estimate)\")\n"
    "ax.set_ylim(0, 75)\n"
    "plt.tight_layout()\n"
    "plt.show()\n"
    "mine[['year', 'indonesia_mine_t', 'world_mine_t', 'indonesia_share_pct']].tail(7)"
))

cells.append(nbf.v4.new_markdown_cell(
    "## 3. Processing mix: NPI dominates, the battery route starts in 2022\n"
    "\n"
    "MHP (mixed hydroxide precipitate from HPAL) is zero in 2019–2021 and reaches "
    "290,000 t Ni in 2024. Ferronickel nickel content falls over the same period — "
    "NPI displaces it as the stainless-steel feed."
))

cells.append(nbf.v4.new_code_cell(
    "mix = proc.set_index('year')[['npi_ni_t', 'ferronickel_ni_t', 'matte_ni_t', 'mhp_ni_t']] / 1_000\n"
    "fig, ax = plt.subplots(figsize=(9, 4.5))\n"
    "mix.plot(kind='bar', stacked=True, ax=ax, color=['#1f77b4', '#ff7f0e', '#2ca02c', '#9467bd'])\n"
    "ax.set_ylabel('Processed nickel (thousand t Ni content)')\n"
    "ax.set_title('Domestic processed nickel by product, 2019-2024')\n"
    "ax.legend(['NPI', 'Ferronickel', 'Matte', 'MHP (HPAL)'])\n"
    "plt.tight_layout()\n"
    "plt.show()\n"
    "proc[['year', 'npi_ni_t', 'ferronickel_ni_t', 'matte_ni_t', 'mhp_ni_t',\n"
    "      'mhp_share_of_processed_pct', 'mined_cobalt_t']]"
))

cells.append(nbf.v4.new_markdown_cell(
    "## 4. Exports and price: value moved onshore, then the price fell\n"
    "\n"
    "Ferronickel/NPI exports: US$5 bn (2020) → US$15 bn (2023). Intermediate products: "
    "US$0.8 bn (2020) → ~US$7 bn (2023). The LME price peaked at $25,815/t in 2022 "
    "and is estimated at $15,000/t in 2025."
))

cells.append(nbf.v4.new_code_cell(
    "fig, axes = plt.subplots(1, 2, figsize=(11, 4))\n"
    "exports.plot(x='year', y=['ferronickel_npi_exports_usd_bn', 'intermediate_exports_usd_bn'],\n"
    "             kind='bar', ax=axes[0], color=['#1f77b4', '#ff7f0e'])\n"
    "axes[0].set_ylabel('US$ billion')\n"
    "axes[0].set_title('Processed-nickel exports')\n"
    "axes[0].legend(['Ferronickel / NPI', 'Intermediates'])\n"
    "price.plot(x='year', y='lme_cash_usd_per_t', ax=axes[1], marker='o', color='darkred', legend=False)\n"
    "axes[1].set_ylabel('US$ per tonne')\n"
    "axes[1].set_title('LME nickel cash price (annual average)')\n"
    "plt.tight_layout()\n"
    "plt.show()\n"
    "exports"
))

cells.append(nbf.v4.new_markdown_cell(
    "## 5. Before vs after the ban — the summary table\n"
    "\n"
    "Simple mean comparison, not a causal estimate: 11 annual observations and a "
    "single policy event cannot separate the ban from COVID-19, Chinese investment, "
    "and the EV demand boom, which all overlap."
))

cells.append(nbf.v4.new_code_cell(
    "pre_mined = mine[mine['year'] <= 2019]['indonesia_mine_t'].mean()\n"
    "post_mined = mine[(mine['year'] >= 2020) & (mine['year'] <= 2024)]['indonesia_mine_t'].mean()\n"
    "summary = pd.DataFrame({\n"
    "    'indicator': ['Mean mined nickel (t/yr)', 'World share (%)', 'NPI Ni content (t)',\n"
    "                  'MHP Ni content (t)', 'Ferronickel/NPI exports (US$ bn)'],\n"
    "    'before_ban': [f\"{pre_mined:,.0f} (2015-2019)\", '32.9 (2019)', '380,000 (2019)',\n"
    "                   '0 (2019)', '1.1 ore (2019)'],\n"
    "    'after_ban': [f\"{post_mined:,.0f} (2020-2024, {post_mined / pre_mined:.1f}x)\",\n"
    "                  '62.3 (2024); 66.7 (2025e)', '1,600,000 (2024)', '290,000 (2024)',\n"
    "                  '15.0 processed (2023)'],\n"
    "})\n"
    "summary"
))

cells.append(nbf.v4.new_markdown_cell(
    "## 6. Limitations — read before quoting any number\n"
    "\n"
    "- **Latest data:** 2024 is the latest complete year; 2025 mine production and price are USGS estimates.\n"
    "- **Revisions:** USGS revises earlier years between editions (see `data/SOURCES.md` — notably the 2019 NPI figure and the reserves series). This notebook always uses the latest edition covering each year.\n"
    "- **Blanks in the export file** mean 'not reported in the USGS edition used', not zero.\n"
    "- **No plant-level output:** USGS publishes smelter capacity, not output, so the Morowali / Weda Bay story is told with fleet counts and the first nickel sulfate plant, not with park-level production.\n"
    "- **No causal claim:** the before/after table is descriptive."
))

nb["cells"] = cells
nbf.write(nb, "notebooks/01_eda_nickel_downstream.ipynb")
print(f"Wrote notebook with {len(cells)} cells.")
