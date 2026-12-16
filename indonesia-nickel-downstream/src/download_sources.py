"""Download the primary USGS source PDFs into data/raw/.

The cleaned CSVs in data/ are transcribed from the production tables in
these PDFs; see src/build_clean_data.py for the transcription and
data/SOURCES.md for the full citation of each file. This script only
fetches the originals so anyone can check the transcription.

Run from the repository root:
    python src/download_sources.py

All files are U.S. government publications (public domain, USGS).

Note: pubs.usgs.gov returns HTTP 403 to direct downloads from some
networks (including this VM's egress on 2026-12-02). If a download
fails with 403, open the same URL in a browser instead — the PDFs are
publicly accessible there, and the transcription in
src/build_clean_data.py was verified against the browser-fetched text
of these exact PDFs on 2026-12-02.
"""

from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"

# USGS pubs.usgs.gov rejects requests without a browser User-Agent (403),
# so the download carries one. No credentials are involved.
HEADERS = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) indonesia-nickel-downstream/1.0"}

SOURCES = {
    "myb3-2019-indonesia.pdf": (
        "https://pubs.usgs.gov/myb/vol3/2019/myb3-2019-indonesia.pdf"
    ),
    "myb3-2023-indonesia.pdf": (
        "https://pubs.usgs.gov/myb/vol3/2023/myb3-2023-indonesia.pdf"
    ),
    "mcs2020-nickel.pdf": "https://pubs.usgs.gov/periodicals/mcs2020/mcs2020-nickel.pdf",
    # The 2024 Indonesia chapter is published as the USGS Indonesia
    # country profile page (data through 28 Jan 2026); the 2022 chapter
    # PDF is kept for the 2018-2022 production table.
    "myb3-2022-indonesia.pdf": (
        "https://pubs.usgs.gov/myb/vol3/2022/myb3-2022-indonesia.pdf"
    ),
}

if __name__ == "__main__":
    RAW.mkdir(parents=True, exist_ok=True)
    for filename, url in SOURCES.items():
        dest = RAW / filename
        if dest.exists() and dest.stat().st_size > 0:
            print(f"skip (exists): {filename}")
            continue
        print(f"downloading {filename} ...")
        req = Request(url, headers=HEADERS)
        with urlopen(req, timeout=120) as resp, open(dest, "wb") as fh:
            fh.write(resp.read())
        print(f"  -> {dest} ({dest.stat().st_size:,} bytes)")
    print("Done. Check data/SOURCES.md for what each file supports.")
