"""Day Trading Lab: the classic day trader playbook, tested on 2 years of 5 minute crypto candles.

Strategies (long AND short, intraday, stops on every trade):
  vol_breakout   Larry Williams volatility breakout: today's open + k x yesterday's range, flat at day end
  orb_ny         Opening range breakout at the New York open (9:30 ET), stop at the other side of the range
  orb_london     Asia range (00-07 UTC) breakout during London/NY, stop at the other side
  intraday_mom   Intraday momentum (Gao et al. / Shen, Urquhart & Wang 2022): early return predicts the last half hour
  supertrend     ATR trailing trend flips, 15m / 1h
  ema_cross      EMA crossover with 200 EMA filter, 15m / 1h
  rsi2           Connors RSI(2) pullbacks in the direction of the 200 EMA
  bb_squeeze     Bollinger squeeze breakout, 1h
  macd           MACD signal cross with 200 EMA filter, 1h
  donchian       Intraday Donchian channel breakout, 1h
  vwap_trend     Daily anchored VWAP trend, 15m

Execution: a signal on a closed bar trades at the next bar's open (no lookahead). Stops/targets checked
inside each later bar; if both could have been hit, the stop is assumed. After a stop the strategy
waits for a fresh signal. Fees applied per side at 4 levels.
Honesty: every parameter set is chosen on YEAR 1 only; YEAR 2 is the verdict.

Writes docs/daylab/{results.json, REPORT.md, live_config.json}; caches candles in data/daylab.
"""
import concurrent.futures as cf
import io
import itertools
import json
import math
import multiprocessing as mp
import os
import sys
import time
import urllib.request
import zipfile
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, "data", "daylab")
OUT = os.path.join(ROOT, "docs", "daylab")
COINS = ["BTC", "ETH", "SOL", "XRP", "DOGE", "ADA", "AVAX", "LINK"]
BV = "https://data.binance.vision/data/futures/um"
FEES = {"0.04%": 0.0004, "0.08%": 0.0008, "0.12%": 0.0012, "0.20%": 0.0020}  # round trip
DECIDE = "0.08%"
NY = ZoneInfo("America/New_York")


# ----------------------------------------------------------------------------- data
def _fetch(url):
    for i in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "research-bot/1.0"})
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            err = e
        except Exception as e:  # noqa: BLE001
            err = e
        time.sleep(2 * (i + 1))
    raise RuntimeError(f"{url}: {err}")


def _rows(blob):
    if not blob:
        return np.zeros((0, 6))
    with zipfile.ZipFile(io.BytesIO(blob)) as z:
        txt = z.read(z.namelist()[0]).decode()
    out = []
    for line in txt.splitlines():
        p = line.split(",")
        if p and p[0][:1].isdigit():
            out.append([int(p[0]) // 1000, float(p[1]), float(p[2]), float(p[3]), float(p[4]), float(p[5])])
    return np.array(out, dtype=float).reshape(-1, 6)


def update(coin, pool):
    """2 years of 5m perp candles: monthly archives + daily files for the current month."""
    os.makedirs(CACHE, exist_ok=True)
    path = os.path.join(CACHE, f"{coin}_5m.npz")
    old = np.load(path)["k"] if os.path.exists(path) else np.zeros((0, 6))
    last = old[-1, 0] if len(old) else 0
    sym = f"{coin}USDT"
    today = datetime.now(timezone.utc).date()
    start = today - timedelta(days=730)
    urls = []
    y, m = start.year, start.month
    while (y, m) < (today.year, today.month):
        if datetime(y, m, 28, tzinfo=timezone.utc).timestamp() > last:
            urls.append(f"{BV}/monthly/klines/{sym}/5m/{sym}-5m-{y}-{m:02d}.zip")
        y, m = (y + 1, 1) if m == 12 else (y, m + 1)
    d = today.replace(day=1)
    while d < today:
        if datetime(d.year, d.month, d.day, tzinfo=timezone.utc).timestamp() + 86400 > last:
            urls.append(f"{BV}/daily/klines/{sym}/5m/{sym}-5m-{d.isoformat()}.zip")
        d += timedelta(days=1)
    parts = [old] + list(pool.map(lambda u: _rows(_fetch(u)), urls))
    k = np.concatenate([p for p in parts if len(p)])
    k = k[np.argsort(k[:, 0], kind="stable")]
    k = k[np.insert(np.diff(k[:, 0]) > 0, 0, True)]
    k = k[k[:, 0] >= datetime(start.year, start.month, start.day, tzinfo=timezone.utc).timestamp()]
    np.savez_compressed(path, k=k)
    return k


def load(offline):
    data, base = {}, 300
    if not offline:
        with cf.ThreadPoolExecutor(16) as pool:
            for c in COINS:
                t0 = time.time()
                try:
                    data[c] = update(c, pool)
                    print(f"{c}: {len(data[c]):,} 5m candles ({time.time() - t0:.0f}s)", flush=True)
                except Exception as e:  # noqa: BLE001
                    print(c, "download failed:", e)
    for c in COINS:
        p = os.path.join(CACHE, f"{c}_5m.npz")
        if c not in data and os.path.exists(p):
            data[c] = np.load(p)["k"]
    if not data:  # local smoke test: hourly Binance candles from the Hour Lab cache
        import gzip, csv  # noqa: E401
        base = 3600
        for c in COINS:
            p = os.path.join(ROOT, "data", "hourlab", f"{c}_k.csv.gz")
            if os.path.exists(p):
                with gzip.open(p, "rt") as f:
                    data[c] = np.array([[float(x) for x in r[:6]] for r in csv.reader(f)])
    return data, base


def resample(k, sec):
    t = k[:, 0]
    if len(t) < 2 or sec <= t[1] - t[0]:
        return k
    g = (t // sec).astype(np.int64)
    starts = np.flatnonzero(np.insert(np.diff(g) != 0, 0, True))
    o = k[starts, 1]
    h = np.maximum.reduceat(k[:, 2], starts)
    l = np.minimum.reduceat(k[:, 3], starts)
    c = k[np.append(starts[1:] - 1, len(k) - 1), 4]
    v = np.add.reduceat(k[:, 5], starts)
    return np.column_stack([g[starts] * sec, o, h, l, c, v])


# ----------------------------------------------------------------------------- indicators
def ema(x, n):
    out = np.empty_like(x)
    a = 2 / (n + 1)
    s = x[0]
    for i, v in enumerate(x):
        s = a * v + (1 - a) * s
        out[i] = s
    return out


def sma(x, n):
    c = np.cumsum(np.insert(x, 0, 0.0))
    out = np.full_like(x, np.nan)
    out[n - 1:] = (c[n:] - c[:-n]) / n
    return out


def atr(h, l, c, n=14):
    pc = np.insert(c[:-1], 0, c[0])
    tr = np.maximum(h - l, np.maximum(abs(h - pc), abs(l - pc)))
    return ema(tr, 2 * n - 1)  # Wilder equivalent


def rsi(c, n):
    d = np.diff(c, prepend=c[0])
    up, dn = ema(np.maximum(d, 0), 2 * n - 1), ema(np.maximum(-d, 0), 2 * n - 1)
    return 100 - 100 / (1 + up / np.maximum(dn, 1e-12))


def day_info(t):
    """UTC day index, day segment starts, ET minutes since midnight and ET date per bar."""
    d = (t // 86400).astype(np.int64)
    ud, inv = np.unique(d, return_inverse=True)
    off = np.array([NY.utcoffset(datetime.fromtimestamp(x * 86400 + 43200, timezone.utc).replace(tzinfo=None))
                    .total_seconds() for x in ud])
    lt = t + off[inv]
    return d, (lt % 86400) / 60, (lt // 86400).astype(np.int64)


# ----------------------------------------------------------------------------- simulator
def simulate(k, tgt, sd, td=None):
    """tgt: desired side after bar i closes (-1/0/1). sd: stop distance (price) for a position opened
    on that signal (nan = no stop). td: take-profit distance (nan = none).
    Returns trades as array [entry_t, exit_t, side, gross_return, reason(0 signal,1 stop,2 target)]."""
    t, o, h, l, c = k[:, 0], k[:, 1], k[:, 2], k[:, 3], k[:, 4]
    n = len(t)
    pos, entry, sp, tp, et, lock = 0, 0.0, math.nan, math.nan, 0.0, 0
    tr = []
    for i in range(1, n):
        want = int(tgt[i - 1])
        if lock and want != lock:
            lock = 0
        if lock:
            want = 0 if want == lock else want
        if want != pos:
            if pos:
                tr.append((et, t[i], pos, pos * (o[i] / entry - 1), 0))
                pos = 0
            if want:
                pos, entry, et = want, o[i], t[i]
                dist = sd[i - 1]
                sp = entry - pos * dist if dist == dist else math.nan
                tdist = td[i - 1] if td is not None else math.nan
                tp = entry + pos * tdist if tdist == tdist else math.nan
        if pos:
            if pos > 0:
                if sp == sp and l[i] <= sp:
                    px = min(o[i], sp) if t[i] != et else sp
                    tr.append((et, t[i], pos, px / entry - 1, 1)); lock, pos = 1, 0
                elif tp == tp and h[i] >= tp:
                    tr.append((et, t[i], pos, tp / entry - 1, 2)); lock, pos = 1, 0
            else:
                if sp == sp and h[i] >= sp:
                    px = max(o[i], sp) if t[i] != et else sp
                    tr.append((et, t[i], pos, -(px / entry - 1), 1)); lock, pos = -1, 0
                elif tp == tp and l[i] <= tp:
                    tr.append((et, t[i], pos, -(tp / entry - 1), 2)); lock, pos = -1, 0
    if pos:
        tr.append((et, t[-1], pos, pos * (c[-1] / entry - 1), 0))
    return np.array(tr, dtype=float).reshape(-1, 5)


# ----------------------------------------------------------------------------- strategies
NAN = math.nan


def s_vol_breakout(k5, k, p):
    t, o, h, l, c = k[:, 0], k[:, 1], k[:, 2], k[:, 3], k[:, 4]
    d, _, _ = day_info(t)
    st = np.flatnonzero(np.insert(np.diff(d) != 0, 0, True))
    dh, dl = np.maximum.reduceat(h, st), np.minimum.reduceat(l, st)
    dc = c[np.append(st[1:] - 1, len(c) - 1)]
    do = o[st]
    di = np.searchsorted(st, np.arange(len(t)), side="right") - 1
    prev_rng = np.insert(dh[:-1] - dl[:-1], 0, np.nan)[di]
    up, dn = do[di] + p["k"] * prev_rng, do[di] - p["k"] * prev_rng
    trend = np.insert(sma(dc, 5)[:-1], 0, np.nan)[di]  # 5 day average of completed days
    last_bar = np.append(np.diff(d) != 0, True)
    tgt = np.zeros(len(t))
    side, cur = 0, -1
    for i in range(len(t)):
        if di[i] != cur:
            cur, side = di[i], 0
        if side == 0:
            if c[i] > up[i] and (not p["filter"] or do[di[i]] > trend[i]):
                side = 1
            elif p["shorts"] and c[i] < dn[i] and (not p["filter"] or do[di[i]] < trend[i]):
                side = -1
        tgt[i] = 0 if last_bar[i] else side
    a = atr(h, l, c)
    return tgt, np.full(len(t), p["stop"]) * a if p["stop"] else np.full(len(t), NAN), None


def _orb(k, p, in_range, trade_window, flat_at):
    t, h, l, c = k[:, 0], k[:, 2], k[:, 3], k[:, 4]
    _, mins, ldate = day_info(t)
    tgt, sd, td = np.zeros(len(t)), np.full(len(t), NAN), np.full(len(t), NAN)
    cur, hi, lo, side, done = None, -np.inf, np.inf, 0, False
    for i in range(len(t)):
        if ldate[i] != cur:
            cur, hi, lo, side, done = ldate[i], -np.inf, np.inf, 0, False
        m = mins[i]
        if in_range(m):
            hi, lo = max(hi, h[i]), min(lo, l[i])
        elif trade_window(m) and np.isfinite(hi) and not done:
            if c[i] > hi:
                side, done = 1, True
                sd[i] = c[i] - lo
            elif c[i] < lo:
                side, done = -1, True
                sd[i] = hi - c[i]
            if side and p["rr"]:
                td[i] = sd[i] * p["rr"]
        if flat_at(m):
            side = 0
        tgt[i] = side
    return tgt, sd, td


def s_orb_ny(k5, k, p):
    a = 570  # 9:30 ET in minutes
    return _orb(k, p, lambda m: a <= m < a + p["range"], lambda m: a + p["range"] <= m < 960 - k_step(k),
                lambda m: m >= 960 - k_step(k) or m < a)


def s_orb_london(k5, k, p):
    """Asia range 00:00-07:00 UTC, uses UTC clock: shift ET minutes back to UTC via day_info offset trick."""
    t = k[:, 0]
    um = (t % 86400) / 60
    kk = k.copy()
    tgt, sd, td = np.zeros(len(t)), np.full(len(t), NAN), np.full(len(t), NAN)
    h, l, c = kk[:, 2], kk[:, 3], kk[:, 4]
    d = (t // 86400).astype(np.int64)
    cur, hi, lo, side, done = None, -np.inf, np.inf, 0, False
    end = p["end"] * 60
    for i in range(len(t)):
        if d[i] != cur:
            cur, hi, lo, side, done = d[i], -np.inf, np.inf, 0, False
        m = um[i]
        if m < 420:
            hi, lo = max(hi, h[i]), min(lo, l[i])
        elif m < end - k_step(k) and not done:
            if c[i] > hi:
                side, done, sd[i] = 1, True, c[i] - lo
            elif c[i] < lo:
                side, done, sd[i] = -1, True, hi - c[i]
            if side and p["rr"]:
                td[i] = sd[i] * p["rr"]
        if m >= end - k_step(k):
            side = 0
        tgt[i] = side
    return tgt, sd, td


def k_step(k):
    return (k[1, 0] - k[0, 0]) / 60 if len(k) > 1 else 5


def s_intraday_mom(k5, k, p):
    """Return over the signal window decides the side held over the last 30 minutes of the session."""
    t, o, c = k[:, 0], k[:, 1], k[:, 4]
    step = k_step(k)
    if p["clock"] == "ny":
        _, mins, ldate = day_info(t)
        s0, s1, h0 = 570, (600 if p["sig"] == "first30" else 930), 930  # 9:30-10:00 (or 9:30-15:30) -> 15:30-16:00
        h1 = 960
    else:
        mins, ldate = (t % 86400) / 60, (t // 86400).astype(np.int64)
        s0, s1, h0, h1 = 0, (30 if p["sig"] == "first30" else 1410), 1410, 1440
    tgt = np.zeros(len(t))
    cur, op, side = None, None, 0
    for i in range(len(t)):
        if ldate[i] != cur:
            cur, op, side = ldate[i], None, 0
        m = mins[i]
        if m == s0:
            op = o[i]
        if op is not None and m + step == s1:  # bar ending at the signal time
            r = c[i] / op - 1
            side = int(np.sign(r)) if abs(r) >= p["min"] else 0
            if not p["shorts"] and side < 0:
                side = 0
        # hold from h0 to h1: target must be set on the bar BEFORE h0 so entry is at h0's open
        tgt[i] = side if h0 - step <= m < h1 - step else 0
        if m >= h1 - step:
            side = 0
    return tgt, np.full(len(t), NAN), None


def s_supertrend(k5, k, p):
    t, h, l, c = k[:, 0], k[:, 2], k[:, 3], k[:, 4]
    a = atr(h, l, c, 10)
    mid = (h + l) / 2
    ub, lb = mid + p["mult"] * a, mid - p["mult"] * a
    fu, fl = ub.copy(), lb.copy()
    dirn = np.ones(len(t))
    for i in range(1, len(t)):
        fu[i] = ub[i] if ub[i] < fu[i - 1] or c[i - 1] > fu[i - 1] else fu[i - 1]
        fl[i] = lb[i] if lb[i] > fl[i - 1] or c[i - 1] < fl[i - 1] else fl[i - 1]
        dirn[i] = 1 if c[i] > fu[i - 1] else (-1 if c[i] < fl[i - 1] else dirn[i - 1])
    tgt = dirn if p["shorts"] else np.maximum(dirn, 0)
    return tgt, np.full(len(t), NAN), None


def s_ema_cross(k5, k, p):
    c, h, l = k[:, 4], k[:, 2], k[:, 3]
    f, s, e200 = ema(c, p["fast"]), ema(c, p["slow"]), ema(c, 200)
    up = (f > s) & (c > e200)
    dn = (f < s) & (c < e200)
    tgt = np.where(up, 1, np.where(dn & p["shorts"], -1, 0)).astype(float)
    return tgt, 2.5 * atr(h, l, c), None


def s_rsi2(k5, k, p):
    c, h, l = k[:, 4], k[:, 2], k[:, 3]
    r, e200, m5 = rsi(c, 2), ema(c, 200), sma(c, 5)
    tgt = np.zeros(len(c))
    side = 0
    for i in range(len(c)):
        if side == 0:
            if r[i] < p["lo"] and c[i] > e200[i]:
                side = 1
            elif p["shorts"] and r[i] > 100 - p["lo"] and c[i] < e200[i]:
                side = -1
        elif side == 1 and (c[i] > m5[i] or c[i] < e200[i]):
            side = 0
        elif side == -1 and (c[i] < m5[i] or c[i] > e200[i]):
            side = 0
        tgt[i] = side
    return tgt, 3 * atr(h, l, c), None


def s_bb_squeeze(k5, k, p):
    c, h, l = k[:, 4], k[:, 2], k[:, 3]
    m = sma(c, 20)
    sd = np.sqrt(np.maximum(sma(c * c, 20) - m * m, 0))
    bw = 4 * sd / m
    from numpy.lib.stride_tricks import sliding_window_view
    q = np.full(len(c), np.nan)
    if len(c) > 140:
        q[139:] = np.quantile(sliding_window_view(np.nan_to_num(bw, nan=1), 120), 0.2, axis=1)[:len(c) - 139]
    tgt, side = np.zeros(len(c)), 0
    for i in range(1, len(c)):
        squeezed = bw[i - 1] <= q[i - 1]
        if side == 0 and squeezed:
            if c[i] > m[i] + 2 * sd[i]:
                side = 1
            elif p["shorts"] and c[i] < m[i] - 2 * sd[i]:
                side = -1
        elif side == 1 and c[i] < m[i]:
            side = 0
        elif side == -1 and c[i] > m[i]:
            side = 0
        tgt[i] = side
    return tgt, 2 * atr(h, l, c), None


def s_macd(k5, k, p):
    c, h, l = k[:, 4], k[:, 2], k[:, 3]
    macd = ema(c, 12) - ema(c, 26)
    sig = ema(macd, 9)
    e200 = ema(c, 200)
    tgt = np.where((macd > sig) & (c > e200), 1, np.where((macd < sig) & (c < e200) & p["shorts"], -1, 0)).astype(float)
    return tgt, 2.5 * atr(h, l, c), None


def s_donchian(k5, k, p):
    c, h, l = k[:, 4], k[:, 2], k[:, 3]
    n, x = p["n"], p["n"] // 2
    from numpy.lib.stride_tricks import sliding_window_view as sw

    def rmax(a, w):
        o = np.full(len(a), np.nan)
        o[w:] = sw(a, w).max(axis=1)[:-1]
        return o

    def rmin(a, w):
        o = np.full(len(a), np.nan)
        o[w:] = sw(a, w).min(axis=1)[:-1]
        return o
    hi, lo, xh, xl = rmax(h, n), rmin(l, n), rmax(h, x), rmin(l, x)
    tgt, side = np.zeros(len(c)), 0
    for i in range(len(c)):
        if side <= 0 and c[i] > hi[i]:
            side = 1
        elif side >= 0 and p["shorts"] and c[i] < lo[i]:
            side = -1
        elif side == 1 and c[i] < xl[i]:
            side = 0
        elif side == -1 and c[i] > xh[i]:
            side = 0
        tgt[i] = side
    return tgt, 2 * atr(h, l, c), None


def s_vwap(k5, k, p):
    t, h, l, c, v = k[:, 0], k[:, 2], k[:, 3], k[:, 4], k[:, 5]
    d = (t // 86400).astype(np.int64)
    tp = (h + l + c) / 3
    st = np.flatnonzero(np.insert(np.diff(d) != 0, 0, True))
    cpv, cv = np.cumsum(tp * v), np.cumsum(v)
    base_pv = np.repeat(np.insert(cpv[st[1:] - 1], 0, 0), np.diff(np.append(st, len(t))))
    base_v = np.repeat(np.insert(cv[st[1:] - 1], 0, 0), np.diff(np.append(st, len(t))))
    vw = (cpv - base_pv) / np.maximum(cv - base_v, 1e-12)
    rising = vw > np.insert(vw[:-4], 0, [np.nan] * 4)
    falling = vw < np.insert(vw[:-4], 0, [np.nan] * 4)
    early = ((t % 86400) / 60) < 60  # skip the first hour: VWAP not formed yet
    tgt = np.where(early, 0, np.where((c > vw) & rising, 1, np.where((c < vw) & falling & p["shorts"], -1, 0)))
    return tgt.astype(float), 2 * atr(h, l, c), None


def grid(**kw):
    keys = list(kw)
    return [dict(zip(keys, v)) for v in itertools.product(*kw.values())]


STRATS = {
    "vol_breakout": ("Volatility breakout (Larry Williams), flat at day end", s_vol_breakout, [900],
                     grid(k=[0.3, 0.5, 0.7], filter=[False, True], shorts=[False, True], stop=[None, 2.0])),
    "orb_ny": ("Opening range breakout, New York open", s_orb_ny, [300],
               grid(range=[15, 30, 60], rr=[None, 1.5, 2.0])),
    "orb_london": ("Asia range breakout (London / NY session)", s_orb_london, [300],
                   grid(rr=[None, 1.5, 2.0], end=[16, 21])),
    "intraday_mom": ("Intraday momentum: early return -> last 30 min", s_intraday_mom, [300],
                     grid(clock=["ny", "utc"], sig=["first30", "rest"], min=[0.0, 0.003], shorts=[True, False])),
    "supertrend": ("Supertrend flips", s_supertrend, [900, 3600], grid(mult=[2.0, 3.0], shorts=[False, True])),
    "ema_cross": ("EMA crossover + 200 EMA filter", s_ema_cross, [900, 3600],
                  grid(fast=[9, 20], slow=[21, 50], shorts=[False, True])),
    "rsi2": ("RSI(2) pullback with the trend (Connors)", s_rsi2, [900, 3600], grid(lo=[5, 10], shorts=[False, True])),
    "bb_squeeze": ("Bollinger squeeze breakout", s_bb_squeeze, [3600], grid(shorts=[False, True])),
    "macd": ("MACD cross + 200 EMA filter", s_macd, [900, 3600], grid(shorts=[False, True])),
    "donchian": ("Donchian channel breakout", s_donchian, [900, 3600], grid(n=[20, 55], shorts=[False, True])),
    "vwap_trend": ("Anchored VWAP trend", s_vwap, [900], grid(shorts=[False, True])),
}


# ----------------------------------------------------------------------------- run + score
_DATA = {}


def _init(data):
    _DATA.update(data)


def job(args):
    sid, tf, pi, coin = args
    _, fn, _, params = STRATS[sid]
    k5 = _DATA[coin]
    k = resample(k5, tf)
    tgt, sd, td = fn(k5, k, params[pi])
    tr = simulate(k, tgt, sd, td)
    return (sid, tf, pi, coin, tr)


def score(tr, fee, t0, t1, mid):
    if len(tr) == 0:
        return None
    r = tr[:, 3] - fee
    days = (t1 - t0) / 86400
    y1, y2 = tr[:, 1] < mid, tr[:, 1] >= mid

    def comp(x):
        return float(np.prod(1 + x) - 1) if len(x) else 0.0
    dly = {}
    for et, x in zip(tr[:, 1], r):
        dly[int(et // 86400)] = dly.get(int(et // 86400), 0) + math.log1p(x)
    allday = np.zeros(int(days) + 1)
    for d_, x in dly.items():
        j = d_ - int(t0 // 86400)
        if 0 <= j < len(allday):
            allday[j] += x
    sh = float(allday.mean() / allday.std() * math.sqrt(365)) if allday.std() > 0 else 0.0
    half = len(allday) // 2
    a1, a2 = allday[:half], allday[half:]
    eq = np.exp(np.cumsum(allday))
    dd = float(np.max(1 - eq / np.maximum.accumulate(eq))) if len(eq) else 0
    return {"n": int(len(r)), "per_day": len(r) / days, "win": float((r > 0).mean()), "avg_bp": float(r.mean() * 1e4),
            "total": comp(r), "y1": comp(r[y1]), "y2": comp(r[y2]), "n_y2": int(y2.sum()),
            "sharpe": sh, "sh1": float(a1.mean() / a1.std() * math.sqrt(365)) if a1.std() > 0 else 0.0,
            "sh2": float(a2.mean() / a2.std() * math.sqrt(365)) if a2.std() > 0 else 0.0, "max_dd": dd,
            "stops": float((tr[:, 4] == 1).mean()), "targets": float((tr[:, 4] == 2).mean()),
            "longs": int((tr[:, 2] > 0).sum()), "shorts": int((tr[:, 2] < 0).sum())}


def main():
    offline = "--offline" in sys.argv
    t_start = time.time()
    data, base = load(offline)
    coins = [c for c in COINS if c in data and len(data[c]) > 1000]
    t0 = max(data[c][0, 0] for c in coins)
    t1 = min(data[c][-1, 0] for c in coins)
    data = {c: data[c][(data[c][:, 0] >= t0) & (data[c][:, 0] <= t1)] for c in coins}
    mid = t0 + (t1 - t0) / 2
    jobs = [(sid, tf, pi, c) for sid, (_, _, tfs, ps) in STRATS.items() for tf in tfs if tf >= base
            for pi in range(len(ps)) for c in coins]
    print(f"{len(jobs)} simulations, base {base}s, {len(coins)} coins", flush=True)
    with mp.Pool(os.cpu_count() or 2, initializer=_init, initargs=(data,)) as pool:
        out = pool.map(job, jobs, chunksize=4)
    # buy & hold per coin for reference
    bh = {c: {"total": float(data[c][-1, 4] / data[c][0, 1] - 1),
              "y1": float(data[c][np.searchsorted(data[c][:, 0], mid), 4] / data[c][0, 1] - 1),
              "y2": float(data[c][-1, 4] / data[c][np.searchsorted(data[c][:, 0], mid), 4] - 1)} for c in coins}
    res = {}
    for sid, tf, pi, coin, tr in out:
        key = f"{sid}|{tf}|{pi}"
        e = res.setdefault(key, {"sid": sid, "tf": tf, "params": STRATS[sid][3][pi], "coins": {}})
        e["coins"][coin] = {fn: score(tr, fv, t0, t1, mid) for fn, fv in FEES.items()}

    def agg(e, fee):
        rows = [v[fee] for v in e["coins"].values() if v[fee]]
        if not rows:
            return None
        return {"n": sum(r["n"] for r in rows), "per_day": sum(r["per_day"] for r in rows),
                "win": float(np.mean([r["win"] for r in rows])), "avg_bp": float(np.average(
                    [r["avg_bp"] for r in rows], weights=[r["n"] for r in rows])),
                "y1": float(np.mean([r["y1"] for r in rows])), "y2": float(np.mean([r["y2"] for r in rows])),
                "total": float(np.mean([r["total"] for r in rows])), "sh1": float(np.mean([r["sh1"] for r in rows])),
                "sh2": float(np.mean([r["sh2"] for r in rows])), "max_dd": float(np.mean([r["max_dd"] for r in rows])),
                "coins_y2_pos": sum(r["y2"] > 0 for r in rows), "ncoins": len(rows)}
    for e in res.values():
        e["agg"] = {fn: agg(e, fn) for fn in FEES}
    # honest pick per family: best YEAR 1 Sharpe at 0.08% fees; verdict = year 2
    fam = {}
    for e in res.values():
        a = e["agg"][DECIDE]
        if a and a["n"] >= 40:
            f = fam.setdefault(e["sid"], {"variants": 0, "y2_pos": 0, "pick": None})
            f["variants"] += 1
            f["y2_pos"] += a["y2"] > 0
            if f["pick"] is None or a["sh1"] > res[f["pick"]]["agg"][DECIDE]["sh1"]:
                f["pick"] = f"{e['sid']}|{e['tf']}|{list(STRATS[e['sid']][3]).index(e['params'])}"
    winners = []
    for sid, f in fam.items():
        a = res[f["pick"]]["agg"][DECIDE]
        if a["y1"] > 0 and a["y2"] > 0 and a["coins_y2_pos"] >= 5 and a["sh2"] > 0.5:
            winners.append(f["pick"])
    live = {"generated": int(time.time()), "fee": DECIDE, "enabled": bool(winners),
            "strategies": [{"key": w, "sid": res[w]["sid"], "tf": res[w]["tf"], "params": res[w]["params"],
                            "coins": [c for c, v in res[w]["coins"].items() if v[DECIDE] and v[DECIDE]["y2"] > 0]}
                           for w in winners]}
    os.makedirs(OUT, exist_ok=True)
    slim = {k: {"sid": e["sid"], "tf": e["tf"], "params": e["params"], "agg": e["agg"],
                "coins": {c: v[DECIDE] for c, v in e["coins"].items()}} for k, e in res.items()}
    span = [int(t0), int(t1)]
    json.dump({"generated": int(time.time()), "span": span, "base": base, "fees": FEES, "buy_hold": bh,
               "families": fam, "runs": slim, "live": live}, open(os.path.join(OUT, "results.json"), "w"),
              default=float)
    json.dump(live, open(os.path.join(OUT, "live_config.json"), "w"), indent=1, default=str)
    rep = report(res, fam, bh, span, base, winners, time.time() - t_start)
    open(os.path.join(OUT, "REPORT.md"), "w").write(rep)
    print(rep)


def _tf(s):
    return {300: "5m", 900: "15m", 3600: "1h"}.get(s, f"{s}s")


def report(res, fam, bh, span, base, winners, rt):
    f = lambda x: f"{x * 100:+.1f}%"  # noqa: E731
    L = ["# Day Trading Lab (auto-generated)", "",
         f"{time.strftime('%Y-%m-%d', time.gmtime(span[0]))} to {time.strftime('%Y-%m-%d', time.gmtime(span[1]))}, "
         f"{_tf(base)} candles, 8 coins, long and short, stops on every trade. Settings chosen on YEAR 1 only; "
         f"YEAR 2 is the honest result. Returns are per coin at 1x, averaged across coins. Runtime {rt:.0f}s.", "",
         "Buy and hold for reference (average of coins): year 1 "
         f"{f(np.mean([v['y1'] for v in bh.values()]))}, year 2 {f(np.mean([v['y2'] for v in bh.values()]))}.", "",
         f"## Each strategy's best year 1 setting, judged on year 2 (fees {DECIDE} round trip)", "",
         "| Strategy | Chart | Setting | Trades/day (8 coins) | Win | Avg/trade | Year 1 | **Year 2** | Coins up in Y2 | "
         "Y2 Sharpe | Variants up in Y2 |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    rows = []
    for sid, fm in fam.items():
        e = res[fm["pick"]]
        a = e["agg"][DECIDE]
        rows.append((a["y2"], f"| {STRATS[sid][0]} | {_tf(e['tf'])} | {json.dumps(e['params']).replace('|', '/')} | "
                     f"{a['per_day']:.1f} | {a['win'] * 100:.0f}% | {a['avg_bp']:+.1f} bp | {f(a['y1'])} | **{f(a['y2'])}** | "
                     f"{a['coins_y2_pos']}/{a['ncoins']} | {a['sh2']:.2f} | {fm['y2_pos']}/{fm['variants']} |"))
    L += [r for _, r in sorted(rows, key=lambda x: -x[0])]
    L += ["", "## How fees change the picture (same picks, year 2)", "", "| Strategy | " +
          " | ".join(FEES) + " |", "|---|" + "---|" * len(FEES)]
    for sid, fm in fam.items():
        e = res[fm["pick"]]
        L.append(f"| {STRATS[sid][0]} | " + " | ".join(f(e["agg"][fn]["y2"]) if e["agg"][fn] else "n/a" for fn in FEES) + " |")
    L += ["", "## Verdict", ""]
    if winners:
        L.append("Passed (positive in both years, 5+ of 8 coins up in year 2, year 2 Sharpe > 0.5):")
        for w in winners:
            L.append(f"* **{STRATS[res[w]['sid']][0]}** on {_tf(res[w]['tf'])}, {res[w]['params']}")
    else:
        L.append("**Nothing passed.** No classic day trading strategy was positive in both years on 5+ coins "
                 f"after {DECIDE} fees with a year 2 Sharpe above 0.5.")
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    main()
