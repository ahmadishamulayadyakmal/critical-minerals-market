"""Monthly refresh check for the battery-metals data.

Checks whether any source has published a newer edition than the one
this repo currently uses, and reports what a full refresh would need.
It does NOT rewrite any data file — a refresh is a deliberate edit
(see docs/REFRESH.md), because new editions revise past values and
the vintage/revision log in data/SOURCES.md must be updated by hand.

What it checks (all read-only, light CPU, no GPU):
- USGS Mineral Commodity Summaries: whether a newer edition year than
  the current one exists (the MCS overview page lists the current
  edition; the chapter PDFs live at
  https://pubs.usgs.gov/periodicals/mcs<YYYY>/mcs<YYYY>-<metal>.pdf).
- IEA Global Critical Minerals Outlook / Global EV Outlook: whether a
  newer edition than the current one is listed on the IEA report pages.
- IMF PCPS: whether a month newer than the last row of
  the repository-level data/prices_monthly.csv has been published (SDMX API, same call as
  src/download_data.py).

Run monthly (see docs/REFRESH.md):
    python -m src.refresh_data

Exit code 0 means the check ran; the printed report says whether
anything is new. Network is required; if a check cannot be reached it
is reported as UNKNOWN, not as "no update".
"""

import json
import re
import sys
import urllib.request
from datetime import date
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

# Current vintages (update these when a refresh is applied).
CURRENT = {
    "usgs_mcs_year": 2026,
    "iea_cmco_year": 2026,
    "iea_gevo_year": 2026,
}

HEADERS = {
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
    "Chrome/120 Safari/537.36 (battery-metals-market refresh check, research use)",
    # IEA's CDN returns 404 without an Accept header.
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
}
TIMEOUT = 30


def fetch(url):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
        return resp.read().decode("utf-8", errors="replace")


def check_usgs():
    """Find the latest MCS edition year the USGS publishes."""
    try:
        html = fetch(
            "https://www.usgs.gov/centers/national-minerals-information-center/"
            "mineral-commodity-summaries"
        )
    except Exception as exc:  # noqa: BLE001 - report, don't crash
        return "UNKNOWN", f"overview page unreachable: {exc}"
    years = [int(y) for y in re.findall(r"mcs(20\d\d)", html)]
    if not years:
        return "UNKNOWN", "no mcs<YYYY> links found on the overview page"
    latest = max(years)
    if latest > CURRENT["usgs_mcs_year"]:
        return "NEW", f"MCS {latest} is published (current: MCS {CURRENT['usgs_mcs_year']})"
    return "OK", f"latest published edition is MCS {latest} (current)"


def check_iea(slug, current_year, label):
    """Check whether the IEA has published a newer edition than the current one.

    Strategy: the next year's report URL 404s until the new edition is
    published, so a 200 there means NEW. Otherwise read the current
    edition's page for any newer edition year it mentions.
    """
    next_url = f"https://www.iea.org/reports/{slug}-{current_year + 1}"
    try:
        fetch(next_url)
        return "NEW", f"{label} {current_year + 1} page exists ({next_url})"
    except Exception:  # noqa: BLE001 - a 404 here is the expected case
        pass
    try:
        html = fetch(f"https://www.iea.org/reports/{slug}-{current_year}")
    except Exception as exc:  # noqa: BLE001 - report, don't crash
        return "UNKNOWN", f"report page unreachable: {exc}"
    years = [int(y) for y in re.findall(rf"{re.escape(slug)}-?(20\d\d)", html)]
    years += [int(y) for y in re.findall(r"Global Critical Minerals Outlook (20\d\d)", html)]
    years += [int(y) for y in re.findall(r"Global EV Outlook (20\d\d)", html)]
    years = [y for y in years if 2020 <= y <= date.today().year + 1]
    if not years:
        return "UNKNOWN", "no edition year found on the report page"
    latest = max(years)
    if latest > current_year:
        return "NEW", f"{label} {latest} is published (current: {label} {current_year})"
    return "OK", f"latest published edition is {label} {latest} (current)"


def check_imf():
    """Check whether the IMF PCPS has a month newer than our last row."""
    sys.path.insert(0, str(ROOT.parent / "data"))
    import canonical

    monthly = canonical.prices_monthly()
    last = monthly["date"].max()
    try:
        sys.path.insert(0, str(ROOT / "src"))
        from download_data import IMF_SERIES, fetch_imf
    except Exception as exc:  # noqa: BLE001 - report, don't crash
        return "UNKNOWN", f"could not import download_data: {exc}"
    newest = last
    for indicator in IMF_SERIES:
        try:
            df = fetch_imf(indicator)
        except Exception as exc:  # noqa: BLE001 - report, don't crash
            return "UNKNOWN", f"IMF API unreachable for {indicator}: {exc}"
        if len(df):
            newest = max(newest, df["date"].max())
    if newest > last:
        return "NEW", (
            f"IMF PCPS has data through {newest.strftime('%b %Y')} "
            f"(current last row: {last.strftime('%b %Y')}) — "
            "bump END in src/download_data.py, re-run it, and update the README/notebook"
        )
    return "OK", f"IMF PCPS latest month is {last.strftime('%b %Y')} (current)"


def main():
    print(f"Refresh check — {date.today().isoformat()}")
    print(f"Current vintages: MCS {CURRENT['usgs_mcs_year']}, "
          f"IEA CMO {CURRENT['iea_cmco_year']}, IEA GEVO {CURRENT['iea_gevo_year']}")
    results = {
        "USGS MCS": check_usgs(),
        "IEA Critical Minerals Outlook": check_iea(
            "global-critical-minerals-outlook", CURRENT["iea_cmco_year"], "GCMO"
        ),
        "IEA Global EV Outlook": check_iea(
            "global-ev-outlook", CURRENT["iea_gevo_year"], "GEVO"
        ),
        "IMF PCPS monthly prices": check_imf(),
    }
    print(json.dumps({k: {"status": v[0], "detail": v[1]} for k, v in results.items()}, indent=2))
    if any(v[0] == "NEW" for v in results.values()):
        print("\nA newer edition exists. Follow docs/REFRESH.md to apply it.")
    elif any(v[0] == "UNKNOWN" for v in results.values()):
        print("\nSome checks could not be reached — re-run later; do not assume no update.")
    else:
        print("\nNo newer edition. Next check in one month.")


if __name__ == "__main__":
    main()
