"""Generate notebooks/01_market_monitor.ipynb (nbformat JSON) so the
notebook can be regenerated and re-executed from scratch.
Run: python notebooks/build_notebook.py && jupyter nbconvert --to notebook
     --execute notebooks/01_market_monitor.ipynb --output 01_market_monitor.ipynb
     --allow-errors=False --ExecutePreprocessor.timeout=300
"""

import json

CELLS = [
    ("markdown", "# Global Battery Metals Market Monitor — 2025\n\n**Question:** for the five metals that power lithium-ion batteries — "
     "nickel, lithium, cobalt, natural graphite and manganese — who mines them, who refines them, "
     "how much is left in the ground, what happened to prices, and where is supply risk concentrated?\n\n"
     "All data: USGS Mineral Commodity Summaries 2026 (mining, reserves, annual prices), "
     "IMF Primary Commodity Price System (monthly nickel and lithium-metal prices), "
     "IEA Global Critical Minerals Outlook 2026 (refining shares) and Global EV Outlook 2026 (demand). "
     "Full citations in `data/SOURCES.md`."),
    ("markdown", "## 0. Setup"),
    ("code", "import pandas as pd\nimport numpy as np\nimport matplotlib.pyplot as plt\nfrom pathlib import Path\n\npd.set_option('display.max_columns', None)\n# Works whether the notebook is run from the repo root or from notebooks/\nDATA = Path('data') if Path('data').exists() else Path('../data')\nimport sys; sys.path.insert(0, str(Path('../../data') if Path('../../data/canonical.py').exists() else Path('../data')))\nimport canonical\nplt.rcParams['figure.figsize'] = (10, 5)"),
    ("markdown", "## 1. Load the cleaned tables"),
    ("code", "prod = canonical.mine_production(2025)\nprod['share_pct'] = prod['mine_production_t'] / prod['world_total_t'] * 100\nres = pd.read_csv(f'{DATA}/reserves_2025.csv')\nrisk = pd.read_csv(f'{DATA}/risk_index_2025.csv')\nmonthly = canonical.prices_monthly()\nannual = canonical.annual_prices()\nrefining = canonical.refining_shares(2025)\nprint('production rows:', len(prod), '| reserves rows:', len(res))\nprint('monthly price rows:', len(monthly), '| annual price rows:', len(annual))\nprint('metals:', sorted(prod['metal'].unique()))"),
    ("markdown", "## 2. Who mines what? (2025)\n\nTop producer and world total per metal. The headline is concentration: "
     "four of the five metals have a single country mining more than a third of world output."),
    ("code", "top = prod.sort_values(['metal', 'share_pct'], ascending=[True, False]).groupby('metal').head(1)\nprint(top[['metal', 'country', 'mine_production_t', 'world_total_t', 'share_pct']].to_string(index=False))\n\nfig, axes = plt.subplots(1, 5, figsize=(15, 4), sharey=False)\nfor ax, (metal, g) in zip(axes, prod.groupby('metal')):\n    g = g.sort_values('share_pct', ascending=True)\n    ax.barh(g['country'], g['share_pct'])\n    ax.set_title(metal)\n    ax.set_xlabel('share of world mine production, %')\nplt.tight_layout()\nplt.show()"),
    ("markdown", "## 3. Reserves vs production — how long does the ground last?\n\nReserve life = world reserves / 2025 production. A snapshot, not a forecast: "
     "reserves are revised as deposits are proven. Note the mismatch: the country that mines the most "
     "is often not the country holding the most reserves (manganese: South Africa mines 38% but "
     "Australia holds the largest reserves; lithium: Australia mines the most, Chile holds the most)."),
    ("code", "world_prod = prod.groupby('metal')['world_total_t'].first()\nworld_res = res.groupby('metal')['world_total_t'].first()\nlife = (world_res / world_prod).round(1)\nprint(pd.DataFrame({'world_production_t_2025': world_prod, 'world_reserves_t': world_res, 'reserve_life_years': life}))\n\nfig, ax = plt.subplots(figsize=(10, 5))\nlife.sort_values().plot.barh(ax=ax)\nax.set_xlabel('years of reserves at 2025 production rate')\nax.set_title('Reserve life by metal (USGS MCS 2026)')\nplt.tight_layout()\nplt.show()"),
    ("markdown", "## 4. Prices — boom, bust, and two different lithiums\n\nMonthly IMF prices (nickel LME benchmark; lithium **metal** 99% — not carbonate) "
     "and USGS annual benchmarks (lithium **carbonate**, cobalt LME, graphite flake). "
     "The lithium metal series peaked near USD 490,000/t in April 2022 and fell 84% from that peak; "
     "the carbonate series tells the same story at a different level (USD 63,700/t in 2022 → USD 9,000/t in 2025 est.)."),
    ("code", "for metal, g in monthly.groupby('commodity'):\n    g = g.sort_values('date')\n    peak = g.loc[g['price'].idxmax()]\n    print(f\"{metal}: Jan 2015 {g['price'].iloc[0]:,.0f} | peak {peak['price']:,.0f} ({peak['date'].date()}) | \"\n          f\"2025 avg {g[g['date'].dt.year == 2025]['price'].mean():,.0f} | {g['date'].iloc[-1].strftime('%b %Y')} {g['price'].iloc[-1]:,.0f} {g['unit'].iloc[0]}\")\n\nfig, axes = plt.subplots(1, 2, figsize=(14, 4))\nfor ax, (metal, g) in zip(axes, monthly.groupby('commodity')):\n    ax.plot(g['date'], g['price'])\n    ax.set_title(metal.replace('_', ' '))\n    ax.set_ylabel('USD per metric tonne')\nplt.tight_layout()\nplt.show()\n\nprint(annual.pivot_table(index='year', columns='metal', values='price_usd_per_t'))"),
    ("markdown", "## 5. Supply-risk index\n\nHHI = sum of squared percentage shares (US DOJ bands: <1,500 unconcentrated, "
     "1,500–2,500 moderate, >2,500 highly concentrated). Composite score (0–100) = "
     "0.45 × mining HHI/100 + 0.35 × refining HHI/100 + 0.20 × reserve HHI/100. "
     "Refining HHI is a lower bound (only top-country shares published by the IEA); "
     "manganese now has a published refining share (IEA GCMO 2026: China ~95% of manganese sulphate refining), so it uses the full weights like the other metals; the 2024 vintage reweighted it."),
    ("code", "print(risk[['metal', 'mining_hhi', 'refining_hhi_lower_bound', 'reserve_hhi', 'risk_score_0_100', 'risk_band']].to_string(index=False))\n\nfig, ax = plt.subplots(figsize=(10, 5))\norder = risk.sort_values('risk_score_0_100')\ncolors = {'Critical': '#b30000', 'High': '#e67e00', 'Moderate': '#e6b800', 'Low': '#2e8b57'}\nax.barh(order['metal'], order['risk_score_0_100'], color=[colors[b] for b in order['risk_band']])\nfor i, (_, r) in enumerate(order.iterrows()):\n    ax.text(r['risk_score_0_100'] + 1, i, f\"{r['risk_score_0_100']:.1f} ({r['risk_band']})\", va='center')\nax.set_xlim(0, 75)\nax.set_xlabel('composite supply-risk score (0-100)')\nax.set_title('Supply-risk score by metal, 2025')\nplt.tight_layout()\nplt.show()"),
    ("markdown", "## 6. Verification — every headline number recomputed\n\nThese assertions must all pass. They re-derive the README numbers from the CSVs, "
     "so a transcription error fails here instead of in the README."),
    ("code", "def share(metal, country, table='prod'):\n    df = prod if table == 'prod' else res\n    col = 'mine_production_t' if table == 'prod' else 'reserves_t'\n    g = df[(df['metal'] == metal) & (df['country'] == country)]\n    return g[col].iloc[0] / g['world_total_t'].iloc[0] * 100\n\nassert abs(share('cobalt', 'Congo (Kinshasa)') - 74.2) < 0.1\nassert abs(share('nickel', 'Indonesia') - 66.7) < 0.1\nassert abs(share('graphite', 'China') - 77.8) < 0.1\n# Graphite table share (77.8%) vs USGS text (~82%) is a disclosed gap — see data/SOURCES.md.\nassert abs(share('manganese', 'South Africa') - 38.0) < 0.1\nassert abs(share('lithium', 'Chile', 'res') - 24.9) < 0.1\nassert abs(share('nickel', 'Indonesia', 'res') - 44.3) < 0.1\nassert refining[(refining['metal'] == 'manganese') & (refining['country'] == 'China')]['share_pct'].iloc[0] == 95\nassert risk.set_index('metal').loc['graphite', 'risk_band'] == 'Critical'\nassert risk.set_index('metal').loc['cobalt', 'risk_band'] == 'High'\nassert risk.set_index('metal').loc['manganese', 'risk_band'] == 'High'\nni = monthly[monthly['commodity'] == 'nickel']\nassert abs(ni[ni['date'] == '2026-10-01']['price'].iloc[0] - 15436.32) < 0.01\nli = monthly[monthly['commodity'] == 'lithium_metal']\nassert abs(li[li['date'] == '2026-10-01']['price'].iloc[0] - 132770.60) < 0.01\nprint('All verification assertions passed.')"),
    ("markdown", "## 7. What this does not show\n\n- Monthly prices exist only for nickel and lithium metal (IMF PCPS); "
     "cobalt, graphite and manganese have annual USGS benchmarks only; manganese's annual price is in USD per metric ton unit (1% Mn), with no USD-per-tonne equivalent.\n"
     "- Refining shares are IEA top-country estimates, not a full country breakdown — refining HHI is a lower bound.\n"
     "- The risk score measures concentration only. It does not score political stability, trade policy, "
     "or substitutability (cobalt-free LFP batteries, synthetic graphite, nickel substitutes — all documented "
     "by USGS as real but partial mitigations).\n"
     "- Mine production is measured whatever the end use; only part of nickel and manganese output goes to batteries."),
]


def main():
    nb = {
        "cells": [
            {
                "cell_type": kind,
                "metadata": {},
                "source": [line + "\n" for line in text.split("\n")],
                **(
                    {"outputs": [], "execution_count": None}
                    if kind == "code"
                    else {}
                ),
            }
            for kind, text in CELLS
        ],
        "metadata": {
            "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
            "language_info": {"name": "python", "version": "3.12.3"},
        },
        "nbformat": 4,
        "nbformat_minor": 5,
    }
    with open("notebooks/01_market_monitor.ipynb", "w") as f:
        json.dump(nb, f, indent=1)
    print("wrote notebooks/01_market_monitor.ipynb")


if __name__ == "__main__":
    main()
