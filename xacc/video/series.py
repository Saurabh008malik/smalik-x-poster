"""Real daily numbers for the "line" layout, from FRED (Federal Reserve Bank of St. Louis), free and without a key.

In the video's data.json a series can say {"name": "S&P 500", "fred": "SP500"} instead of listing values; the top level then
needs "start": "2025-12-31" and may have "end", and "mode": "pct" (percent change since start) or "level". FRED is about a day behind, so today's close goes in as "add": [["YYYY-MM-DD", number]] on each series.
Handy ids: SP500, NASDAQCOM, DJIA, VIXCLS, DGS10 (10-year yield), DGS2, MORTGAGE30US, DCOILWTICO, DCOILBRENTEU, CBBTCUSD (bitcoin),
UNRATE, CPIAUCSL, GASREGW, FEDFUNDS.   python3 xacc/video/series.py SP500 2025-12-31   prints first, last, high and low to check a text.
"""
import csv
import datetime as dt
import io
import subprocess
import sys


def read(fid, start, end=None):
    url = f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={fid}&cosd={start}" + (f"&coed={end}" if end else "")
    err = None
    for n, cmd in enumerate((["curl", "-sSfL", "--max-time", "25", url], ["curl", "-sSfL", "--http1.1", "--max-time", "25", url],
                             ["curl", "-sSfL", "-A", "Wget/1.21", "--max-time", "40", url])):
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode == 0 and "," in r.stdout:
            print(f"{fid}: read on try {n + 1}")
            break
        err = r.stderr.strip()
    else:
        raise SystemExit(f"FRED did not answer for {fid}: {err}")
    rows = list(csv.reader(io.StringIO(r.stdout)))[1:]
    return [(d, float(v)) for d, v in rows if v not in (".", "")]


def fill(data):
    raw = {s["name"]: dict(read(s["fred"], data["start"], data.get("end"))) for s in data["series"]}
    for s in data["series"]:   # FRED is a day behind: "add": [["2026-12-24", 7430.93]] = the newest close, checked in the news
        raw[s["name"]].update({d: float(v) for d, v in s.get("add", [])})
    days = sorted(set.intersection(*(set(r) for r in raw.values())))
    if len(days) < 8:
        raise SystemExit(f"only {len(days)} days of data")
    pick = days if len(days) <= 130 else sorted({days[round(i * (len(days) - 1) / 129)] for i in range(130)})
    for s in data["series"]:
        r = raw[s["name"]]
        s["values"] = [(r[d] / r[days[0]] - 1) * 100 if data.get("mode", "pct") == "pct" else r[d] for d in pick]
        print(f"{s['name']}: {days[0]} {r[days[0]]} -> {days[-1]} {r[days[-1]]} = {s['values'][-1]:.2f}")
    if data.get("mode", "pct") == "pct":
        data.setdefault("unit", "%"); data.setdefault("sign", True)
    if not data.get("xlabels"):
        months, out = set(), []
        for i, d in enumerate(pick):
            m = d[:7]
            if m not in months and i:
                months.add(m); out.append({"i": i, "t": dt.date.fromisoformat(d).strftime("%b")})
        step = max(1, -(-len(out) // 5))
        data["xlabels"] = [x for x in out[::step] if x["i"] < len(pick) * .93]


if __name__ == "__main__":
    v = read(*sys.argv[1:4])
    print("first", v[0], "last", v[-1], "high", max(v, key=lambda x: x[1]), "low", min(v, key=lambda x: x[1]))
