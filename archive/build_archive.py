"""Build point-in-time editions of the Net Liquidity dashboard.

    python3 archive/build_archive.py 2019          # writes archive/2019/*.html, archive/2019/index.html and dist/archive.html

Each edition is the live page as it would have been written on the evening of an H.4.1 release: the same
layout and the same regime model, fed only with data and facts already published that evening.

  data/h41_first_print.csv   H.4.1 Wednesday levels as first printed, with the release date of each week
  data/market.csv            daily S&P 500, Bitcoin, fed funds, IOER, SOFR and Treasury yields
  notes_<year>.py            facts (with publication date and link), commentary blocks, outside views, calendar

The build stops if anything on a page was not known on its date: see check() and Edition.cite().
"""
import html
import importlib
import json
import os
import re
import sys
from datetime import date, timedelta

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
START = "2014-01-01"                   # first day shown; data starts earlier so the averages are warm
BAND, K, SMAS = 0.25, 20, (100, 150, 200)   # the live dashboard's rule
MON = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
LONG = "January February March April May June July August September October November December".split()


# ---------- formatting ----------
def day(s, year=True, names=MON):
    y, m, d = map(int, str(s)[:10].split("-"))
    return f"{d} {names[m - 1]}" + (f" {y}" if year else "")


def tn(v, n=2):
    return f"${v:.{n}f}tn"


def bn(v, sign=True):                  # $tn in, $bn out
    r = round(abs(v) * 1000)
    return (("+" if v >= 0 else "−") if sign and r else "") + (f"${r:,}bn")


def pct(v, n=0):
    if n == 2 and round(abs(v) * 100, n) == 0:
        return "0.00%"
    return ("+" if v >= 0 else "−") + f"{abs(v) * 100:.{n}f}%"


def bp(v):
    r = round(v)
    return ("+" if r > 0 else "−" if r < 0 else "") + f"{abs(r)}bp"


# ---------- data ----------
def load():
    h = pd.read_csv(os.path.join(HERE, "data", "h41_first_print.csv"), index_col="week")
    c = [x for x in h.columns if x != "release"]
    h[c] = h[c] / 1e6                                                  # $ million -> $tn
    h["rrp"] = h.rrp_all - h.rrp_foreign
    h["sec"] = h.treasuries + h.mbs
    h["other"] = h.assets - h.sec
    h["nl"] = h.assets - h.tga - h.rrp
    return h, pd.read_csv(os.path.join(HERE, "data", "market.csv"), index_col="date")


def grid(a, b):
    return pd.bdate_range(a, b).strftime("%Y-%m-%d")


def regime(nl, n):
    """Same rule as the page's JavaScript: direction of the n-day average, confirmed by the hurdle."""
    ma = nl.rolling(n).mean()
    chg = (ma / ma.shift(K) - 1) * 100
    st = pd.Series(np.where(chg > BAND, 1.0, np.where(chg < -BAND, -1.0, np.nan)), nl.index).ffill()
    last = st.iloc[-1]
    other = st[st != last]
    return {"up": last > 0, "since": nl.index[nl.index.get_loc(other.index[-1]) + 1], "ma": ma.iloc[-1], "chg": chg.iloc[-1]}


# ---------- one edition ----------
class Edition:
    def __init__(self, pub, h, m, notes):
        self.pub, self.notes = pub, notes
        self.h = h[h.release <= pub]                                   # only what had been released
        self.asof = self.h.index[-1]
        assert self.h.release.iloc[-1] == pub, f"{pub}: no H.4.1 was released on this date"
        self.m = m[:self.asof]                                         # prices to Wednesday's close
        self.days = grid(self.h.index[0], self.asof)
        self.nl = self.h.nl.reindex(self.days).ffill()
        self.reg = {n: regime(self.nl, n) for n in SMAS}
        self.used = {}                                                 # facts cited on this page
        self.flow = self._flow()
        self.v = self._values()

    # known-on lookups -------------------------------------------------
    def latest(self, items):
        """The most recent item already known on the edition date: items are (known_on, value)."""
        ok = [x for x in items if x[0] <= self.pub]
        return max(ok, key=lambda x: x[0])[1] if ok else None

    def cite(self, text):
        """Fill {values}, check and strip [[fact]] tags."""
        def fact(mm):
            for f in mm.group(1).split(","):
                known, label, url = self.notes.FACTS[f.strip()]
                if known > self.pub:
                    raise SystemExit(f"LOOK-AHEAD: edition {self.pub} cites '{f}', published {known}")
                self.used[f.strip()] = (known, label, url)
            return ""
        text = re.sub(r"\{(\w+)\}", lambda mm: str(self.v[mm.group(1)]), text)
        return re.sub(r"\s*\[\[([\w, ]+)\]\]", fact, text).replace("S&P", "S&amp;P")

    def block(self, name):
        b = self.latest(self.notes.BLOCKS[name])
        assert b is not None, f"{self.pub}: no text for '{name}' yet"
        return self.cite(b) if isinstance(b, str) else [self.cite(x) for x in b]

    # numbers ----------------------------------------------------------
    def _flow(self):
        """Scheduled flows to the next quarter-end at least 14 days away: Treasury's published cash target,
        runoff at the published caps (or bill purchases at the published pace, a negative cap), ON RRP back to its
        13-week median. Repo loans to dealers stay at today's size. A year in which the Fed announced its purchases one
        week at a time lists them by day in BUYS (known, day, $bn): only what was already announced is counted."""
        a = date.fromisoformat(self.asof)
        q = min(t for k, t, _ in self.notes.CASH_TARGETS
                if k <= self.pub and (date.fromisoformat(t) - date.fromisoformat(self.pub)).days >= 14)
        target = self.latest([(k, x) for k, t, x in self.notes.CASH_TARGETS if t == q]) / 1000
        end = date.fromisoformat(q)
        wed = end - timedelta(days=(end.weekday() - 2) % 7)            # last H.4.1 Wednesday of the quarter
        caps = [(s, c) for k, s, c in self.notes.CAPS if k <= self.pub]  # (known, from, $bn a month): the plan as published by then
        run, d = 0.0, a + timedelta(days=1)
        while d <= wed:
            cap = max((s, c) for s, c in caps if s <= d.isoformat())[1]
            n = ((d.replace(day=28) + timedelta(days=4)).replace(day=1) - d.replace(day=1)).days
            run += cap / n
            d += timedelta(days=1)
        run -= sum(x for k, on, x in getattr(self.notes, "BUYS", []) if k <= self.pub and self.asof < on <= wed.isoformat())
        run /= 1000
        r = self.h.iloc[-1]
        rrp = float(self.h.rrp.iloc[-13:].median())
        nl = r.assets - run - target - rrp
        ahead = grid(self.asof, wed)[1:]
        path = pd.Series(np.linspace(self.nl.iloc[-1], nl, len(ahead) + 1)[1:], ahead)
        end_reg = regime(pd.concat([self.nl, path]), 100)
        return {"q": q, "wed": wed.isoformat(), "target": target, "run": run, "rrp": rrp, "nl": nl, "dnl": nl - r.nl,
                "dtga": target - r.tga, "drrp": rrp - r.rrp, "weeks": round((wed - a).days / 7), "reg": end_reg}

    def _values(self):
        h, m, r, v = self.h, self.m, self.h.iloc[-1], {}
        for k in ("nl", "assets", "tga", "rrp", "reserves", "sec", "treasuries", "mbs", "other", "repo", "bills"):
            x = h[k]
            v[k] = tn(x.iloc[-1]) if x.iloc[-1] >= 1 else bn(x.iloc[-1], False)
            v[k + "3"] = tn(x.iloc[-1], 3)
            for w in (1, 2, 13, 26, 52):
                c = x.iloc[-1] - x.iloc[-1 - w]
                v[f"{k}_{w}w"], v[f"{k}_{w}w_abs"] = bn(c), bn(c, False)
            v[k + "_qt"] = bn(x.iloc[-1] - x[:"2017-10-04"].iloc[-1], False)   # since runoff began
        v["assets_lo"] = bn(r.assets - h.assets.iloc[-53:].min(), False)          # above the low of the last year
        v["rrp_left"] = v["rrp"] if v["rrp"] != "$0bn" else "almost nothing"
        v["rrp_med"] = bn(h.rrp.iloc[-13:].median(), False)
        v["res_pct"] = f"{(1 - r.reserves / h.reserves[START:].max()) * 100:.0f}%"
        last = lambda s: m[s].dropna()
        for k in ("y10", "y2"):
            v[k] = f"{last(k).iloc[-1]:.2f}%"
        v["y10_13w"] = bp((last("y10").iloc[-1] - last("y10").iloc[-64]) * 100)
        v["curve"] = f"{(last('y10').iloc[-1] - last('y2').iloc[-1]) * 100:.0f}bp".replace("-", "−")
        s = last("spx")
        hi = s.iloc[-252:]
        v["spx"] = f"{s.iloc[-1]:,.0f}"
        v["spx_hi"], v["spx_hi_date"] = f"{hi.max():,.0f}", day(hi.idxmax(), False)
        v["spx_dd"] = f"{abs(s.iloc[-1] / hi.max() - 1) * 100:.0f}%"
        v["spx_2w"], v["spx_13w"] = pct(s.iloc[-1] / s.iloc[-11] - 1, 1), pct(s.iloc[-1] / s.iloc[-64] - 1, 1)
        b = last("btc")
        v["btc"], v["btc_dd"] = f"${b.iloc[-1]:,.0f}", f"{abs(b.iloc[-1] / b.max() - 1) * 100:.0f}%"
        v["btc_2w"], v["btc_13w"] = pct(b.iloc[-1] / b.iloc[-11] - 1), pct(b.iloc[-1] / b.iloc[-66] - 1)
        ei = ((m.effr - m.ioer) * 100).dropna()
        v["ei"], v["ei_old"] = bp(ei.iloc[-10:].mean()), bp(ei.iloc[-75:-55].mean())
        v["ei_abs"], v["ei_old_abs"] = v["ei"].lstrip("−+"), v["ei_old"].lstrip("−+")
        so = ((m.sofr - m.ioer) * 100).dropna()
        v["si"] = bp(so.iloc[-10:].mean()) if len(so) else "n/a"
        v["ff_hi"], v["ioer"], v["effr"] = f"{last('ff_upper').iloc[-1]:.2f}%", f"{last('ioer').iloc[-1]:.2f}%", f"{last('effr').iloc[-1]:.2f}%"
        lend = os.path.join(HERE, "data", "h41_lending.csv")             # loans, swap lines, credit facilities (from Dec 2019)
        lend = pd.read_csv(lend, index_col="week") / 1e6
        if self.asof in lend.index:
            v.update({k: bn(x, False) for k, x in lend.loc[self.asof].dropna().items()})
            two = lend.shift(2).loc[self.asof]
            v["swaps_2w_abs"] = "n/a" if pd.isna(two.swaps) else bn(lend.swaps[self.asof] - two.swaps, False)
        v["nl_from_peak"] = bn(h.nl.iloc[-1] - h.nl.iloc[-53:].max(), False)
        n = self.reg
        v["agree"] = len({x["up"] for x in n.values()}) == 1
        for k, x in n.items():
            v[f"s{k}"], v[f"s{k}_since"], v[f"s{k}_chg"] = "UP" if x["up"] else "DOWN", day(x["since"]), pct(x["chg"] / 100, 2)
        v["s100_chg_abs"] = v["s100_chg"].lstrip("−+")
        f = self.flow
        v["q_end"] = "end-" + LONG[int(f["q"][5:7]) - 1]
        v["target"], v["f_tga"], v["f_run"] = bn(f["target"], False), bn(f["dtga"], False), bn(f["run"], False)
        v["f_weeks"] = f["weeks"]
        v["f_nl"], v["f_dnl"], v["f_dnl_abs"] = tn(f["nl"]), bn(f["dnl"]), bn(f["dnl"], False)
        d, a = date.fromisoformat(self.asof), self.asof
        v["asof"], v["pub"], v["mkt"] = day(a, False), day(self.pub), day(self.m.y10.last_valid_index(), self.m.y10.last_valid_index()[:4] != self.pub[:4])
        c = self.latest(self.notes.PCE)
        v.update(pce=c[0] + "%", core=c[1] + "%", pce_m=c[2], urate=self.latest(self.notes.UNEMPLOYMENT) + "%")
        return v

    # mechanical calls ---------------------------------------------------
    @property
    def tilt(self):
        ups = sum(x["up"] for x in self.reg.values())
        return {3: "above neutral", 0: "below neutral"}.get(ups, "neutral")

    def use_now(self, extra):
        r = self.reg
        head = "UP" if r[100]["up"] else "DOWN"
        behind = [str(n) for n in SMAS if r[n]["up"] != r[100]["up"]]
        if self.tilt == "above neutral":
            t = "Now: UP on all three averages.</b> The rule says <b>above-neutral size</b> in liquidity-sensitive positions (crypto beta, long-duration growth)."
        elif self.tilt == "below neutral":
            t = "Now: DOWN on all three averages.</b> The rule says <b>below-neutral size</b> in liquidity-sensitive positions (crypto beta, long-duration growth), and no paying up for a rally that liquidity does not support."
        else:
            t = f"Now: {head} on the 100-day average, but the three do not agree</b> (SMA {' and '.join(behind)} still {'DOWN' if r[100]['up'] else 'UP'}). The rule says <b>neutral size</b> in liquidity-sensitive positions (crypto beta, long-duration growth) until they line up."
        return "<b>" + t + " " + self.cite(extra)

    def use_shape(self, extra):
        f, v = self.flow, self.v
        verb = "drains" if f["dtga"] > 0 else "adds"
        rrp = (f" The ON RRP going back to its 13-week median {'drains' if f['drrp'] > 0 else 'adds'} {bn(f['drrp'], False)}." if abs(f["drrp"]) >= .0095 else "")
        now, then = self.reg[100]["up"], f["reg"]["up"]
        chg = f["reg"]["chg"]
        thin = ", inside the hurdle" if now == then and abs(chg) < BAND else ", so already fading again" if now != then and (chg > 0) != then else ""
        out = (f"the 100-day regime would {'stay' if now == then else 'turn'} <b>{'UP' if then else 'DOWN'}</b>{'' if now == then or not thin else ' on the way'}"
               f" (average {pct(chg / 100, 2)} over its last {K} days{thin})")
        own = self.latest(getattr(self.notes, "FED_FLOW", []))
        fed = (self.cite(own) if own else f"Runoff at the caps takes up to {v['f_run']} more." if f["run"] >= .0005 else "The runoff is over, so Fed assets are taken as flat." if f["run"] > -.0005 else
               f"Bill purchases at the announced pace add about {v['f_run']}; repo loans are taken as staying at {v['repo']}.")
        return (f"<b>The next {f['weeks']} weeks have a known shape.</b> Treasury aims for {v['target']} of cash at {v['q_end']} against {v['tga']} now, which {verb} {v['f_tga']}. "
                f"{fed}{rrp} On those flows alone net liquidity would be about <b>{v['f_nl']}</b> by {v['q_end']} ({v['f_dnl']}), and {out}. " + self.cite(extra))

    # page -----------------------------------------------------------------
    def calendar(self):
        out, seen = [], {}
        end = (date.fromisoformat(self.pub) + timedelta(days=105)).isoformat()
        for e in self.notes.EVENTS:
            if e["known"] <= self.pub <= e.get("until", "9999") and self.pub < e["on"] <= end and (e["key"] not in seen or seen[e["key"]]["known"] < e["known"]):
                seen[e["key"]] = e
        for q in sorted({t for k, t, _ in self.notes.CASH_TARGETS if k <= self.pub < t <= end}):
            x = self.latest([(k, x) for k, t, x in self.notes.CASH_TARGETS if t == q]) / 1000
            gap = x - self.h.tga.iloc[-1]
            seen["q" + q] = {"on": q, "title": f"Treasury's cash target: {bn(x, False)}", "dir": "▼" if gap > .005 else "▲" if gap < -.005 else "↕",
                             "text": self.notes.QUARTER_END_NOTE.format(gap=bn(gap, False), above="above" if gap > 0 else "below")}
        rows = sorted(seen.values(), key=lambda e: e["on"])[:9]
        for e in rows:
            out.append((e.get("label") or day(e["on"], e["on"][:4] != self.pub[:4]), self.cite(e["title"]), self.cite(e["text"]), e["dir"]))
        out.append(tuple(["Any time"] + self.block("anytime")))
        self.scheduled = {e["on"] for e in rows}
        c = {"▲": "posv", "▼": "negv"}
        return "".join(f'<li><b>{a}</b><div><b>{b}</b> <span class="eff {c.get(d, "")}">{d}</span><br><span>{t}</span></div></li>' for a, b, t, d in out)

    def views(self):
        tags = {"Official": " o", "Unconfirmed": " r"}
        out = ""
        for box, title in (("street", "Fed and street forecasts"), ("independent", "Independent analysts"), ("rumour", "Speculation and rumours")):
            items = [x for x in self.notes.VIEWS if x["box"] == box and x["known"] <= self.pub <= x["until"]]
            items = sorted(items, key=lambda x: x["known"], reverse=True)[:4]
            li = ""
            for x in items:
                arrow = "".join(f'<span class="tag2 {"up" if a.startswith("▲") else "dn"}">{a}</span>' for a in x.get("dir", []))
                li += (f'<li><span class="tag2{tags.get(x["tag"], "")}">{x["tag"]}</span>{arrow}<b>{x["who"]}, {x["when"] or day(x["known"])}.</b> '
                       f'{self.cite(x["text"])} <a href="{html.escape(x["url"])}">Source</a></li>')
            out += f'<div class="view"><h3>{title}</h3><ul>{li or "<li>Nothing dated within the last few weeks that we could verify.</li>"}</ul></div>'
        li = "".join(f"<li>{x}</li>" for x in self.block("agree"))
        return out + f'<div class="view" style="background:var(--gold-soft)"><h3>Where they agree, where they differ, and what it does to our view</h3><ul>{li}</ul></div>'

    def cards(self):
        out = ""
        for name, title, colour, key in (("fed", "Fed assets", "sec", "assets"), ("tga", "Treasury cash (TGA)", "tga", "tga3"),
                                         ("rrp", "ON RRP", "rrp", "rrp"), ("reserves", "Reserves and funding stress", "oth", "reserves")):
            *body, direction = self.block(name)
            out += (f'<div class="card"><div class="hd"><b><i class="dot" style="background:var(--c-{colour})"></i>{title}</b><span>{self.v[key]}</span></div>'
                    + "".join(f"<p>{p}</p>" for p in body) + f'<p class="dir">{direction}</p></div>')
        return out

    def data(self):
        h, m = self.h, self.m
        dly = m.reindex(m.index.union(self.days)).ffill().reindex(self.days)
        arr = lambda s, n: [None if pd.isna(x) else round(float(x), n) for x in s]
        return {"edition": self.pub, "asof": self.asof, "weeks": list(h.index),
                "w": {k: arr(h[k], 4) for k in ("assets", "tga", "rrp", "rrp_foreign", "sec", "other", "nl", "reserves")},
                "now": {"dates": [], "tga": [], "rrp": []}, "days": list(self.days),
                "d": {"spx": arr(dly.spx, 2), "btc": arr(dly.btc, 0), "ff": arr(dly.ff_upper, 2), "y10": arr(dly.y10, 2), "y2": arr(dly.y2, 2)}}

    def page(self, prev, nxt):
        e = self.notes.EDITIONS[self.pub]
        x = self.h[["nl", "assets", "tga", "rrp"]]
        two = x.iloc[-1] - x.iloc[-3]
        self.moves = (f"Over the last two weeks net liquidity moved {bn(two.nl)}: Fed assets {bn(two.assets)}, Treasury cash {bn(-two.tga)}, ON RRP {bn(-two.rrp)}. ")
        d = self.data()
        r = self.h.rrp.iloc[-1]
        d["n"] = {"lead": self.moves + self.cite(e["lead"]),
                  "rrpTag": "nearly empty" if r < .01 else "small" if r < .06 else getattr(self.notes, "RRP_TAG", "period-end balances"),
                  "use": [self.use_now(e["now"]), self.use_shape(e.get("shape", "")), self.block("mind"), self.block("change"), self.block("separate")]}
        nav = " · ".join(x for x in (f'<a style="white-space:nowrap" href="{prev}.html">← {day(prev)}</a>' if prev else "", '<a href="index.html">All editions</a>',
                                     f'<a style="white-space:nowrap" href="{nxt}.html">{day(nxt)} →</a>' if nxt else "") if x)
        close = self.m.spx.last_valid_index()
        slots = {"DATE_LONG": day(self.pub, names=LONG), "ASOF_LONG": date.fromisoformat(close).strftime("%A ") + day(close, close[:4] != self.pub[:4], LONG), "NAV": nav,
                 "POLICY_ASOF": self.block("policy_asof"), "CARDS": self.cards(), "PLUMB_NOTE": self.block("plumbing"), "CAL": self.calendar(),
                 "STANCE_H": self.block("stance_h"), "STANCE": "".join(f"<p>{self.block(b)}</p>" for b in ("stance1", "stance2", "stance3")),
                 "RATE_NOTE": self.block("rate_note"), "CON_NOTE": self.block("con_note"), "CHAN": "".join(f"\n    <li>{self.block('ch%d' % i)}</li>" for i in range(1, 7)) + "\n  ",
                 "VIEWS_SUB": self.block("views_sub"), "VIEWS": self.views()}
        slots["SOURCES"] = "; ".join(f'<a href="{html.escape(u)}">{l}</a> ({day(k)})' for k, l, u in sorted(self.used.values()))
        t = open(os.path.join(HERE, "template.html")).read()
        if self.asof >= "2024-09-09":    # from here on FRED's Bitcoin series was a day ahead, so market.csv has Coinbase closes
            assert t.count("Bitcoin, yields,") == 1
            t = t.replace("Bitcoin, yields,", "Bitcoin from FRED, since 9 September 2024 from Coinbase; yields,")
        for k, x in slots.items():
            assert "{{" + k + "}}" in t, k
            t = t.replace("{{" + k + "}}", x)
        assert "{{" not in t and "[[" not in t.split("<script>")[0], self.pub
        self.check(d, slots)
        assert t.count("/*__DATA__*/") == 1
        return t.replace("/*__DATA__*/", json.dumps(d, separators=(",", ":"), ensure_ascii=False))

    def check(self, d, slots):
        """No data row and no date in the prose may lie after the edition, unless it is on the known schedule."""
        assert d["weeks"][-1] == d["days"][-1] == self.asof < self.pub and self.m.index[-1] <= self.asof
        text = " ".join([re.sub(r"<[^>]+>", " ", x) for k, x in slots.items() if k != "NAV"] + [re.sub(r"<[^>]+>", " ", x) for x in [d["n"]["lead"]] + d["n"]["use"]])
        self.prose = text
        ok = self.scheduled | {x for k, x in self.notes.SCHEDULED if k <= self.pub}
        ok |= {t for k, t, _ in self.notes.CASH_TARGETS if k <= self.pub}
        for dd, mm, yy in re.findall(r"\b(\d{1,2}) (%s)[a-z]*(?: (20\d\d))?" % "|".join(MON), text):
            y = int(yy or self.pub[:4])
            iso = f"{y}-{MON.index(mm) + 1:02d}-{int(dd):02d}"
            if iso > self.pub and iso not in ok:
                raise SystemExit(f"LOOK-AHEAD? edition {self.pub} mentions {iso}, which is not a known scheduled date")


# ---------- index with the scorecard ----------
def first_close_after(s, d):
    """None as long as that close lies ahead of the data: the year is still running."""
    x = s[s.index > d]
    return x.iloc[0] if len(x) else None


def gain(s, a, b):
    """Return from the first close after a to the first close after b, None while b is still open."""
    x, y = first_close_after(s, a), first_close_after(s, b)
    return y / x - 1 if x and y else None


def index_page(year, eds, h, m, notes):
    """List of editions, then (clearly separate) how the calls turned out, using later data."""
    css = re.search(r"<style>.*?</style>", open(os.path.join(HERE, "template.html")).read(), re.S).group(0)
    pill = lambda up: f'<span class="pill {"up" if up else "dn"}">{"▲ UP" if up else "▼ DOWN"}</span>'
    cls = lambda x: "posv" if x >= 0 else "negv"
    rows, score, out = "", "", []
    spx, btc = m.spx.dropna(), m.btc.dropna()
    for i, e in enumerate(eds):
        n = notes.EDITIONS[e.pub]
        rows += (f'<tr><td><a href="{e.pub}.html">{day(e.pub)}</a></td><td>{e.v["nl3"]}</td><td class="{cls(e.h.nl.iloc[-1] - e.h.nl.iloc[-3])}">{e.v["nl_2w"]}</td>'
                 + "".join(f"<td>{pill(e.reg[k]['up'])}</td>" for k in SMAS) + f'<td>{e.tilt}</td><td class="txt">{e.cite(n["headline"])}</td></tr>')
        nxt = eds[i + 1].pub if i + 1 < len(eds) else (date.fromisoformat(e.pub) + timedelta(days=14)).isoformat()
        q = (date.fromisoformat(e.pub) + timedelta(days=91)).isoformat()
        o = {"e": e, "s2": gain(spx, e.pub, nxt), "b2": gain(btc, e.pub, nxt), "s13": gain(spx, e.pub, q), "b13": gain(btc, e.pub, q),
             "act": None, "dir": None, "reg": None}                     # None: not known yet
        if e.flow["wed"] in h.index:
            o["act"] = h.nl[e.flow["wed"]] - e.h.nl.iloc[-1]
            full = regime(h.nl.reindex(grid(h.index[0], e.flow["wed"])).ffill(), 100)["up"]
            o["dir"], o["reg"] = (o["act"] > 0) == (e.flow["dnl"] > 0), full == e.flow["reg"]["up"]
        out.append(o)
        ret = lambda x: "<td>open</td>" if x is None else f'<td class="{cls(x)}">{pct(x, 1)}</td>'
        yes = lambda x: "open" if x is None else "yes" if x else "no"
        score += (f'<tr><td>{day(e.pub)}</td><td>{e.tilt}</td>{ret(o["s2"])}{ret(o["s13"])}{ret(o["b2"])}{ret(o["b13"])}<td>{day(e.flow["q"])}</td><td>{bn(e.flow["dnl"])}</td><td>{"open" if o["act"] is None else bn(o["act"])}</td>'
                  f'<td>{yes(o["dir"])}</td><td>{yes(o["reg"])}</td></tr>')
    stats = {}
    for t in ("above neutral", "neutral", "below neutral"):
        g = [o for o in out if o["e"].tilt == t]
        got = lambda k: [o[k] for o in g if o[k] is not None]
        stats[t] = (len(g),) + tuple(np.prod([1 + x for x in got(k)]) - 1 if got(k) else 0.0 for k in ("s2", "b2")) + tuple(float(np.mean(got(k))) if got(k) else 0.0 for k in ("s13", "b13"))
    done = [o for o in out if o["act"] is not None]                     # quarters that have ended
    trend = [(o["e"].h.nl.iloc[-1] - o["e"].h.nl.iloc[-14]) / 13 * o["e"].flow["weeks"] for o in done]   # benchmark: last 13 weeks repeat
    med = lambda guess: float(np.median([abs(o["act"] - g) for o, g in zip(done, guess)]))
    st = "".join(f'<tr><td>{t}</td><td>{v[0]}</td>' + "".join(f'<td class="{cls(x)}">{pct(x, 1)}</td>' for x in v[1:]) + "</tr>" for t, v in stats.items() if v[0])
    down = sum(o["act"] < 0 for o in done)
    easy = ", so this is an easy test" if max(down, len(done) - down) >= .8 * len(done) else ""
    summary = dict(stats=stats, hits=sum(o["dir"] for o in done), regs=sum(o["reg"] for o in done), n=len(done), down=down,
                   med=med([o["e"].flow["dnl"] for o in done]), med_trend=med(trend), med_none=med([0] * len(done)), last=out[-1])
    body = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Net Liquidity archive, {year} — ZembiHF Research</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Playfair+Display:wght@600;700&display=swap">
{css}
<style>td.txt{{white-space:normal;text-align:left;min-width:280px;color:var(--ink2)}}</style></head>
<body><div class="wrap">
<div class="eyebrow">Research · Macro liquidity · Archive</div>
<h1>Net liquidity, {year}: every second week as it looked at the time</h1>
<p class="lede">{notes.INDEX_LEDE}</p>
<div class="verdict"><b class="tag">What {year} teaches · written with hindsight</b><ul>{"".join(f"<li>{x}</li>" for x in notes.index_lessons(summary, pct, bn))}</ul></div>
<section><h2>The {len(eds)} editions as written</h2>
<p class="sub">Each opens the full page of that evening. Net liquidity is the H.4.1 level published that day; the change is over two weeks. The tilt is mechanical: above neutral when all three averages are UP, below neutral when all three are DOWN, otherwise neutral.</p>
<div class="scroll"><table><thead><tr><th>Edition</th><th>Net liquidity</th><th>Two weeks</th><th>SMA 100</th><th>SMA 150</th><th>SMA 200</th><th>Tilt</th><th style="text-align:left">The read at the time</th></tr></thead><tbody>{rows}</tbody></table></div></section>
<section><h2>How the calls turned out</h2>
<p class="sub"><b>This part uses data from after each edition</b> and appears nowhere in the editions themselves. Returns run from the first close after publication to the first close after the next edition (two weeks) or 13 weeks later. The flow forecast is the page's own "known shape" arithmetic: {notes.INDEX_FLOW}, measured at the last Wednesday of the quarter.</p>
<div class="panel"><h3>Returns by tilt</h3><div class="scroll"><table><thead><tr><th>Tilt</th><th>Editions</th><th>S&amp;P 500<small>two-week returns, compounded</small></th><th>Bitcoin<small>two-week returns, compounded</small></th><th>S&amp;P 500<small>average over 13 weeks</small></th><th>Bitcoin<small>average over 13 weeks</small></th></tr></thead><tbody>{st}</tbody></table></div></div>
<div class="panel" style="margin-top:14px"><h3>Scheduled-flow forecast of net liquidity, to the end of the quarter</h3><div class="scroll"><table><tbody><tr><td>Typical miss (median) of the forecast</td><td>{bn(summary["med"], False)}</td></tr><tr><td>Same, if you had assumed the last 13 weeks repeat</td><td>{bn(summary["med_trend"], False)}</td></tr><tr><td>Same, if you had assumed no change</td><td>{bn(summary["med_none"], False)}</td></tr><tr><td>Direction right (net liquidity fell in {summary["down"]} of {summary["n"]} cases{easy})</td><td>{summary["hits"]} of {summary["n"]}</td></tr><tr><td>100-day regime at quarter-end right</td><td>{summary["regs"]} of {summary["n"]}</td></tr></tbody></table></div></div>
<div class="scroll" style="margin-top:18px"><table><thead><tr><th>Edition</th><th>Tilt</th><th>S&amp;P 500<small>2 weeks</small></th><th>S&amp;P 500<small>13 weeks</small></th><th>Bitcoin<small>2 weeks</small></th><th>Bitcoin<small>13 weeks</small></th><th>Forecast to</th><th>Forecast<small>change in net liquidity</small></th><th>Actual</th><th>Direction<small>right?</small></th><th>Regime<small>right?</small></th></tr></thead><tbody>{score}</tbody></table></div>
<p class="note" style="margin-top:8px">{notes.INDEX_NOTE}</p></section>
<div class="foot"><p class="note">Research only, not investment advice. One year is a small sample.</p></div>
</div>
<script>
/* Inside the site's Research tab (an iframe): open links in a new browser tab, fit the frame to this page. */
try {{ const f = window.frameElement; if (f) {{ document.head.append(Object.assign(document.createElement("base"), {{target: "_blank"}}));
  addEventListener("load", () => {{ f.style.height = document.querySelector(".wrap").offsetHeight + "px"; }}); }} }} catch (e) {{}}
</script></body></html>
"""
    return body, summary


def list_page():
    """dist/archive.html: every edition under its year and month. The Archives button of the site's Research tab
    reads this page: it takes each link whose address starts with archive/ and files it by its text, YYYY-MM-DD.
    The text "YYYY-Year review" gives the scorecard its own tile in front of the months."""
    out = ""
    for y in sorted((x for x in os.listdir(HERE) if re.fullmatch(r"20\d\d", x)), reverse=True):
        eds = sorted((f[:-5] for f in os.listdir(os.path.join(HERE, y)) if re.fullmatch(r"20\d\d-\d\d-\d\d\.html", f)), reverse=True)
        link = lambda f, text: f'<li><a href="archive/{y}/{f}.html">{text}</a></li>'
        out += f'<h2>{y}</h2>\n<ul>{link("index", y + "-Year review")}</ul>\n'
        for mm in sorted({d[5:7] for d in eds}, reverse=True):
            out += f'<h3>{LONG[int(mm) - 1]}</h3>\n<ul>' + "".join(link(d, d) for d in eds if d[5:7] == mm) + "</ul>\n"
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Net Liquidity Dashboard, archive — ZembiHF Research</title>
<style>body{{font:15px/1.6 Inter,system-ui,sans-serif;max-width:600px;margin:40px auto;padding:0 16px;color:#12122a}}a{{color:#9a6f12}}h2{{border-bottom:1px solid #e5e5ee;margin-top:32px}}h3{{font-size:15px;color:#565b78;margin:14px 0 4px}}ul{{margin:0}}</style></head>
<body><h1>Net Liquidity Dashboard: archive</h1>
<p><a href="./">Latest report</a></p>
{out}</body></html>
"""


def main(year):
    notes = importlib.import_module(f"notes_{year}")
    h, m = load()
    dates = sorted(notes.EDITIONS)
    out = os.path.join(HERE, year)
    os.makedirs(out, exist_ok=True)
    eds = []
    for i, d in enumerate(dates):
        e = Edition(d, h, m, notes)
        page = e.page(dates[i - 1] if i else None, dates[i + 1] if i + 1 < len(dates) else None)
        open(os.path.join(out, d + ".html"), "w").write(page)
        eds.append(e)
    page, s = index_page(year, eds, h, m, notes)
    open(os.path.join(out, "index.html"), "w").write(page)
    open(os.path.join(HERE, "..", "dist", "archive.html"), "w").write(list_page())
    print(f"built {len(eds)} editions in archive/{year} | flow forecast direction {s['hits']}/{s['n']}, regime {s['regs']}/{s['n']}")
    return eds, s


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "2019")
