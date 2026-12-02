"""Validate the cleaned tables and the README's headline numbers.

Run from the repository root:  python src/validate_data.py

Checks:
- every headline number quoted in README.md is reproduced by data/
- coordinates are inside Indonesia and present for every site
- capacities are non-negative; the USGS 2023 anchors hold
- no "portfolio" wording anywhere in the repository (except .venv)
"""

import re
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"

failures = []


def check(condition, message):
    if not condition:
        failures.append(message)
        print(f"FAIL: {message}")
    else:
        print(f"ok: {message}")


def main():
    smelters = pd.read_csv(DATA / "smelters.csv")
    mines = pd.read_csv(DATA / "mines.csv")
    parks = pd.read_csv(DATA / "parks.csv")
    ports = pd.read_csv(DATA / "ports.csv")
    production = pd.read_csv(DATA / "production_2019_2023.csv")
    fleet = pd.read_csv(DATA / "fleet_summary.csv")
    province = pd.read_csv(DATA / "province_summary.csv")
    distances = pd.read_csv(DATA / "distances.csv")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")

    # --- counts ---
    check(len(smelters) == 25, f"25 smelter rows (got {len(smelters)})")
    check((smelters["route"] == "RKEF").sum() == 15, "15 RKEF rows")
    check((smelters["route"] == "HPAL").sum() == 7, "7 HPAL rows")
    check((smelters["route"] == "matte").sum() == 3, "3 matte rows")
    check(len(mines) == 10, f"10 mine rows (got {len(mines)})")
    check(len(parks) == 5, f"5 park rows (got {len(parks)})")
    check(len(ports) == 9, f"9 port rows (got {len(ports)})")

    # --- USGS 2023 anchors ---
    hpal_2023 = smelters.loc[
        (smelters["route"] == "HPAL")
        & (smelters["status"] == "operating_2023"),
        "capacity_t_ni_per_year"].sum()
    check(hpal_2023 == 210000, f"HPAL 2023 Ni capacity 210,000 t/yr ({hpal_2023})")
    hpal_all = smelters.loc[
        smelters["route"] == "HPAL", "capacity_t_ni_per_year"].sum()
    check(hpal_all == 390000,
          f"HPAL Ni capacity with published post-2023 additions 390,000 t/yr ({hpal_all})")
    class2 = smelters["capacity_kt_gross_per_year"].sum()
    check(class2 == 11160, f"Class II gross capacity 11,160 kt/yr ({class2})")
    check(int(fleet.loc[fleet["route"].str.startswith("Class II ("),
                         "plants_operating"].iloc[0]) == 44, "44 Class II plants (2023)")
    check(int(fleet.loc[fleet["route"] == "Class I (HPAL)",
                         "plants_operating"].iloc[0]) == 3, "3 HPAL plants (2023)")

    prod = production.set_index("product")
    check(int(prod.loc["Nickel pig iron", "2023"]) == 1390000, "NPI 2023 = 1,390,000 t Ni")
    check(int(prod.loc["Mixed hydroxide precipitate", "2023"]) == 180000,
          "MHP 2023 = 180,000 t Ni")
    check(int(prod.loc["Mined nickel", "2023"]) == 2030000, "mined Ni 2023 = 2,030,000 t")
    check(int(prod.loc["Ferronickel", "2023"]) == 21473, "ferronickel 2023 = 21,473 t Ni")

    # --- geography ---
    for name, df in [("smelters", smelters), ("mines", mines),
                     ("parks", parks), ("ports", ports)]:
        check(df["latitude"].notna().all() and df["longitude"].notna().all(),
              f"{name}: every site has coordinates")
        check(df["latitude"].between(-11, 6).all(), f"{name}: latitudes in Indonesia")
        check(df["longitude"].between(95, 141).all(), f"{name}: longitudes in Indonesia")
    check(distances["distance_km"].notna().all(), "every site has a nearest-port distance")
    check((distances["distance_km"] >= 0).all(), "distances non-negative")
    max_mine = distances.loc[distances["site_type"] == "mine", "distance_km"].max()
    check(max_mine <= 100, f"max mine-to-port distance {max_mine} km (<= 100 km)")

    # --- README numbers are the CSV numbers ---
    for token in ["2,030,000", "1,390,000", "180,000", "210,000",
                  "11,160", "390,000", "44 Class II", "193.5 million"]:
        check(token in readme, f"README contains {token!r}")

    # --- no "portfolio" wording ---
    bad = []
    for path in ROOT.rglob("*"):
        # this file itself names the forbidden word in the check below; skip it
        if path == ROOT / "src" / "validate_data.py":
            continue
        if ".venv" in path.parts or path.is_dir() or path.suffix == ".pyc":
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, ValueError):
            continue
        if re.search(r"portfolio", text, re.IGNORECASE):
            bad.append(str(path.relative_to(ROOT)))
    check(not bad, f"no 'portfolio' wording (found in: {bad or 'none'})")

    if failures:
        print(f"\n{len(failures)} check(s) failed")
        sys.exit(1)
    print("\nAll checks passed.")


if __name__ == "__main__":
    main()
