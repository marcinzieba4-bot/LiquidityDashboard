"""Build the Net Liquidity dashboard page.

    python3 build.py            # fetch FRED, write dist/index.html and dist/data.json

Net liquidity = Fed total assets (WALCL) - Treasury General Account (WDTGAL, Wednesday level)
                - overnight reverse repos with others (WLRRAL - WLRRAFOIAL).
All three are H.4.1 Wednesday levels. They are forward-filled onto business days so
that the moving averages (100/150/200) are counted in trading days. The regime logic
itself lives in template.html (JavaScript), so the page can switch smoother.

No API key is needed: the series come from FRED's public CSV endpoint, Bitcoin since
9 September 2024 from Coinbase's public daily candles (see bitcoin()).
"""
import io
import json
import os
import subprocess
import sys
import time
import urllib.request
from datetime import datetime, timedelta, timezone

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
START = "2015-06-01"          # enough history for a 200-day average by 2017
URL = "https://fred.stlouisfed.org/graph/fredgraph.csv?id={}&cosd=" + START

WEEKLY = {                    # H.4.1 Wednesday levels, $ million
    "assets": "WALCL", "tga": "WDTGAL", "rrp_all": "WLRRAL", "rrp_foreign": "WLRRAFOIAL",
    "treasuries": "TREAST", "mbs": "WSHOMCB", "bills": "WSHOBL", "reserves": "WRBWFRBL",
    "currency": "WCURCIR",
}
DAILY = {"spx": "SP500", "ff_upper": "DFEDTARU", "y10": "DGS10",
         "y2": "DGS2", "sofr": "SOFR", "iorb": "IORB"}


def fred(series):
    cache = os.path.join(HERE, ".cache", series + ".csv")
    if "--cached" in sys.argv and os.path.exists(cache):
        raw = open(cache).read()
    else:
        raw = ""
        for attempt in range(5):                      # FRED drops connections now and then
            try:                                      # curl first: it follows the system proxy settings
                raw = subprocess.run(["curl", "-sS", "--fail", "-m", "90", URL.format(series)],
                                     capture_output=True, text=True, check=True).stdout
            except Exception:
                try:
                    req = urllib.request.Request(URL.format(series), headers={"User-Agent": "liquidity-dashboard"})
                    raw = urllib.request.urlopen(req, timeout=90).read().decode()
                except Exception:
                    raw = ""
            if raw.startswith("observation_date"):
                break
            time.sleep(3 * (attempt + 1))
        assert raw.startswith("observation_date"), "FRED download failed for " + series
        os.makedirs(os.path.dirname(cache), exist_ok=True)
        open(cache, "w").write(raw)
    d = pd.read_csv(io.StringIO(raw), na_values=".")
    d.columns = ["d", "v"]
    return pd.Series(d.v.astype(float).values, index=pd.to_datetime(d.d)).dropna()


BTC_FROM = "2024-09-09"
CANDLES = "https://api.exchange.coinbase.com/products/BTC-USD/candles?granularity=86400&start={}&end={}"


def bitcoin():
    """Bitcoin's price at the end of each day (UTC). FRED's CBBTCUSD gave each day the close of the NEXT day from
    9 September 2024 to 3 November 2025 and again from 4 December 2026, so from BTC_FROM on the closes come from
    Coinbase, which is also FRED's source. Before that date the two agree (typical difference 0.05% or less).
    The archive uses the same cut."""
    cache = os.path.join(HERE, ".cache", "coinbase_btc.json")
    if "--cached" in sys.argv and os.path.exists(cache):
        close = json.load(open(cache))
    else:
        close, a = {}, datetime.fromisoformat(BTC_FROM).date()
        last = datetime.now(timezone.utc).date() - timedelta(days=1)       # today's candle is not finished
        while a <= last:
            b = min(a + timedelta(days=289), last)                         # at most 300 candles a call
            rows = None
            for attempt in range(5):
                try:
                    rows = json.loads(subprocess.run(["curl", "-sS", "--fail", "-m", "60", CANDLES.format(a, b)],
                                                     capture_output=True, text=True, check=True).stdout)
                    break
                except Exception:
                    time.sleep(3 * (attempt + 1))
            assert rows, "Coinbase download failed"
            for t, _low, _high, _open, c, _volume in rows:
                close[datetime.fromtimestamp(t, timezone.utc).strftime("%Y-%m-%d")] = c
            a = b + timedelta(days=1)
        os.makedirs(os.path.dirname(cache), exist_ok=True)
        json.dump(close, open(cache, "w"))
    cb = pd.Series(close, dtype=float)
    cb.index = pd.to_datetime(cb.index)
    cb = cb.sort_index()
    assert len(cb) == (cb.index[-1] - cb.index[0]).days + 1, "Coinbase: a day is missing"
    old = fred("CBBTCUSD")
    return pd.concat([old[old.index < BTC_FROM], cb])


DTS = ("https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/dts/operating_cash_balance"
       "?filter=record_date:gt:{}&fields=record_date,account_type,open_today_bal&page%5Bsize%5D=500")


def nowcast(asof, last_rrp):
    """Daily estimate for the days after the last H.4.1: Treasury cash from the Daily Treasury Statement
    (closing balance) and ON RRP from the New York Fed (FRED RRPONTSYD). Returns ([], [], []) on failure."""
    try:
        raw = subprocess.run(["curl", "-sS", "--fail", "-m", "90", DTS.format(asof.strftime("%Y-%m-%d"))],
                             capture_output=True, text=True, check=True).stdout
        tga = {r["record_date"]: float(r["open_today_bal"]) / 1e6 for r in json.loads(raw)["data"]
               if "Closing Balance" in r["account_type"]}
        rrp = fred("RRPONTSYD") / 1e3                                   # $bn -> $tn
    except Exception as e:                                             # the page still builds from the H.4.1
        print("no daily estimate:", e)
        return [], [], []
    dates = sorted(tga)
    r = [float(rrp[:d].iloc[-1]) if len(rrp[:d]) else last_rrp for d in dates]
    return dates, [round(tga[d], 4) for d in dates], [round(x, 4) for x in r]


def main():
    w = pd.DataFrame({k: fred(v) for k, v in WEEKLY.items()}).dropna(subset=["assets", "tga", "rrp_all"]) / 1e6  # $tn
    w["rrp"] = w.rrp_all - w.rrp_foreign.fillna(0)
    w["sec"] = w.treasuries + w.mbs                 # securities held outright (Treasuries + MBS)
    w["other"] = w.assets - w.sec                   # lending, repo, swaps, agency debt, premiums, other
    w["nl"] = w.assets - w.tga - w.rrp

    n_dates, n_tga, n_rrp = nowcast(w.index[-1], float(w.rrp.iloc[-1]))
    days = pd.bdate_range(w.index[0], n_dates[-1] if n_dates else w.index[-1])
    dly = pd.DataFrame({**{k: fred(v) for k, v in DAILY.items()}, "btc": bitcoin()})
    dly = dly.reindex(dly.index.union(days)).ffill().reindex(days)

    def arr(s, nd):
        return [None if (isinstance(x, float) and np.isnan(x)) else round(float(x), nd) for x in s]

    data = {
        "built": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
        "asof": w.index[-1].strftime("%Y-%m-%d"),
        "weeks": [d.strftime("%Y-%m-%d") for d in w.index],
        "w": {k: arr(w[k], 4) for k in ["assets", "tga", "rrp", "rrp_foreign", "sec", "other", "nl",
                                         "treasuries", "mbs", "bills", "reserves", "currency"]},
        "now": {"dates": n_dates, "tga": n_tga, "rrp": n_rrp},
        "day0": days[0].strftime("%Y-%m-%d"),
        "days": [d.strftime("%Y-%m-%d") for d in days],
        "d": {"spx": arr(dly.spx, 2), "btc": arr(dly.btc, 0), "ff": arr(dly.ff_upper, 2), "y10": arr(dly.y10, 2),
              "y2": arr(dly.y2, 2), "sofr": arr(dly.sofr, 2), "iorb": arr(dly.iorb, 2)},
    }
    os.makedirs(os.path.join(HERE, "dist"), exist_ok=True)
    blob = json.dumps(data, separators=(",", ":"))
    open(os.path.join(HERE, "dist", "data.json"), "w").write(blob)
    html = open(os.path.join(HERE, "template.html")).read()
    assert html.count("/*__DATA__*/") == 1
    open(os.path.join(HERE, "dist", "index.html"), "w").write(html.replace("/*__DATA__*/", blob))
    print("built dist/index.html | H.4.1 to", data["asof"], "| net liquidity $%.3ftn" % w.nl.iloc[-1],
          "|", len(blob) // 1024, "KB data")


if __name__ == "__main__":
    main()
