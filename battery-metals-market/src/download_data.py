"""Download monthly price series from the IMF Primary Commodity Price System.

Sources (free, no API key):
- IMF PCPS, dataflow IMF.RES:PCPS, SDMX 2.1 API at
  https://api.imf.org/external/sdmx/2.1
  Key order: COUNTRY.INDICATOR.DATA_TRANSFORMATION.FREQUENCY
  (COUNTRY=G001 world, DATA_TRANSFORMATION=USD, FREQUENCY=M monthly).
  Indicators: PNICK (nickel, LME-based benchmark), PLITH (lithium metal,
  99%, Shanghai Metals Market assessment).

IMPORTANT — what PLITH is: the IMF's lithium series is lithium METAL,
99% battery grade, assessed by Shanghai Metals Market. It is NOT
lithium carbonate. Lithium metal trades at a large multiple of the
carbonate price, so this series is used here for direction, volatility
and co-movement only — never as a carbonate contract reference. The
battery-grade lithium carbonate spot price in China was about
CNY 85,300/t in early December 2026 (Trading Economics), roughly
USD 12,000/t, against USD 132,771/t for IMF lithium metal in
October 2026. See data/SOURCES.md.

No IMF PCPS monthly series exists for cobalt, natural graphite or
manganese (verified 3 Dec 2026: PCOBALT, PMANG and PGRAPHITE return
no data). Annual benchmark prices for cobalt, lithium carbonate and
graphite come from USGS MCS 2026 instead (see
data/raw/annual_prices_raw.csv); manganese's annual price is in USD
per metric ton unit, first published in MCS 2026.

Output: ../data/inputs/bmm__prices_monthly.csv (input of ../data/build_canonical.py), monthly, window 2015-01 to 2026-10.
Run: python -m src.download_data  (from the repo root)
"""

import io
import urllib.request

import pandas as pd

IMF_BASE = "https://api.imf.org/external/sdmx/2.1/data/IMF.RES,PCPS"

# indicator -> (commodity, what it is, unit)
IMF_SERIES = {
    "PNICK": (
        "nickel",
        "Nickel, LME-based benchmark",
        "USD per metric tonne",
    ),
    "PLITH": (
        "lithium_metal",
        "Lithium METAL, 99% battery grade, Shanghai Metals Market assessment — NOT lithium carbonate",
        "USD per metric tonne",
    ),
}

START = "2015-01"
END = "2026-10"


def fetch_imf(indicator):
    """Fetch one IMF PCPS monthly USD series as a (date, price) frame."""
    url = f"{IMF_BASE}/G001.{indicator}.USD.M"
    req = urllib.request.Request(
        url, headers={"Accept": "text/csv", "User-Agent": "Mozilla/5.0"}
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        raw = resp.read().decode("utf-8")
    df = pd.read_csv(io.StringIO(raw), usecols=["TIME_PERIOD", "OBS_VALUE"])
    df["date"] = pd.to_datetime(df["TIME_PERIOD"].str.replace("-M", "-"))
    df = df.rename(columns={"OBS_VALUE": "price"}).drop(columns=["TIME_PERIOD"])
    return df.sort_values("date").reset_index(drop=True)


def main():
    import os

    os.makedirs("data", exist_ok=True)
    start = pd.Timestamp(START)
    end = pd.Timestamp(END)

    frames = []
    for indicator, (name, what, unit) in IMF_SERIES.items():
        df = fetch_imf(indicator)
        full_range = (df["date"].min().date(), df["date"].max().date())
        df = df[(df["date"] >= start) & (df["date"] <= end)].copy()
        df["commodity"] = name
        df["series"] = what
        df["unit"] = unit
        df = df[["date", "commodity", "series", "price", "unit"]]
        frames.append(df)
        print(
            f"{name:14s} n={len(df)} "
            f"full range {full_range[0]}..{full_range[1]} "
            f"window {df['date'].min().date()}..{df['date'].max().date()}"
        )

    out = pd.concat(frames, ignore_index=True).sort_values(["commodity", "date"])
    out.to_csv("../data/inputs/bmm__prices_monthly.csv", index=False)
    print(f"prices_monthly.csv n={len(out)}")


if __name__ == "__main__":
    main()
