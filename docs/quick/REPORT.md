# Quick 1-hour long/short trades: walk-forward results (auto-generated)

2026-09-28 to 2026-12-11, 8 coins, decisions every hour. Stop 1.5x ATR(15m), take-profit 1.5x the stop, exit after 1h. Costs 0.12% round trip (perp-style). Retrained daily on past data only; margin chosen from earlier days only.

| Approach | Trades | Win rate | Avg per trade | Net | Max DD | Long/Short | $100 @ 1% risk |
|---|---|---|---|---|---|---|---|
| **Train on last 14 days** | 61 (20.9/day) | 8% | -0.355R | -21.6R | 21.5R | 28L / 33S | $80.34 |
| …first half | 28 (20.4/day) | 7% | -0.312R | -8.7R | 8.6R | 19L / 9S | $91.53 |
| …second half | 33 (22.0/day) | 9% | -0.391R | -12.9R | 15.4R | 9L / 24S | $87.77 |
| …no filter, top 3 every hour | 4224 (72.1/day) | 10% | -0.193R | -816.4R | 817.6R | 1843L / 2381S | $0.02 |
| **Train on all history** | 0 | – | – | – | – | – | – |
| …first half | 0 | – | – | – | – | – | – |
| …second half | 0 | – | – | – | – | – | – |
| …no filter, top 3 every hour | 4224 (72.1/day) | 10% | -0.185R | -782.3R | 785.7R | 1892L / 2332S | $0.03 |

Live: window = all_history, margin = None (NOT trading: no edge after costs)
