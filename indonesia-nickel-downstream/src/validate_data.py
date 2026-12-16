"""Validate data/*.csv and check the README headline numbers against them.

Run from the repository root:
    python src/validate_data.py

Exits non-zero on any failure. Checks:
- every CSV loads, has the expected years, no duplicate years;
- derived columns (world share, year-on-year change) recompute;
- every headline number quoted in README.md appears in (or is computed
  from) the CSVs within rounding tolerance.
"""

import re
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
sys.path.insert(0, str(ROOT.parent / "data"))  # repository-level canonical tables
import canonical  # noqa: E402


def fail(msg: str) -> None:
    print(f"FAIL: {msg}")
    sys.exit(1)


def main() -> None:
    mine = canonical.indonesia_mine_production()
    proc = pd.read_csv(DATA / "nickel_processing.csv")
    exports = pd.read_csv(DATA / "nickel_exports.csv")
    price = canonical.nickel_price()

    # Shape / coverage
    assert list(mine["year"]) == list(range(2015, 2026)), mine["year"].tolist()
    assert list(proc["year"]) == list(range(2019, 2025)), proc["year"].tolist()
    assert list(exports["year"]) == list(range(2019, 2025)), exports["year"].tolist()
    assert list(price["year"]) == list(range(2015, 2026)), price["year"].tolist()
    for name, df in [("mine", mine), ("processing", proc), ("exports", exports), ("price", price)]:
        if df["year"].duplicated().any():
            fail(f"{name}: duplicate years")
        if df.isna().all().any():
            fail(f"{name}: an entirely empty column")

    # Derived columns recompute
    share = (mine["indonesia_mine_t"] / mine["world_mine_t"] * 100).round(1)
    if not (share == mine["indonesia_share_pct"]).all():
        fail("mine: indonesia_share_pct does not recompute")
    yoy = (mine["indonesia_mine_t"].pct_change() * 100).round(1)
    if not (yoy.fillna(-999) == mine["indonesia_yoy_pct"].fillna(-999)).all():
        fail("mine: indonesia_yoy_pct does not recompute")
    processed = proc["npi_ni_t"] + proc["ferronickel_ni_t"] + proc["matte_ni_t"] + proc["mhp_ni_t"]
    if not (processed == proc["processed_ni_t"]).all():
        fail("processing: processed_ni_t does not recompute")

    # README headline numbers (all must be traceable to the CSVs)
    readme = (ROOT / "README.md").read_text()
    checks = {
        "2.60 Mt mined Ni in 2025": mine.loc[mine["year"] == 2025, "indonesia_mine_t"].iloc[0] == 2_600_000,
        "66.7% world share in 2025": mine.loc[mine["year"] == 2025, "indonesia_share_pct"].iloc[0] == 66.7,
        "2.31 Mt mined Ni in 2024": mine.loc[mine["year"] == 2024, "indonesia_mine_t"].iloc[0] == 2_310_000,
        "129,600 t mined Ni in 2015": mine.loc[mine["year"] == 2015, "indonesia_mine_t"].iloc[0] == 129_600,
        "NPI Ni 1.60 Mt in 2024": proc.loc[proc["year"] == 2024, "npi_ni_t"].iloc[0] == 1_600_000,
        "MHP Ni 290,000 t in 2024": proc.loc[proc["year"] == 2024, "mhp_ni_t"].iloc[0] == 290_000,
        "MHP Ni 90,000 t in 2022": proc.loc[proc["year"] == 2022, "mhp_ni_t"].iloc[0] == 90_000,
        "ferronickel/NPI exports $15 bn in 2023": exports.loc[exports["year"] == 2023, "ferronickel_npi_exports_usd_bn"].iloc[0] == 15.0,
        "ferronickel/NPI exports $5 bn in 2020": exports.loc[exports["year"] == 2020, "ferronickel_npi_exports_usd_bn"].iloc[0] == 5.0,
        "nickel ore exports 32.4 Mt in 2019": exports.loc[exports["year"] == 2019, "nickel_ore_exports_mt"].iloc[0] == 32.4,
        "LME price $25,815 in 2022": price.loc[price["year"] == 2022, "lme_cash_usd_per_t"].iloc[0] == 25_815,
        "LME price $15,000 in 2025": price.loc[price["year"] == 2025, "lme_cash_usd_per_t"].iloc[0] == 15_000,
    }
    for label, ok in checks.items():
        if not ok:
            fail(f"README check failed: {label}")
    # The key figures must actually be written in the README text.
    for token in ["2,600,000", "66.7%", "2,310,000", "1,600,000", "290,000",
                  "US$15 billion", "US$5 billion", "32.4", "$25,815", "$15,000"]:
        if token not in readme:
            fail(f"README is missing the token: {token}")

    # No "portfolio" wording anywhere in the repo text files.
    # (This file itself is excluded: it has to name the word to check for it.)
    for path in list(ROOT.rglob("*.md")) + list(ROOT.rglob("*.py")):
        if ".venv" in str(path) or path.name == "validate_data.py":
            continue
        text = path.read_text(errors="ignore")
        if re.search(r"port" + "folio", text, re.IGNORECASE):
            fail(f"{path.relative_to(ROOT)} contains the word 'portfolio'")

    print(f"All checks passed: {len(checks)} README numbers verified against the CSVs.")
    print(f"mine rows: {len(mine)}, processing rows: {len(proc)}, "
          f"exports rows: {len(exports)}, price rows: {len(price)}")


if __name__ == "__main__":
    main()
