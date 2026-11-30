"""Live paper account: New York opening range breakout (ORB) on 8 coins, long AND short.

The only classic day trading strategy that held up in the Day Trading Lab (docs/daylab/REPORT.md):
picked on year 1 (+22.6%), still positive on unseen year 2 (+2.2% at 0.08% fees, +17.9% at 0.04%)
while the coins fell about 49%.

Rules, identical to research/day_lab.py (range 30 minutes, no fixed target):
  * 9:30-10:00 ET: record each coin's high and low (the opening range)
  * from 10:00 ET: the first 5 minute candle that CLOSES above the range high -> long at the next
    candle's open; closes below the range low -> short. One trade per coin per day.
  * stop: the other side of the range (same distance from entry as from the signal close)
  * exit: stop, or flat at the 16:00 ET open
  * size: 1/8 of the account per coin, 1x, fees 0.08% round trip (perp style)

Every hourly run replays every closed 5 minute candle since the previous run in order, so the account
trades exactly as a bot watching every 5 minutes would (signals use closed candles only).
"""
import time
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

NY = ZoneInfo("America/New_York")
COINS = ["BTC", "ETH", "SOL", "XRP", "DOGE", "ADA", "AVAX", "LINK"]
OPEN_MIN, RANGE_MIN, CLOSE_MIN = 570, 30, 960
FEE_RT = 0.0008
BAR = 300


def _et(t):
    d = datetime.fromtimestamp(t, timezone.utc).astimezone(NY)
    return d.strftime("%Y-%m-%d"), d.hour * 60 + d.minute


def orb_ny(md, memo, now=None):
    now = now or int(time.time())
    events = []
    eq = memo.get("equity_hint", 100.0)
    if "last_bar" not in memo:  # start fresh: never trade candles from before the account existed
        memo["last_bar"] = now - now % BAR
    day = memo.setdefault("day", {})
    pos = memo.setdefault("pos", {})
    closed = memo.setdefault("closed", [])
    last_seen = memo["last_bar"]
    for c in COINS:
        if c not in md or "5m" not in md[c]:
            continue
        bars = [b for b in md[c]["5m"] if b["t"] > memo["last_bar"] - BAR and b["t"] + BAR <= now]
        for b in bars:
            date, m = _et(b["t"])
            st = day.get(c)
            if not st or st["date"] != date:
                st = day[c] = {"date": date, "hi": None, "lo": None, "done": False, "pending": None}
            p = pos.get(c)
            # 1) a signal from the previous closed candle fills at this candle's open
            if st["pending"] and b["t"] > st["pending"]["sig_t"] and p is None:
                sg = st["pending"]
                st["pending"] = None
                if m < CLOSE_MIN:
                    entry = b["o"]
                    notional = eq / len(COINS)
                    p = pos[c] = {"side": sg["side"], "entry": entry, "sl": entry - sg["side"] * sg["dist"],
                                  "notional": notional, "t": b["t"], "date": date}
                    events.append({"type": "open", "t": b["t"], "asset": c, "price": entry, "notional": notional,
                                   "fee": 0.0, "side": "open " + ("long" if sg["side"] == 1 else "short"),
                                   "reason": f"ORB {'LONG' if sg['side'] == 1 else 'SHORT'}: 5m close broke the "
                                             f"{'high' if sg['side'] == 1 else 'low'} of the 9:30-10:00 ET range"})
            # 2) manage the open position on this candle: flat at 16:00 ET open, else stop
            if p is not None and b["t"] > p["t"] - 1:
                exit_px, why = None, None
                if (m >= CLOSE_MIN or date != p["date"]) and b["t"] > p["t"]:
                    exit_px, why = b["o"], "16:00 ET close"
                elif (b["l"] <= p["sl"]) if p["side"] == 1 else (b["h"] >= p["sl"]):
                    exit_px = (min(b["o"], p["sl"]) if p["side"] == 1 else max(b["o"], p["sl"])) \
                        if b["t"] > p["t"] else p["sl"]
                    why = "stop (other side of range)"
                if exit_px is not None:
                    pnl = p["notional"] * p["side"] * (exit_px / p["entry"] - 1)
                    fee = p["notional"] * FEE_RT
                    events.append({"type": "close", "t": b["t"], "asset": c, "price": exit_px,
                                   "notional": p["notional"], "pnl": pnl, "fee": fee,
                                   "side": "close " + ("long" if p["side"] == 1 else "short"),
                                   "reason": f"ORB exit: {why}, {pnl - fee:+.2f} USD"})
                    closed.append({**p, "coin": c, "exit": exit_px, "why": why, "pnl": round(pnl - fee, 4),
                                   "exit_t": b["t"], "ret": round(p["side"] * (exit_px / p["entry"] - 1) - FEE_RT, 5)})
                    del pos[c]
            # 3) build the range, then look for the breakout close
            if OPEN_MIN <= m < OPEN_MIN + RANGE_MIN:
                st["hi"] = b["h"] if st["hi"] is None else max(st["hi"], b["h"])
                st["lo"] = b["l"] if st["lo"] is None else min(st["lo"], b["l"])
            elif (OPEN_MIN + RANGE_MIN <= m < CLOSE_MIN - BAR // 60 and st["hi"] is not None
                  and not st["done"] and c not in pos):
                if b["c"] > st["hi"]:
                    st["done"], st["pending"] = True, {"side": 1, "dist": b["c"] - st["lo"], "sig_t": b["t"]}
                elif b["c"] < st["lo"]:
                    st["done"], st["pending"] = True, {"side": -1, "dist": st["hi"] - b["c"], "sig_t": b["t"]}
            last_seen = max(last_seen, b["t"] + BAR)
    memo["last_bar"] = last_seen
    memo["closed"] = closed[-200:]
    px = {c: md[c]["price"] for c in pos if c in md}
    memo["unrealized"] = sum(p["notional"] * p["side"] * (px[c] / p["entry"] - 1) for c, p in pos.items() if c in px)
    memo["stops"] = {c: p["sl"] for c, p in pos.items()}
    memo["stop_type"] = "ORB range stop"
    n = len(closed)
    tot = sum(x["pnl"] for x in closed)
    wins = sum(x["pnl"] > 0 for x in closed)
    _, m_now = _et(now)
    if pos:
        memo["why"] = "Open: " + ", ".join(f"{'LONG' if p['side'] == 1 else 'SHORT'} {c} stop {p['sl']:.4g}"
                                           for c, p in pos.items())
    elif OPEN_MIN <= m_now < OPEN_MIN + RANGE_MIN:
        memo["why"] = "Building today's 9:30-10:00 ET opening range"
    elif OPEN_MIN + RANGE_MIN <= m_now < CLOSE_MIN:
        memo["why"] = "Watching every 5m candle for a breakout of the opening range"
    else:
        memo["why"] = "Waiting for the New York open (9:30 ET)"
    if n:
        memo["why"] += f" · {n} trades so far, {wins} won, {tot:+.2f} USD"
    return events


orb_ny.broker = True
