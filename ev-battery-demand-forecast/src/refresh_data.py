"""Monthly data-refresh check for this repo.

What it does
------------
1. Prints the vintages currently in data/ (so a human can see what the
   repo is standing on).
2. Lightly checks whether the known source pages have moved on: a HEAD
   request to each canonical source URL. A page that answers is NOT
   proof of a new edition -- it only tells the reviewer the publisher
   is reachable; the reviewer still has to read the page and confirm
   the edition, year and figures before touching any CSV. A failed
   request is reported, never fatal: this script must not fail the
   refresh just because a publisher blocks automated requests.
3. Re-runs the full local pipeline (build_data -> forecast ->
   validate_data) so the shipped CSVs and outputs always match the
   code in src/.

What it never does: download or transcribe data by itself, invent a
figure, or push anything. New numbers are transcribed by a human from
the published source into src/build_data.py, with the source, URL and
access date recorded in data/SOURCES.md (see docs/REFRESH.md).

Run from the repo root, monthly (see docs/REFRESH.md):

    python src/refresh_data.py

Exit code is 0 when the pipeline passes; non-zero only when the local
build/forecast/validate pipeline itself fails.
"""

import subprocess
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

# Canonical source pages. "Edition" is what to look for on the page.
SOURCES = [
    ("IEA Global EV Outlook (latest edition)",
     "https://www.iea.org/reports/global-ev-outlook-2026"),
    ("IEA Global EV Outlook — batteries chapter",
     "https://www.iea.org/reports/global-ev-outlook-2026/electric-vehicle-batteries"),
    ("IEA Global Critical Minerals Outlook (latest edition)",
     "https://www.iea.org/reports/global-critical-minerals-outlook-2026"),
    ("USGS Mineral Commodity Summaries (nickel chapter)",
     "https://www.usgs.gov/centers/national-minerals-information-center/nickel-statistics-and-information"),
]

# Editions that do NOT exist yet as of the 3 December 2026 refresh.
# Do not go looking for a full-year figure from these.
NOT_YET_PUBLISHED = [
    "IEA Global EV Outlook 2027 (expected May 2027)",
    "USGS Mineral Commodity Summaries 2027 (expected January 2027)",
    "World Steel in Figures 2027 (expected June 2027)",
]


def show_vintages():
    import pandas as pd

    sales = pd.read_csv(DATA / "ev_sales.csv")
    demand = pd.read_csv(DATA / "battery_demand.csv")
    lfp = pd.read_csv(DATA / "lfp_share_history.csv")
    print("Current vintages in data/:")
    print(f"  EV sales: {int(sales['year'].min())}-"
          f"{int(sales['year'].max())} "
          f"(latest: {sales.iloc[-1]['ev_sales_million']}m in "
          f"{int(sales.iloc[-1]['year'])})")
    print(f"  Battery demand anchors: "
          f"{', '.join(str(int(y)) for y in demand['year'])} "
          f"(latest reported: "
          f"{int(demand.iloc[-1]['ev_battery_demand_gwh'])} GWh in "
          f"{int(demand.iloc[-1]['year'])})")
    print(f"  LFP share history: "
          f"{', '.join(str(int(y)) for y in lfp['year'])} "
          f"(latest: {int(lfp.iloc[-1]['lfp_share_pct'])}% in "
          f"{int(lfp.iloc[-1]['year'])})")


def check_sources():
    print("\nSource reachability (a 200 only means the page answers -- "
          "read it to confirm the edition):")
    for label, url in SOURCES:
        try:
            req = urllib.request.Request(url, method="HEAD",
                                         headers={"User-Agent": "Muse-refresh-check/1.0"})
            with urllib.request.urlopen(req, timeout=15) as resp:
                print(f"  OK   {resp.status}  {label}")
        except Exception as exc:  # noqa: BLE001 -- reported, not fatal
            print(f"  SKIP {label}: {exc.__class__.__name__} (check manually)")
    print("\nNot yet published -- do not invent figures from these:")
    for item in NOT_YET_PUBLISHED:
        print(f"  - {item}")


def run_pipeline():
    print("\nRe-running the local pipeline:")
    steps = [
        [sys.executable, "-m", "src.build_data"],
        [sys.executable, "-m", "src.forecast"],
        [sys.executable, "-m", "src.validate_data"],
    ]
    for cmd in steps:
        print(f"  $ {' '.join(cmd)}")
        result = subprocess.run(cmd, cwd=ROOT, capture_output=True,
                                text=True)
        print(result.stdout, end="")
        if result.returncode != 0:
            print(result.stderr, end="")
            print(f"FAILED: {' '.join(cmd)}")
            return 1
    print("Pipeline passed.")
    return 0


def main():
    show_vintages()
    check_sources()
    return run_pipeline()


if __name__ == "__main__":
    raise SystemExit(main())
