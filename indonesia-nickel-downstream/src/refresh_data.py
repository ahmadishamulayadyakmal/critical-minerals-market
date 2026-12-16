"""Monthly refresh check for the Indonesia nickel data (USGS).

What it does
------------
1. Probes the canonical USGS URLs for the *next* editions — Mineral
   Commodity Summaries 2027 (Nickel chapter) and Minerals Yearbook
   Indonesia chapter 2025 — and reports whether each exists yet, is
   not published, or cannot be checked from this machine.
2. Re-runs the build + validation pipeline (``src/build_clean_data.py``,
   ``src/validate_data.py``) so a transcription error or a stale README
   number fails loudly here instead of reaching the dashboard.

What it does NOT do: it never edits ``data/``. When a new edition
exists, transcribe its tables into ``src/build_clean_data.py`` by hand
(USGS publishes PDFs, not CSVs), update ``data/SOURCES.md`` (access
date, revision log), re-run the build/validation, re-execute the
notebook, and update the README headline numbers — see
``docs/REFRESH.md``.

Known limitation: pubs.usgs.gov sits behind Cloudflare bot protection
and returns HTTP 403 to plain requests from this VM. A 403 therefore
means UNVERIFIABLE, not "not published" — verify through the browser
fetch instead (that route worked on 2026-12-03). Never treat a blocked
request as proof that an edition does not exist.

Run from the repository root::

    python src/refresh_data.py

Exit code 0 = up to date (no newer edition found, checks pass);
3 = a newer edition exists and needs transcribing;
2 = at least one edition could not be checked (manual check needed).
"""

import subprocess
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# (label, url) — the editions that would supersede the current vintage.
# Current vintage: MCS 2026 (Feb 2026) + Yearbook Indonesia chapter 2024
# (production table data through 28 Jan 2026).
NEXT_EDITIONS = [
    ("USGS MCS 2027, Nickel chapter",
     "https://pubs.usgs.gov/periodicals/mcs2027/mcs2027-nickel.pdf"),
    ("USGS Minerals Yearbook 2025, Indonesia chapter",
     "https://pubs.usgs.gov/myb/vol3/2025/myb3-2025-indonesia.pdf"),
]

# Baseline URLs that must still resolve (sanity check on the probe).
BASELINE = [
    ("USGS MCS 2026, Nickel chapter (current vintage)",
     "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-nickel.pdf"),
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
            if head[:4] == b"%PDF":
                return "EXISTS", f"HTTP {resp.status}, PDF"
            return "EXISTS", f"HTTP {resp.status}, non-PDF body"
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            return "NOT PUBLISHED", "HTTP 404"
        if exc.code in (401, 403):
            return "UNVERIFIABLE", (f"HTTP {exc.code} — USGS bot "
                                     "protection; check via browser fetch")
        return "UNVERIFIABLE", f"HTTP {exc.code}"
    except Exception as exc:  # network down, DNS, timeout, ...
        return "UNVERIFIABLE", f"{type(exc).__name__}: {exc}"


def run_checks():
    """Re-run build + validation; return True if both pass."""
    ok = True
    for cmd in ([sys.executable, "src/build_clean_data.py"],
                [sys.executable, "src/validate_data.py"]):
        proc = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
        print(f"$ {' '.join(cmd)} -> exit {proc.returncode}")
        print(proc.stdout.strip().splitlines()[-1]
              if proc.stdout.strip() else "(no output)")
        if proc.returncode != 0:
            ok = False
            print(proc.stderr.strip()[-500:])
    return ok


def main():
    print("Baseline (must still exist):")
    for label, url in BASELINE:
        status, detail = probe(url)
        print(f"  [{status}] {label} — {detail}")

    print("Next editions:")
    newer = []
    unverifiable = []
    for label, url in NEXT_EDITIONS:
        status, detail = probe(url)
        print(f"  [{status}] {label} — {detail}")
        if status == "EXISTS":
            newer.append(label)
        elif status == "UNVERIFIABLE":
            unverifiable.append(label)

    print("Pipeline:")
    checks_ok = run_checks()

    if newer:
        print("\nVERDICT: NEW EDITION AVAILABLE — "
              + "; ".join(newer)
              + ". Transcribe it per docs/REFRESH.md.")
        return 3
    if unverifiable:
        print("\nVERDICT: UNVERIFIABLE — could not confirm whether these "
              "editions exist: " + "; ".join(unverifiable)
              + ". Check via the browser fetch before concluding the "
              "data is current.")
        return 2 if checks_ok else 1
    if not checks_ok:
        print("\nVERDICT: CHECKS FAILED — no newer edition, but the "
              "build/validation pipeline failed. Fix before pushing.")
        return 1
    print("\nVERDICT: UP TO DATE — no newer USGS edition; "
          "build + validation pass.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
