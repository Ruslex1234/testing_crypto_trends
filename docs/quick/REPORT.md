# Quick 1-hour long/short trades: walk-forward results (auto-generated)

2026-09-22 to 2026-12-05, 8 coins, decisions every hour. Stop 1.5x ATR(15m), take-profit 1.5x the stop, exit after 1h. Costs 0.12% round trip (perp-style). Retrained daily on past data only; margin chosen from earlier days only.

| Approach | Trades | Win rate | Avg per trade | Net | Max DD | Long/Short | $100 @ 1% risk |
|---|---|---|---|---|---|---|---|
| **Train on last 14 days** | 31 (12.6/day) | 10% | -0.275R | -8.5R | 9.5R | 16L / 15S | $91.73 |
| …first half | 13 (13.0/day) | 8% | -0.217R | -2.8R | 2.1R | 12L / 1S | $97.18 |
| …second half | 18 (12.0/day) | 11% | -0.317R | -5.7R | 9.5R | 4L / 14S | $94.39 |
| …no filter, top 3 every hour | 4203 (72.1/day) | 11% | -0.194R | -814.2R | 817.7R | 1879L / 2324S | $0.03 |
| **Train on all history** | 0 | – | – | – | – | – | – |
| …first half | 0 | – | – | – | – | – | – |
| …second half | 0 | – | – | – | – | – | – |
| …no filter, top 3 every hour | 4203 (72.1/day) | 11% | -0.172R | -724.0R | 728.7R | 1980L / 2223S | $0.06 |

Live: window = all_history, margin = None (NOT trading: no edge after costs)
