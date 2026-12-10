# Quick 1-hour long/short trades: walk-forward results (auto-generated)

2026-09-27 to 2026-12-10, 8 coins, decisions every hour. Stop 1.5x ATR(15m), take-profit 1.5x the stop, exit after 1h. Costs 0.12% round trip (perp-style). Retrained daily on past data only; margin chosen from earlier days only.

| Approach | Trades | Win rate | Avg per trade | Net | Max DD | Long/Short | $100 @ 1% risk |
|---|---|---|---|---|---|---|---|
| **Train on last 14 days** | 17 (17.0/day) | 0% | -0.286R | -4.9R | 5.7R | 7L / 10S | $95.20 |
| …first half | 8 (8.0/day) | 0% | -0.502R | -4.0R | 4.8R | 6L / 2S | $96.04 |
| …second half | 9 (9.0/day) | 0% | -0.093R | -0.8R | 3.4R | 1L / 8S | $99.14 |
| …no filter, top 3 every hour | 4221 (72.1/day) | 10% | -0.195R | -822.8R | 831.7R | 1824L / 2397S | $0.02 |
| **Train on all history** | 0 | – | – | – | – | – | – |
| …first half | 0 | – | – | – | – | – | – |
| …second half | 0 | – | – | – | – | – | – |
| …no filter, top 3 every hour | 4221 (72.1/day) | 10% | -0.181R | -762.6R | 765.4R | 1879L / 2342S | $0.04 |

Live: window = all_history, margin = None (NOT trading: no edge after costs)
