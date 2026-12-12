# Quick 1-hour long/short trades: walk-forward results (auto-generated)

2026-09-29 to 2026-12-12, 8 coins, decisions every hour. Stop 1.5x ATR(15m), take-profit 1.5x the stop, exit after 1h. Costs 0.12% round trip (perp-style). Retrained daily on past data only; margin chosen from earlier days only.

| Approach | Trades | Win rate | Avg per trade | Net | Max DD | Long/Short | $100 @ 1% risk |
|---|---|---|---|---|---|---|---|
| **Train on last 14 days** | 84 (28.4/day) | 8% | -0.288R | -24.2R | 25.2R | 36L / 48S | $78.25 |
| …first half | 41 (27.3/day) | 17% | +0.009R | +0.4R | 7.3R | 21L / 20S | $100.19 |
| …second half | 43 (31.3/day) | 0% | -0.572R | -24.6R | 24.4R | 15L / 28S | $78.10 |
| …no filter, top 3 every hour | 4221 (72.1/day) | 11% | -0.177R | -745.5R | 755.3R | 1786L / 2435S | $0.05 |
| **Train on all history** | 25 (25.0/day) | 8% | -0.510R | -12.8R | 15.0R | 12L / 13S | $87.92 |
| …first half | 11 (11.0/day) | 18% | +0.126R | +1.4R | 2.5R | 5L / 6S | $101.36 |
| …second half | 14 (14.0/day) | 0% | -1.010R | -14.1R | 13.0R | 7L / 7S | $86.74 |
| …no filter, top 3 every hour | 4221 (72.1/day) | 11% | -0.175R | -737.3R | 744.9R | 1892L / 2329S | $0.05 |

Live: window = all_history, margin = None (NOT trading: no edge after costs)
