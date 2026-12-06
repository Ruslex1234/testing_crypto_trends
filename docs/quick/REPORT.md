# Quick 1-hour long/short trades: walk-forward results (auto-generated)

2026-09-23 to 2026-12-06, 8 coins, decisions every hour. Stop 1.5x ATR(15m), take-profit 1.5x the stop, exit after 1h. Costs 0.12% round trip (perp-style). Retrained daily on past data only; margin chosen from earlier days only.

| Approach | Trades | Win rate | Avg per trade | Net | Max DD | Long/Short | $100 @ 1% risk |
|---|---|---|---|---|---|---|---|
| **Train on last 14 days** | 34 (13.8/day) | 9% | -0.339R | -11.5R | 10.1R | 18L / 16S | $88.98 |
| …first half | 15 (15.0/day) | 7% | -0.324R | -4.9R | 3.4R | 14L / 1S | $95.20 |
| …second half | 19 (12.7/day) | 11% | -0.352R | -6.7R | 9.5R | 4L / 15S | $93.47 |
| …no filter, top 3 every hour | 4200 (72.1/day) | 10% | -0.194R | -815.5R | 819.1R | 1853L / 2347S | $0.02 |
| **Train on all history** | 15 (1.6/day) | 0% | -0.702R | -10.5R | 11.0R | 3L / 12S | $89.94 |
| …first half | 6 (6.0/day) | 0% | -0.085R | -0.5R | 1.0R | 0L / 6S | $99.49 |
| …second half | 9 (1.0/day) | 0% | -1.114R | -10.0R | 8.8R | 3L / 6S | $90.41 |
| …no filter, top 3 every hour | 4200 (72.1/day) | 11% | -0.176R | -739.4R | 742.1R | 1996L / 2204S | $0.05 |

Live: window = all_history, margin = None (NOT trading: no edge after costs)
