"""Monthly refresh check for the battery supply-chain data.

What it does
------------
1. Probes the canonical URLs for the *next* editions — USGS Mineral
   Commodity Summaries 2027 (lithium, cobalt, nickel, graphite
   chapters), IEA Global Critical Minerals Outlook 2027 and IEA Global
   EV Outlook 2027 — and reports whether each exists yet, is not
   published, or cannot be checked from this machine.
2. Re-runs the validation pipeline (``src/build_data.py --check-only``)
   so a transcription error fails loudly here instead of reaching the
   dashboard.

What it does NOT do: it never edits ``data/``. When a new edition
exists, transcribe its tables into new ``data/raw/*_YYYY_raw.csv``
files by hand (USGS and IEA publish PDFs, not CSVs), point
``src/build_data.py`` at the new vintage, update ``data/SOURCES.md``
(access date, revision log), re-run the build, re-execute the
notebook, and update the README headline numbers — see
``docs/REFRESH.md``.

Known limitation: pubs.usgs.gov sits behind Cloudflare bot protection
and returns HTTP 403 to plain requests from this VM. A 403 therefore
means UNVERIFIABLE, not "not published" — verify through the browser
fetch instead (that route read the MCS 2026 chapter PDFs directly on
2026-12-03). Never treat a blocked request as proof that an edition
does not exist.

Run from the repository root::

    python src/refresh_data.py

Exit code 0 = up to date (no newer edition found, checks pass);
3 = a newer edition exists and needs transcribing;
2 = at least one edition could not be checked (manual check needed);
1 = the validation pipeline failed.
"""

import subprocess
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# (label, url) — the editions that would supersede the current vintage.
# Current vintage: USGS MCS 2026 (Feb 2026) + IEA GCMO 2026 (16 Jul 2026)
# / GEVO 2026 (May 2026), data year 2025.
NEXT_EDITIONS = [
    ("USGS MCS 2027, Lithium chapter",
     "https://pubs.usgs.gov/periodicals/mcs2027/mcs2027-lithium.pdf"),
    ("USGS MCS 2027, Cobalt chapter",
     "https://pubs.usgs.gov/periodicals/mcs2027/mcs2027-cobalt.pdf"),
    ("USGS MCS 2027, Nickel chapter",
     "https://pubs.usgs.gov/periodicals/mcs2027/mcs2027-nickel.pdf"),
    ("USGS MCS 2027, Graphite chapter",
     "https://pubs.usgs.gov/periodicals/mcs2027/mcs2027-graphite.pdf"),
    ("IEA Global Critical Minerals Outlook 2027",
     "https://www.iea.org/reports/global-critical-minerals-outlook-2027"),
    ("IEA Global EV Outlook 2027",
     "https://www.iea.org/reports/global-ev-outlook-2027"),
]

HEADERS = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) "
                         "AppleWebKit/537.36 (KHTML, like Gecko) "
                         "Chrome/120.0 Safari/537.36"}


def probe(url):
    """Return (status, detail): EXISTS / NOT PUBLISHED / UNVERIFIABLE."""
    req = urllib.request.Request(url, headers=HEADERS, method="GET")
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            head = resp.read(4)
            kind = "PDF" if head[:4] == b"%PDF" else "page"
            return "EXISTS", f"HTTP {resp.status}, {kind}"
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            return "NOT PUBLISHED", "HTTP 404"
        if exc.code in (401, 403):
            return "UNVERIFIABLE", (f"HTTP {exc.code} — bot protection; "
                                     "check via browser fetch")
        return "UNVERIFIABLE", f"HTTP {exc.code}"
    except Exception as exc:  # network down, DNS, timeout, ...
        return "UNVERIFIABLE", f"{type(exc).__name__}: {exc}"


def main():
    print("Next editions:")
    newer, unverifiable, missing = [], [], []
    for label, url in NEXT_EDITIONS:
        status, detail = probe(url)
        print(f"  [{status}] {label} — {detail}")
        if status == "EXISTS":
            newer.append(label)
        elif status == "UNVERIFIABLE":
            unverifiable.append(label)
        else:
            missing.append(label)

    print("Validation:")
    proc = subprocess.run(
        [sys.executable, "src/build_data.py", "--check-only"],
        cwd=ROOT, capture_output=True, text=True)
    print(f"$ python src/build_data.py --check-only -> exit {proc.returncode}")
    checks_ok = proc.returncode == 0
    if not checks_ok:
        print(proc.stdout.strip()[-800:])
        print(proc.stderr.strip()[-500:])

    if newer:
        print("\nVERDICT: NEW EDITION AVAILABLE — "
              + "; ".join(newer)
              + ". Transcribe the new vintage per docs/REFRESH.md.")
        return 3
    if unverifiable:
        print("\nVERDICT: UNVERIFIABLE — could not confirm whether these "
              "editions exist: " + "; ".join(unverifiable)
              + ". Check via the browser fetch before concluding the "
              "data is current.")
        return 2 if checks_ok else 1
    if not checks_ok:
        print("\nVERDICT: CHECKS FAILED — no newer edition, but the "
              "validation pipeline failed. Fix before pushing.")
        return 1
    print("\nVERDICT: UP TO DATE — no newer edition; validation passes.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
