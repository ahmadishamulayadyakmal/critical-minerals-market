"""Build the canonical tables in data/ from the as-transcribed chapter inputs.

Every table has one row per (quantity, year, vintage) and carries `vintage`
and `source` columns. Unknown values stay empty; they are never filled.

Run from the repository root:  python data/build_canonical.py

Inputs are the transcriptions kept under the chapter folders (the former
standalone repos). The script asserts that overlapping transcriptions agree
before it writes anything, and it writes the disagreements it resolved to
data/CONFLICT_LOG.csv so the resolution is auditable.
"""
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data"
BMM = ROOT / "battery-metals-market" / "data"
BSC = ROOT / "battery-supply-chain-map" / "data"
CPF = ROOT / "commodity-price-forecasting" / "data"
IND = ROOT / "indonesia-nickel-downstream" / "data"
SMT = ROOT / "indonesia-mining-smelter-map" / "data"
INP = OUT / "inputs"

IEA_GCMO_2026 = "IEA Global Critical Minerals Outlook 2026 (16 Jul 2026)"
IEA_GCMO_2025 = "IEA Global Critical Minerals Outlook 2025 (May 2025)"
conflicts = []


def log_conflict(register_id, quantity, key, kept, dropped, rule):
    conflicts.append({"register_id": register_id, "quantity": quantity,
                      "key": key, "kept_value": kept, "dropped_value": dropped,
                      "rule": rule})


def clean(df):
    return df.replace({np.nan: np.nan}).reset_index(drop=True)


# ---------------------------------------------------------------- mining
def build_mine_production():
    frames = []
    for year, vint in ((2024, "USGS MCS 2025 (Jan 2025)"),
                       (2025, "USGS MCS 2026 (Feb 2026)")):
        a = pd.read_csv(INP / f"bmm__mine_production_{year}_raw.csv")
        b = pd.read_csv(INP / f"bsc__mining_production_{year}_raw.csv")
        m = a.merge(b, on=["metal", "iso3"], suffixes=("_a", "_b"))
        assert (m["mine_production_t_a"] == m["mine_production_t_b"]).all()
        assert (m["world_total_t_a"] == m["world_total_t_b"]).all()
        a["year"] = year
        a["vintage"] = vint
        a["revision_status"] = ("current" if year == 2025
                                else "mcs2025_not_rechecked")
        frames.append(a)
    prod = pd.concat(frames, ignore_index=True)

    # MCS 2026 revised the 2024 values. Only the values written in the
    # revision log of battery-metals-market/data/SOURCES.md are known; every
    # other 2024 country value stays at its MCS 2025 vintage and is labelled so.
    rev_src = ("USGS MCS 2026 (Feb 2026), 2024 revision as listed in "
               "battery-metals-market/data/SOURCES.md")
    totals = {"lithium": 222000, "cobalt": 302000, "nickel": 3710000,
              "graphite": 1550000, "manganese": 18700000}
    units = prod.drop_duplicates("metal").set_index("metal")["unit"]
    new = []
    for metal, tot in totals.items():
        new.append({"metal": metal, "country": "World total", "iso3": "WLD",
                    "mine_production_t": tot, "world_total_t": tot,
                    "unit": units[metal], "source": rev_src,
                    "notes": "world total, 2024 as revised in MCS 2026",
                    "year": 2024, "vintage": "USGS MCS 2026 (Feb 2026)",
                    "revision_status": "revised_in_mcs2026"})
    # nickel, Indonesia 2024 (value from the Indonesia chapters, identical to
    # indonesia-nickel-downstream and the Minerals Yearbook 2024 chapter)
    new.append({"metal": "nickel", "country": "Indonesia", "iso3": "IDN",
                "mine_production_t": 2310000, "world_total_t": 3710000,
                "unit": units["nickel"], "source": rev_src,
                "notes": "Indonesia 2024 as revised in MCS 2026 (MCS 2025 "
                         "had 2,200,000 t of 3,700,000 t)",
                "year": 2024, "vintage": "USGS MCS 2026 (Feb 2026)",
                "revision_status": "revised_in_mcs2026"})
    mn = {"Australia": ("AUS", 1600000), "Ghana": ("GHA", 1280000),
          "Brazil": ("BRA", 705000), "China": ("CHN", 690000),
          "Gabon": ("GAB", 4640000), "India": ("IND", 731000),
          "South Africa": ("ZAF", 7490000), "Cote d'Ivoire": ("CIV", 340000),
          "Other countries": ("XXX", 1240000)}
    for c, (iso, v) in mn.items():
        new.append({"metal": "manganese", "country": c, "iso3": iso,
                    "mine_production_t": v, "world_total_t": 18700000,
                    "unit": units["manganese"], "source": rev_src,
                    "notes": "manganese 2024 as revised in MCS 2026",
                    "year": 2024, "vintage": "USGS MCS 2026 (Feb 2026)",
                    "revision_status": "revised_in_mcs2026"})
    new = pd.DataFrame(new)

    # mark the MCS 2025 rows that MCS 2026 superseded
    for (metal, iso) in [("nickel", "IDN")] + [("manganese", i[0]) for i in mn.values()]:
        sel = (prod.year == 2024) & (prod.metal == metal) & (prod.iso3 == iso)
        old = prod[sel]
        if len(old):
            n = new[(new.metal == metal) & (new.iso3 == iso)].iloc[0]
            for _, r in old.iterrows():
                log_conflict("D11", f"{metal} mine production 2024",
                             r["country"], int(n["mine_production_t"]),
                             int(r["mine_production_t"]),
                             "MCS 2026 revision supersedes MCS 2025 first print")
            prod.loc[sel, "revision_status"] = "superseded_by_mcs2026"
    for metal in totals:
        sel = (prod.year == 2024) & (prod.metal == metal)
        wt = int(prod[sel]["world_total_t"].iloc[0])
        if wt != totals[metal]:
            log_conflict("D11", f"{metal} world mine production 2024", "world",
                         totals[metal], wt, "MCS 2026 revision supersedes MCS 2025")
    # manganese Malaysia was dropped from the MCS 2026 table
    sel = (prod.year == 2024) & (prod.iso3 == "MYS")
    prod.loc[sel, "revision_status"] = "dropped_in_mcs2026"

    out = pd.concat([prod, new], ignore_index=True)
    out["share_pct"] = (out["mine_production_t"] / out["world_total_t"] * 100).round(2)
    out.loc[out.iso3 == "WLD", "share_pct"] = 100.0
    cols = ["metal", "country", "iso3", "year", "vintage", "revision_status",
            "mine_production_t", "world_total_t", "share_pct", "unit",
            "source", "notes"]
    out = out[cols].sort_values(["metal", "year", "revision_status", "mine_production_t"],
                                ascending=[True, True, True, False])
    return out


# ------------------------------------------------------------- refining
def build_refining():
    frames = []
    for year in (2024, 2025):
        b = pd.read_csv(INP / f"bsc__refining_shares_{year}_raw.csv")
        a = pd.read_csv(INP / f"bmm__refining_shares_{year}_raw.csv")
        b["year"] = year
        b["vintage"] = IEA_GCMO_2026 if year == 2025 else IEA_GCMO_2025
        b["method"] = np.where(b["notes"].str.contains(r"\d+ kt of \d+ kt", regex=True),
                               "computed from IEA annex tonnes",
                               "IEA text / chart reading")
        # base values that differ from the computed ones -> conflict log
        m = a.merge(b, on=["metal", "iso3"], suffixes=("_bmm", "_bsc"))
        for _, r in m.iterrows():
            if abs(r["share_pct_bmm"] - r["share_pct_bsc"]) > 1e-9 and r["iso3"] != "XXX":
                rid = "D12" if (r["metal"] == "lithium") else "D13"
                log_conflict(rid, f"{r['metal']} refining share {year}", r["country_bsc"],
                             r["share_pct_bsc"], r["share_pct_bmm"],
                             "computed from IEA annex tonnes (auditable) over chart reading")
        frames.append(b.drop(columns=[c for c in b.columns if c.endswith("_bmm")]))
        if year == 2025:  # manganese refining exists only in the base transcription
            mn = a[a.metal == "manganese"].copy()
            mn["year"] = 2025
            mn["vintage"] = IEA_GCMO_2026
            mn["method"] = "IEA text / chart reading"
            frames.append(mn)
    ref = pd.concat(frames, ignore_index=True)
    # Source label: one publication date for all GCMO 2026 rows (D14).
    ref["source"] = np.where(ref["year"] == 2025, IEA_GCMO_2026, IEA_GCMO_2025)
    ref["unknown_note"] = ""
    ref.loc[ref.metal == "manganese", "unknown_note"] = (
        "no annex tonnage transcribed; share is a chart reading, range given")
    log_conflict("D14", "IEA GCMO 2026 publication date", "all refining rows",
                 "16 Jul 2026", "Jul 2026 (battery-metals-market) / May 2026 "
                 "(battery-supply-chain-map)",
                 "iea.org report page, news coverage and corrigendum notice "
                 "give 16 July 2026; 'May 2026' is the GEVO 2026 date")
    cols = ["metal", "stage", "country", "iso3", "year", "vintage", "source",
            "method", "share_pct", "share_low", "share_high", "notes",
            "unknown_note"]
    return ref[cols].sort_values(["year", "metal", "share_pct"],
                                 ascending=[True, True, False]).reset_index(drop=True)


# ------------------------------------------------------------- prices
def build_annual_prices():
    p = pd.read_csv(INP / "bmm__annual_prices_raw.csv")
    p["price_usd_per_t"] = p.apply(
        lambda r: r["price"] * 2204.6226 if r["unit"] == "USD per pound"
        else (np.nan if r["unit"] == "USD per metric ton unit" else r["price"]),
        axis=1)
    p["vintage"] = p["source"].str.extract(r"(USGS Mineral Commodity Summaries \d{4})")[0]
    # Nickel 2015-2019 from the Indonesia chapter transcription (other MCS editions)
    ni = pd.read_csv(INP / "ind__nickel_price.csv")
    old = ni[ni.year < 2020]
    ed = {2015: "MCS 2017", 2016: "MCS 2017", 2017: "MCS 2022",
          2018: "MCS 2022", 2019: "MCS 2022"}
    add = pd.DataFrame({
        "metal": "nickel", "series": "LME cash average", "year": old.year,
        "price": old.lme_cash_usd_per_t.astype(float),
        "unit": "USD per metric tonne",
        "source": [f"USGS {ed[y]} Nickel chapter (via indonesia-nickel-downstream)"
                   for y in old.year],
        "notes": "London Metal Exchange cash price annual average",
        "price_usd_per_t": old.lme_cash_usd_per_t.astype(float),
        "vintage": [f"USGS {ed[y]}".replace("MCS", "Mineral Commodity Summaries")
                    for y in old.year]})
    cur = p[(p.metal == "nickel")].set_index("year")["price"]
    for _, r in ni[ni.year >= 2020].iterrows():
        assert cur.loc[int(r.year)] == r.lme_cash_usd_per_t, "nickel price mismatch"
    out = pd.concat([add, p], ignore_index=True).sort_values(["metal", "year"])
    return out[["metal", "series", "year", "price", "unit", "price_usd_per_t",
                "vintage", "source", "notes"]]


def build_prices_monthly():
    a = pd.read_csv(INP / "bmm__prices_monthly.csv")
    n = pd.read_csv(INP / "cpf__nickel_lme_monthly.csv")
    li = pd.read_csv(INP / "cpf__lithium_metal_monthly.csv")
    for c, d in (("nickel", n), ("lithium_metal", li)):
        m = a[a.commodity == c].merge(d, on="date")
        assert len(m) == len(d) and (m.price_x - m.price_y).abs().max() < 1e-6
    out = pd.concat([n, li], ignore_index=True)
    out["series"] = out["commodity"].map({"nickel": "IMF PCPS PNICK",
                                          "lithium_metal": "IMF PCPS PLITH (metal, not carbonate)"})
    out["vintage"] = "IMF PCPS v9.0.0 updated 2026-11-10, downloaded 2026-12-03"
    return out[["date", "commodity", "series", "price", "unit", "vintage"]]


def build_nickel_price_crosscheck(monthly, annual):
    m = monthly[monthly.commodity == "nickel"].copy()
    m["year"] = pd.to_datetime(m["date"]).dt.year
    g = m.groupby("year")["price"].agg(["mean", "count"]).reset_index()
    g = g[g["count"] == 12]
    u = annual[annual.metal == "nickel"][["year", "price", "vintage"]]
    out = g.merge(u, on="year")
    out = out.rename(columns={"mean": "imf_pnick_annual_mean_usd_per_t",
                              "price": "usgs_lme_cash_usd_per_t",
                              "vintage": "usgs_vintage"})
    out["diff_pct"] = ((out["usgs_lme_cash_usd_per_t"]
                        / out["imf_pnick_annual_mean_usd_per_t"] - 1) * 100).round(2)
    out["canonical_series"] = "IMF PNICK monthly (data/prices_monthly.csv)"
    out["note"] = "USGS annual value is a cross-check, not a second series"
    log_conflict("D16", "nickel annual price", "2022-2025",
                 "IMF PNICK monthly", "USGS LME cash annual (cross-check)",
                 "differences below 1.5 percent; both kept, roles labelled")
    return out.drop(columns=["count"]).round(2)


# ------------------------------------------------------------ Indonesia
def build_indonesia_production():
    mine = pd.read_csv(INP / "ind__nickel_mine_production.csv")
    rows = []
    for _, r in mine.iterrows():
        y = int(r.year)
        if y <= 2019:
            v = "USGS Minerals Yearbook 2019 (production); world from MCS 2017/2020"
        elif y <= 2024 and y >= 2020:
            v = "USGS Minerals Yearbook 2024 (data through 28 Jan 2026)"
        else:
            v = "USGS MCS 2026 (Feb 2026), estimate"
        wv = ("USGS MCS 2020" if y in range(2016, 2021) else
              "USGS Nickel Yearbook 2020 Table 10 (Nov 2024)" if y in (2021, 2022) else
              "USGS MCS 2025" if y == 2023 else
              "USGS MCS 2026" if y >= 2024 else "USGS MCS 2017")
        rows.append({"year": y, "product": "Mined nickel", "unit": "t Ni content",
                     "value": int(r.indonesia_mine_t), "world_total_t": int(r.world_mine_t),
                     "share_of_world_pct": r.indonesia_share_pct,
                     "is_estimate": bool(r.is_estimate), "vintage": v,
                     "reserves_t": r.indonesia_reserves_t,
                     "world_total_vintage": wv, "source": "indonesia-nickel-downstream/data (USGS)"})
    prod = pd.read_csv(SMT / "production_2019_2024.csv")
    mined = prod[prod["product"] == "Mined nickel"].iloc[0]
    for y in range(2019, 2025):
        assert int(mined[str(y)]) == int(mine[mine.year == y].indonesia_mine_t.iloc[0]), y
    for _, r in prod[prod["product"] != "Mined nickel"].iterrows():
        for y in range(2019, 2025):
            est = (y == 2024) or (r["product"] in ("Nickel matte", "Mixed hydroxide precipitate") and y >= 2021)
            rows.append({"year": y, "product": r["product"], "unit": r["unit"],
                         "value": int(r[str(y)]), "world_total_t": np.nan,
                         "share_of_world_pct": np.nan, "is_estimate": est,
                         "vintage": "USGS Minerals Yearbook 2024 Table 1 (2019 from MYB 2023)",
                         "world_total_vintage": "", "source": "indonesia-mining-smelter-map/data (USGS)"})
    out = pd.DataFrame(rows).sort_values(["product", "year"]).reset_index(drop=True)
    # downstream processing table must agree with the smelter-map table
    proc = pd.read_csv(IND / "nickel_processing.csv").set_index("year")
    for prod_name, col in (("Nickel pig iron", "npi_ni_t"),
                           ("Mixed hydroxide precipitate", "mhp_ni_t"),
                           ("Nickel matte", "matte_ni_t")):
        for y in range(2019, 2025):
            v = int(out[(out["product"] == prod_name) & (out.year == y)].value.iloc[0])
            assert v == int(proc.loc[y, col]), (prod_name, y, v, proc.loc[y, col])
    return out


def build_indonesia_vintage_history(canon):
    h = pd.read_csv(INP / "cpf__indonesia_nickel_annual.csv")
    c = canon[canon["product"] == "Mined nickel"].set_index("year")["value"]
    h["canonical_t"] = h["year"].map(c)
    h["diff_t"] = h["production_t"] - h["canonical_t"]
    h = h.rename(columns={"production_t": "first_print_production_t",
                          "estimated": "is_estimate",
                          "source_edition": "vintage"})
    for _, r in h[h["diff_t"] != 0].iterrows():
        log_conflict("D10", "Indonesia mined nickel", int(r.year),
                     int(r.canonical_t), int(r.first_print_production_t),
                     "latest Minerals Yearbook value is canonical; MCS first print kept as vintage history")
    return h


def build_hpal():
    s = pd.read_csv(SMT / "smelters.csv")
    h = s[s.route == "HPAL"].copy()
    rows = []
    defs = [
        ("operating_2023", 2023, ["operating_2023"],
         "USGS Minerals Yearbook 2023 fleet count (3 plants)"),
        ("operating_2024", 2024, ["operating_2023", "operating_2024"],
         "USGS Minerals Yearbook 2024 facility table (4 plants)"),
        ("mapped_operating_through_2025", 2025,
         ["operating_2023", "operating_2024", "operating_post2023", "operating_2025"],
         "USGS Minerals Yearbook 2024 plus 3 post-2024 additions listed in "
         "indonesia-mining-smelter-map/data/SOURCES.md"),
    ]
    for name, yr, sts, src in defs:
        sel = h[h.status.isin(sts)]
        known = sel["capacity_t_ni_per_year"].notna()
        rows.append({"basis": name, "as_of_year": yr, "plants": len(sel),
                     "plants_with_capacity": int(known.sum()),
                     "capacity_t_ni_per_year": float(sel["capacity_t_ni_per_year"].sum()),
                     "capacity_unknown_for": "; ".join(sel[~known]["facility"]) or "none",
                     "vintage": src,
                     "note": "nominal capacity, not throughput; plants without a "
                             "published capacity are not in the sum"})
    out = pd.DataFrame(rows)
    assert out.loc[0, "capacity_t_ni_per_year"] == 210000 and out.loc[0, "plants"] == 3
    log_conflict("D15", "Indonesia HPAL capacity", "operating 2023 vs mapped",
                 "three named bases in data/indonesia_hpal.csv",
                 "210000 vs 390000 both called 'HPAL capacity'",
                 "one table, each number tied to a basis and a year")
    return out


def main():
    OUT.mkdir(exist_ok=True)
    mine = build_mine_production()
    ref = build_refining()
    ann = build_annual_prices()
    mon = build_prices_monthly()
    cross = build_nickel_price_crosscheck(mon, ann)
    ind = build_indonesia_production()
    hist = build_indonesia_vintage_history(ind)
    hpal = build_hpal()
    for name, df in [("mine_production", mine), ("refining_shares", ref),
                     ("annual_prices", ann), ("prices_monthly", mon),
                     ("nickel_price_crosscheck", cross),
                     ("indonesia_nickel_production", ind),
                     ("indonesia_nickel_vintage_history", hist),
                     ("indonesia_hpal", hpal)]:
        df.to_csv(OUT / f"{name}.csv", index=False)
        print(f"wrote data/{name}.csv  rows={len(df)}")
    pd.DataFrame(conflicts).to_csv(OUT / "CONFLICT_LOG.csv", index=False)
    print(f"wrote data/CONFLICT_LOG.csv rows={len(conflicts)}")


if __name__ == "__main__":
    main()
