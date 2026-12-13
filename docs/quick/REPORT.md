# Quick 1-hour long/short trades: walk-forward results (auto-generated)

2026-09-30 to 2026-12-13, 8 coins, decisions every hour. Stop 1.5x ATR(15m), take-profit 1.5x the stop, exit after 1h. Costs 0.12% round trip (perp-style). Retrained daily on past data only; margin chosen from earlier days only.

| Approach | Trades | Win rate | Avg per trade | Net | Max DD | Long/Short | $100 @ 1% risk |
|---|---|---|---|---|---|---|---|
| **Train on last 14 days** | 40 (40.0/day) | 0% | -0.446R | -17.8R | 16.6R | 16L / 24S | $83.58 |
| …first half | 19 (19.0/day) | 0% | -0.810R | -15.4R | 14.1R | 1L / 18S | $85.66 |
| …second half | 21 (21.0/day) | 0% | -0.116R | -2.4R | 3.3R | 15L / 6S | $97.58 |
| …no filter, top 3 every hour | 4218 (72.1/day) | 11% | -0.180R | -759.5R | 782.8R | 1777L / 2441S | $0.04 |
| **Train on all history** | 0 | – | – | – | – | – | – |
| …first half | 0 | – | – | – | – | – | – |
| …second half | 0 | – | – | – | – | – | – |
| …no filter, top 3 every hour | 4218 (72.1/day) | 10% | -0.182R | -766.6R | 774.0R | 1878L / 2340S | $0.04 |

Live: window = all_history, margin = None (NOT trading: no edge after costs)
