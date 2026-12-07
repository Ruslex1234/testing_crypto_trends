# Quick 1-hour long/short trades: walk-forward results (auto-generated)

2026-09-24 to 2026-12-07, 8 coins, decisions every hour. Stop 1.5x ATR(15m), take-profit 1.5x the stop, exit after 1h. Costs 0.12% round trip (perp-style). Retrained daily on past data only; margin chosen from earlier days only.

| Approach | Trades | Win rate | Avg per trade | Net | Max DD | Long/Short | $100 @ 1% risk |
|---|---|---|---|---|---|---|---|
| **Train on last 14 days** | 37 (15.1/day) | 11% | -0.317R | -11.7R | 10.9R | 20L / 17S | $88.79 |
| …first half | 18 (18.0/day) | 6% | -0.231R | -4.2R | 3.4R | 14L / 4S | $95.87 |
| …second half | 19 (13.4/day) | 16% | -0.400R | -7.6R | 10.9R | 6L / 13S | $92.61 |
| …no filter, top 3 every hour | 4203 (72.1/day) | 10% | -0.194R | -816.7R | 817.8R | 1847L / 2356S | $0.02 |
| **Train on all history** | 0 | – | – | – | – | – | – |
| …first half | 0 | – | – | – | – | – | – |
| …second half | 0 | – | – | – | – | – | – |
| …no filter, top 3 every hour | 4203 (72.1/day) | 11% | -0.174R | -732.7R | 736.7R | 2036L / 2167S | $0.06 |

Live: window = all_history, margin = None (NOT trading: no edge after costs)
