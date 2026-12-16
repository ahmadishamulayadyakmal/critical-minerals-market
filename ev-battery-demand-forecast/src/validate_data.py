"""Validate every headline number in README.md against data/outputs.

Run from the repo root:  python -m src.validate_data
Exits non-zero (and prints which check failed) on any mismatch.
Also enforces the standing rule: no "portfolio" wording anywhere in
the repo files (excluding .venv, __pycache__, .git).
"""

import re
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA, OUT = ROOT / "data", ROOT / "outputs"
failures = []


def check(name, actual, expected, tol=0.0):
    ok = abs(actual - expected) <= tol
    print(f"{'PASS' if ok else 'FAIL'}  {name}: {actual} "
          f"(expected {expected})")
    if not ok:
        failures.append(name)


def main():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")

    sales = pd.read_csv(DATA / "ev_sales.csv")
    check("EV sales 2015 (m)",
          float(sales.loc[sales.year == 2015, "ev_sales_million"].iloc[0]),
          0.52)
    check("EV sales 2024 (m)",
          float(sales.loc[sales.year == 2024, "ev_sales_million"].iloc[0]),
          17.10)
    check("EV sales 2025 (m)",
          float(sales.loc[sales.year == 2025, "ev_sales_million"].iloc[0]),
          20.00)
    check("EV sales 2025 share (%)",
          float(sales.loc[sales.year == 2025, "sales_share_pct"].iloc[0]),
          25.0)
    # The 2025 BEV/PHEV split is not published in the open GEVO 2026
    # summary: the cells must be blank, never guessed.
    check("BEV 2025 blank (unpublished split)",
          str(sales.loc[sales.year == 2025, "bev_million"].iloc[0]).strip()
          in ("", "nan"), True)
    check("BEV 2024 (m)",
          float(sales.loc[sales.year == 2024, "bev_million"].iloc[0]), 11.0)

    demand = pd.read_csv(DATA / "battery_demand.csv")
    check("EV battery demand 2024 (GWh)",
          float(demand.loc[demand.year == 2024,
                           "ev_battery_demand_gwh"].iloc[0]), 950.0)
    check("EV battery demand 2025 (GWh, reported)",
          float(demand.loc[demand.year == 2025,
                           "ev_battery_demand_gwh"].iloc[0]), 1200.0)
    lfp_hist = pd.read_csv(DATA / "lfp_share_history.csv")
    check("LFP share 2025 (%)",
          float(lfp_hist.loc[lfp_hist.year == 2025,
                             "lfp_share_pct"].iloc[0]), 55.0)

    fc = pd.read_csv(OUT / "scenario_forecast.csv")
    check("Total demand 2030 (GWh)",
          float(fc.loc[(fc.scenario == "base") & (fc.year == 2030),
                       "total_gwh"].iloc[0]), 3000.0)
    # Model-vs-reported 2025 check (IEA GEVO 2026: 1,200 GWh reported).
    # The model must stay within 5% of the reported figure; the gap is
    # recorded in README/SOURCES, not closed by re-fitting the anchor.
    model_2025 = float(fc.loc[(fc.scenario == "base") & (fc.year == 2025),
                              "total_gwh"].iloc[0])
    gap_pct = (1200.0 - model_2025) / 1200.0 * 100
    print(f"INFO  model 2025 {model_2025:.1f} GWh vs reported 1,200 GWh "
          f"(gap {gap_pct:.1f}%)")
    if not (0.0 < gap_pct < 5.0):
        failures.append(f"model 2025 gap vs reported: {gap_pct:.1f}%")
    cagr = (3000 / 950) ** (1 / 6) - 1
    check("Implied CAGR (%)", round(cagr * 100, 1), 21.1, tol=0.05)

    md = pd.read_csv(OUT / "metal_demand.csv")
    m30 = md[md.year == 2030].pivot(index="scenario", columns="metal",
                                     values="tonnes")
    for sc, ni, li, co in [
            ("base", 920910, 274680, 123330),
            ("lfp_dominant", 719040, 271020, 97020),
            ("high_nickel_nmc", 1218360, 280080, 160680),
            ("sodium_lmfp", 751560, 256020, 99180),
            ("sodium_lmfp_high", 711900, 241590, 94200)]:
        check(f"Ni 2030 {sc}", float(m30.loc[sc, "ni"]), ni, tol=1.0)
        check(f"Li 2030 {sc}", float(m30.loc[sc, "li"]), li, tol=1.0)
        check(f"Co 2030 {sc}", float(m30.loc[sc, "co"]), co, tol=1.0)
    check("Ni spread 2030 (original three)",
          float(m30.loc[["base", "lfp_dominant",
                         "high_nickel_nmc"], "ni"].max()
                - m30.loc[["base", "lfp_dominant",
                           "high_nickel_nmc"], "ni"].min()),
          499320.0, tol=1.0)
    # LMFP and sodium-ion use no nickel or cobalt; sodium-ion uses no
    # lithium either. LMFP adds manganese (0.366 kg/kWh).
    inten = pd.read_csv(DATA / "metal_intensity.csv",
                        index_col="chemistry")
    check("LMFP Ni intensity", float(inten.loc["LMFP", "ni_kg_per_kwh"]),
          0.0)
    check("LMFP Co intensity", float(inten.loc["LMFP", "co_kg_per_kwh"]),
          0.0)
    check("LMFP Li intensity",
          float(inten.loc["LMFP", "li_kg_per_kwh"]), 0.077, tol=0.001)
    check("LMFP Mn intensity",
          float(inten.loc["LMFP", "mn_kg_per_kwh"]), 0.366, tol=0.001)
    check("Na-ion Li intensity",
          float(inten.loc["Sodium-ion", "li_kg_per_kwh"]), 0.0)
    check("Na-ion Ni intensity",
          float(inten.loc["Sodium-ion", "ni_kg_per_kwh"]), 0.0)
    check("Na-ion graphite intensity",
          float(inten.loc["Sodium-ion", "graphite_kg_per_kwh"]), 0.0)
    check("Mn 2030 sodium_lmfp (LMFP adds Mn)",
          float(m30.loc["sodium_lmfp", "mn"]), 186600.0, tol=1.0)
    check("Mn 2030 sodium_lmfp_high",
          float(m30.loc["sodium_lmfp_high", "mn"]), 214740.0, tol=1.0)

    # Scenario mixes (five chemistries) sum to 100 in 2030.
    sc30 = pd.read_csv(DATA / "scenarios_2030.csv")
    for _, row in sc30.iterrows():
        tot = sum(float(row[c]) for c in
                  ["lfp_pct_2030", "nmc_pct_2030", "nca_pct_2030",
                   "lmfp_pct_2030", "naion_pct_2030"])
        check(f"Scenario mix sums to 100 ({row['scenario']})", tot, 100.0)

    # Recycling: primary + secondary = total, for every scenario/metal.
    rec = pd.read_csv(OUT / "recycling_2030.csv")
    for _, r in rec.iterrows():
        check(f"Recycling adds up {r['scenario']}/{r['metal']}",
              float(r["primary_t_central"] + r["secondary_t_central"]),
              float(r["total_demand_t"]), tol=1.0)
    check("Base Ni primary 2030 (central recycling)",
          float(rec.loc[(rec.scenario == "base") & (rec.metal == "ni"),
                        "primary_t_central"].iloc[0]), 893282.7, tol=1.0)
    check("Base Li secondary 2030 (central, 2%)",
          float(rec.loc[(rec.scenario == "base") & (rec.metal == "li"),
                        "secondary_t_central"].iloc[0]), 5493.6, tol=1.0)
    check("Base Co secondary 2030 (central, 5%)",
          float(rec.loc[(rec.scenario == "base") & (rec.metal == "co"),
                        "secondary_t_central"].iloc[0]), 6166.5, tol=1.0)
    # Recycling shares must sit below the IEA 2040 anchors.
    rec_a = pd.read_csv(DATA / "recycling_assumptions.csv",
                        index_col="metal")
    for m in ["li", "ni", "co"]:
        ok = (float(rec_a.loc[m, "secondary_share_2030_central_pct"])
              < float(rec_a.loc[m, "iea_secondary_share_2040_pct"]))
        print(f"{'PASS' if ok else 'FAIL'}  2030 share below 2040 "
              f"anchor ({m})")
        if not ok:
            failures.append(f"recycling share above 2040 anchor ({m})")

    # Regional split: shares sum to 100, GWh sums to 3,000, and the
    # implied global nickel from the regional lens is recorded.
    reg = pd.read_csv(OUT / "regional_2030.csv")
    regions = reg[reg["region"] != "Implied global (regional lens)"]
    check("Regional GWh 2030 sums to 3000",
          float(regions["gwh_2030"].sum()), 3000.0, tol=1.0)
    check("China GWh 2030 (49% of 3000)",
          float(regions.loc[regions.region == "China",
                            "gwh_2030"].iloc[0]), 1470.0, tol=1.0)
    check("Europe GWh 2030 (18% of 3000)",
          float(regions.loc[regions.region == "Europe",
                            "gwh_2030"].iloc[0]), 540.0, tol=1.0)
    check("US GWh 2030 (9% of 3000)",
          float(regions.loc[regions.region == "United States",
                            "gwh_2030"].iloc[0]), 270.0, tol=1.0)
    check("China Ni 2030 (regional lens)",
          float(regions.loc[regions.region == "China",
                            "ni_t_2030"].iloc[0]), 116600.4, tol=1.0)
    check("Europe Ni 2030 (regional lens)",
          float(regions.loc[regions.region == "Europe",
                            "ni_t_2030"].iloc[0]), 236509.2, tol=1.0)
    check("Implied global Ni 2030 (regional lens)",
          float(reg.loc[reg.region == "Implied global (regional lens)",
                        "ni_t_2030"].iloc[0]), 662292.0, tol=1.0)
    check("Implied global LFP share (regional lens)",
          float(reg.loc[reg.region == "Implied global (regional lens)",
                        "lfp_pct_2030"].iloc[0]), 52.9, tol=0.05)

    m24 = (md[(md.year == 2024) & (md.scenario == "base")]
           .set_index("metal")["tonnes"])
    check("Implied Ni 2024", float(m24["ni"]), 335578, tol=50)
    check("Implied Li 2024", float(m24["li"]), 87780, tol=50)
    check("Implied Co 2024", float(m24["co"]), 44574, tol=50)

    summary = pd.read_csv(OUT / "summary.csv").set_index("scenario")
    check("Base Ni vs Indonesia mined 2024 (%)",
          float(summary.loc["base",
                            "ni_2030_vs_indonesia_mined_2024_pct"]),
          39.9, tol=0.05)
    check("LFP Ni vs Indonesia MHP 2024 (x)",
          float(summary.loc["lfp_dominant",
                            "ni_2030_vs_indonesia_mhp_2024_x"]),
          2.48, tol=0.01)
    check("High-Ni Ni vs Indonesia MHP 2024 (x)",
          float(summary.loc["high_nickel_nmc",
                            "ni_2030_vs_indonesia_mhp_2024_x"]),
          4.20, tol=0.01)

    # README must actually contain the headline numbers it claims.
    for token in ["719,000", "1,218,000", "920,910", "2,310,000",
                  "290,000", "3,000 GWh", "950 GWh", "17.1 million",
                  "751,560", "711,900", "241,590", "893,283",
                  "662,292", "1,470 GWh"]:
        ok = token in readme
        print(f"{'PASS' if ok else 'FAIL'}  README contains {token!r}")
        if not ok:
            failures.append(f"README missing {token}")

    # No "portfolio" wording anywhere in repo files.
    bad = []
    for p in ROOT.rglob("*"):
        # This file itself contains the search term in its own
        # docstring, so it is excluded from the scan by design.
        if p.resolve() == Path(__file__).resolve():
            continue
        if not p.is_file() or ".venv" in p.parts or ".git" in p.parts \
                or "__pycache__" in p.parts:
            continue
        try:
            text = p.read_text(encoding="utf-8")
        except (UnicodeDecodeError, ValueError):
            continue
        if re.search(r"portfolio", text, re.IGNORECASE):
            bad.append(str(p.relative_to(ROOT)))
    print(f"{'PASS' if not bad else 'FAIL'}  no 'portfolio' wording: {bad}")
    if bad:
        failures.append("portfolio wording found")

    if failures:
        print(f"\n{len(failures)} CHECK(S) FAILED: {failures}")
        sys.exit(1)
    print("\nAll checks passed.")


if __name__ == "__main__":
    main()
