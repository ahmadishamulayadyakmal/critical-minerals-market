"""Monthly refresh check for the Indonesia nickel map.

Checks whether the USGS has published a newer Minerals Yearbook
Indonesia chapter than the one this repo currently uses, and reports
what a full refresh would need. It does NOT rewrite any data file —
a refresh is a deliberate edit (see docs/REFRESH.md), because a new
edition revises past values and the vintage/revision log in
data/SOURCES.md must be updated by hand.

What it checks (all read-only, light CPU, no GPU):
- USGS Minerals Yearbook vol. 3: whether the Indonesia chapter for the
  next data year exists at
  https://pubs.usgs.gov/myb/vol3/<YYYY>/myb3-<YYYY>-indonesia.pdf
  (the chapter PDF appears roughly a year after the data year; the
  2024 chapter was published in August 2026).
- The Statista nickel-ore production figure is not machine-checkable
  (paywalled), so it is listed as a manual check, not probed here.

Run monthly (see docs/REFRESH.md):
    python -m src.refresh_data

Exit code 0 means the check ran; the printed report says whether
anything is new. Network is required; if a check cannot be reached it
is reported as UNKNOWN, not as "no update".
"""

import json
import urllib.request
import urllib.error
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# Current vintage (update when a refresh is applied).
CURRENT_MYB_YEAR = 2024

HEADERS = {
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
    "Chrome/120 Safari/537.36 (indonesia-mining-smelter-map refresh check, research use)",
    "Accept": "application/pdf,text/html,*/*",
}
TIMEOUT = 60


def chapter_exists(year):
    """Check whether the MYB Indonesia chapter PDF for `year` exists.

    Returns (True, status) if it responds 200, (False, 404) if the
    server says not found, and (None, detail) if the answer cannot be
    determined — pubs.usgs.gov returns 403 for existing chapters too
    (Cloudflare), so 403/401 must NOT be read as "not published".
    """
    url = f"https://pubs.usgs.gov/myb/vol3/{year}/myb3-{year}-indonesia.pdf"
    req = urllib.request.Request(url, headers=HEADERS, method="HEAD")
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
            return True, resp.status
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            return False, exc.code
        return None, (f"HTTP {exc.code} (indeterminate — the USGS site "
                      "blocks this client even for published chapters)")
    except Exception as exc:  # noqa: BLE001 - report, don't crash
        return None, str(exc)


def main():
    print(f"Refresh check — {date.today().isoformat()}")
    print(f"Current vintage: USGS Minerals Yearbook {CURRENT_MYB_YEAR}")
    results = {}
    exists, detail = chapter_exists(CURRENT_MYB_YEAR + 1)
    if exists is True:
        results["USGS MYB Indonesia chapter"] = (
            "NEW",
            f"MYB {CURRENT_MYB_YEAR + 1} Indonesia chapter is published "
            f"(current: MYB {CURRENT_MYB_YEAR}) — follow docs/REFRESH.md",
        )
    elif exists is False:
        results["USGS MYB Indonesia chapter"] = (
            "OK",
            f"MYB {CURRENT_MYB_YEAR + 1} chapter not published yet "
            f"(HTTP 404); current vintage is MYB {CURRENT_MYB_YEAR}",
        )
    else:
        results["USGS MYB Indonesia chapter"] = (
            "UNKNOWN",
            f"could not reach pubs.usgs.gov: {detail}",
        )
    results["Manual checks"] = (
        "MANUAL",
        "Statista nickel-ore production for the latest year (paywalled — "
        "check by hand); MEMR RKAB ore quotas; any new HPAL start-ups "
        "reported by Emerman/SMM (see docs/REFRESH.md).",
    )
    print(json.dumps(
        {k: {"status": v[0], "detail": v[1]} for k, v in results.items()},
        indent=2,
    ))
    if any(v[0] == "NEW" for v in results.values()):
        print("\nA newer edition exists. Follow docs/REFRESH.md to apply it.")
    elif any(v[0] == "UNKNOWN" for v in results.values()):
        print("\nSome checks could not be reached — re-run later; do not assume no update.")
    else:
        print("\nNo newer edition. Next check in one month.")


if __name__ == "__main__":
    main()
