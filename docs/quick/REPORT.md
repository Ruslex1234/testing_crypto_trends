# Quick 1-hour long/short trades: walk-forward results (auto-generated)

2026-09-25 to 2026-12-08, 8 coins, decisions every hour. Stop 1.5x ATR(15m), take-profit 1.5x the stop, exit after 1h. Costs 0.12% round trip (perp-style). Retrained daily on past data only; margin chosen from earlier days only.

| Approach | Trades | Win rate | Avg per trade | Net | Max DD | Long/Short | $100 @ 1% risk |
|---|---|---|---|---|---|---|---|
| **Train on last 14 days** | 46 (18.7/day) | 9% | -0.326R | -15.0R | 13.6R | 23L / 23S | $85.91 |
| …first half | 23 (22.1/day) | 4% | -0.192R | -4.4R | 5.5R | 15L / 8S | $95.60 |
| …second half | 23 (17.2/day) | 13% | -0.460R | -10.6R | 11.9R | 8L / 15S | $89.87 |
| …no filter, top 3 every hour | 4209 (72.1/day) | 10% | -0.193R | -812.4R | 813.1R | 1839L / 2370S | $0.03 |
| **Train on all history** | 6 (2.1/day) | 17% | -0.717R | -4.3R | 4.2R | 3L / 3S | $95.75 |
| …first half | 3 (3.0/day) | 0% | -0.910R | -2.7R | 1.4R | 2L / 1S | $97.29 |
| …second half | 3 (3.0/day) | 33% | -0.524R | -1.6R | 1.5R | 1L / 2S | $98.41 |
| …no filter, top 3 every hour | 4209 (72.1/day) | 11% | -0.171R | -718.7R | 730.5R | 1953L / 2256S | $0.07 |

Live: window = all_history, margin = None (NOT trading: no edge after costs)
