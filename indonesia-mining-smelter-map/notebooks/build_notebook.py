"""Build notebooks/01_mining_smelter_map.ipynb from code cells.

Run from the repository root:  python notebooks/build_notebook.py
Then execute it:  jupyter nbconvert --to notebook --execute
    notebooks/01_mining_smelter_map.ipynb --output 01_mining_smelter_map.ipynb
    --allow-errors --ExecutePreprocessor.timeout=300
"""

import nbformat as nbf
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

CELLS = [
    ("md", "# Indonesia Nickel Mining & Smelter Map\n\n"
           "Where Indonesia's nickel is mined and processed — Central Sulawesi, "
           "Southeast Sulawesi, and North Maluku.\n\n"
           "Data: USGS Minerals Yearbook 2024, Indonesia chapter (Table 1 production, "
           "Table 2 facilities) plus post-2024 HPAL reporting. Map points are "
           "district-town, village, or island-centroid geocodes from OpenStreetMap "
           "Nominatim — not plant-gate coordinates. See `data/SOURCES.md`."),
    ("code", "from pathlib import Path\n\n"
             "import pandas as pd\n\n"
             "ROOT = Path.cwd()\n"
             "DATA = ROOT / 'data' if (ROOT / 'data').exists() else ROOT.parent / 'data'\n"
             "smelters = pd.read_csv(DATA / 'smelters.csv')\n"
             "mines = pd.read_csv(DATA / 'mines.csv')\n"
             "parks = pd.read_csv(DATA / 'parks.csv')\n"
             "ports = pd.read_csv(DATA / 'ports.csv')\n"
             "production = pd.read_csv(DATA / 'production_2019_2024.csv')\n"
             "fleet = pd.read_csv(DATA / 'fleet_summary.csv')\n"
             "province = pd.read_csv(DATA / 'province_summary.csv')\n"
             "distances = pd.read_csv(DATA / 'distances.csv')\n"
             "print(f'{len(smelters)} facilities, {len(mines)} mines, '\n"
             "      f'{len(parks)} parks, {len(ports)} ports')"),
    ("md", "## 1. The fleet is overwhelmingly pyrometallurgical\n\n"
           "USGS counts 44 Class II smelters against 3 HPAL plants in 2023."),
    ("code", "fleet"),
    ("md", "## 2. Three hubs carry the industry\n\n"
           "Central Sulawesi has the most facilities; Southeast Sulawesi has no "
           "HPAL plant at all."),
    ("code", "province"),
    ("code", "import matplotlib.pyplot as plt\n\n"
             "ax = province.set_index('province')[['n_rkef', 'n_hpal', 'n_matte']].plot.bar(\n"
             "    stacked=True, figsize=(8, 4), color=['#d62728', '#2ca02c', '#ff7f0e'])\n"
             "ax.set_ylabel('Facilities mapped')\n"
             "ax.set_title('Mapped facilities by province and route')\n"
             "plt.tight_layout()\n"
             "plt.show()"),
    ("md", "## 3. Production: NPI is the volume, MHP is the fast grower"),
    ("code", "production.set_index('product')[['2019', '2020', '2021', '2022', '2023', '2024']]"),
    ("code", "prod = production.set_index('product')[['2019', '2020', '2021', '2022', '2023', '2024']].T\n"
             "prod[['Nickel pig iron', 'Mixed hydroxide precipitate', 'Ferronickel']].plot(\n"
             "    figsize=(8, 4), marker='o')\n"
             "plt.ylabel('Tonnes of nickel content')\n"
             "plt.title('National nickel production by product, 2019-2024 (USGS)')\n"
             "plt.tight_layout()\n"
             "plt.show()"),
    ("md", "## 4. HPAL capacity: 2024 vintage vs with post-2024 additions\n\n"
           "The four plants in the USGS 2024 vintage sum to 330,000 t/yr of nickel "
           "in MHP (Obi 100,000; Huafei 120,000; Huayue 60,000; QMB 50,000). "
           "The published post-2024 addition (ESG 60,000) takes the mapped total "
           "to 390,000 t/yr — a floor, because two operating HPAL plants have "
           "no published capacity."),
    ("code", "hpal = smelters[smelters['route'] == 'HPAL']\n"
             "hpal[['facility', 'site', 'province', 'capacity_t_ni_per_year',\n"
             "      'capacity_t_co_per_year', 'status']].sort_values(\n"
             "          'capacity_t_ni_per_year', ascending=False)"),
    ("code", "print('HPAL Ni capacity, 2023 plants:',\n"
             "      int(hpal[hpal['status'] == 'operating_2023']\n"
             "          ['capacity_t_ni_per_year'].sum()), 't/yr')\n"
             "print('HPAL Ni capacity, 2024 vintage (2023 + Huafei):',\n"
             "      int(hpal[hpal['status'].isin(['operating_2023', 'operating_2024'])]\n"
             "          ['capacity_t_ni_per_year'].sum()), 't/yr')\n"
             "print('HPAL Ni capacity, all mapped with published capacity:',\n"
             "      int(hpal['capacity_t_ni_per_year'].sum()), 't/yr')\n"
             "print('Class II gross capacity mapped:',\n"
             "      int(smelters['capacity_kt_gross_per_year'].sum()), 'kt/yr')"),
    ("md", "## 5. The map\n\n"
           "Smelters coloured by route (red RKEF, green HPAL, orange matte), "
           "mines in blue, parks in purple, ports as anchors."),
    ("code", "import folium\n\n"
             "colours = {'RKEF': 'red', 'HPAL': 'green', 'matte': 'orange'}\n"
             "m = folium.Map(location=[-1.5, 122.0], zoom_start=6,\n"
             "               tiles='CartoDB positron')\n"
             "for _, r in ports.iterrows():\n"
             "    folium.Marker([r['latitude'], r['longitude']], popup=r['port'],\n"
             "                  icon=folium.Icon(color='cadetblue', icon='anchor',\n"
             "                                   prefix='fa')).add_to(m)\n"
             "for _, r in parks.iterrows():\n"
             "    folium.Marker([r['latitude'], r['longitude']], popup=r['park'],\n"
             "                  icon=folium.Icon(color='purple', icon='industry',\n"
             "                                   prefix='fa')).add_to(m)\n"
             "for _, r in mines.iterrows():\n"
             "    folium.CircleMarker([r['latitude'], r['longitude']], radius=7,\n"
             "                        color='darkblue', fill=True, fill_opacity=0.7,\n"
             "                        popup=r['mine']).add_to(m)\n"
             "for _, r in smelters.iterrows():\n"
             "    folium.CircleMarker([r['latitude'], r['longitude']], radius=8,\n"
             "                        color=colours[r['route']], fill=True,\n"
             "                        fill_opacity=0.8,\n"
             "                        popup=f\"{r['facility']} ({r['route']})\").add_to(m)\n"
             "m"),
    ("md", "## 6. Logistics: processing is port-co-located\n\n"
           "Straight-line distance to the nearest of the 9 listed ports. "
           "Every smelter is within 18.7 km of a port; the farthest mine is "
           "the North Konawe area, 69.8 km from Kendari Port."),
    ("code", "distances.sort_values('distance_km', ascending=False).head(10)"),
    ("code", "print('Max smelter-to-port:', distances.loc[\n"
             "    distances['site_type'] == 'smelter', 'distance_km'].max(), 'km')\n"
             "print('Max mine-to-port:', distances.loc[\n"
             "    distances['site_type'] == 'mine', 'distance_km'].max(), 'km')\n"
             "print('Median mine-to-port:', distances.loc[\n"
             "    distances['site_type'] == 'mine', 'distance_km'].median(), 'km')"),
]


def main():
    nb = nbf.v4.new_notebook()
    nb["metadata"] = {
        "kernelspec": {"display_name": "Python 3",
                       "language": "python", "name": "python3"},
        "language_info": {"name": "python", "version": "3.12.3"},
    }
    for kind, source in CELLS:
        if kind == "md":
            nb["cells"].append(nbf.v4.new_markdown_cell(source))
        else:
            nb["cells"].append(nbf.v4.new_code_cell(source))
    out = ROOT / "notebooks" / "01_mining_smelter_map.ipynb"
    nbf.write(nb, out)
    print(f"wrote {out} ({len(nb['cells'])} cells)")


if __name__ == "__main__":
    main()
