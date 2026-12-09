# Quick 1-hour long/short trades: walk-forward results (auto-generated)

2026-09-26 to 2026-12-09, 8 coins, decisions every hour. Stop 1.5x ATR(15m), take-profit 1.5x the stop, exit after 1h. Costs 0.12% round trip (perp-style). Retrained daily on past data only; margin chosen from earlier days only.

| Approach | Trades | Win rate | Avg per trade | Net | Max DD | Long/Short | $100 @ 1% risk |
|---|---|---|---|---|---|---|---|
| **Train on last 14 days** | 90 (24.0/day) | 13% | -0.148R | -13.3R | 19.9R | 38L / 52S | $87.27 |
| …first half | 44 (44.0/day) | 18% | +0.039R | +1.7R | 6.0R | 15L / 29S | $101.59 |
| …second half | 46 (18.7/day) | 9% | -0.326R | -15.0R | 13.6R | 23L / 23S | $85.91 |
| …no filter, top 3 every hour | 4212 (72.1/day) | 10% | -0.191R | -806.0R | 823.2R | 1818L / 2394S | $0.03 |
| **Train on all history** | 48 (2.0/day) | 10% | -0.305R | -14.6R | 14.5R | 16L / 32S | $86.21 |
| …first half | 24 (1.4/day) | 4% | -0.383R | -9.2R | 9.0R | 11L / 13S | $91.12 |
| …second half | 24 (3.7/day) | 17% | -0.227R | -5.4R | 9.0R | 5L / 19S | $94.61 |
| …no filter, top 3 every hour | 4212 (72.1/day) | 11% | -0.163R | -687.2R | 705.3R | 1846L / 2366S | $0.09 |

Live: window = last_14_days, margin = None (NOT trading: no edge after costs)
