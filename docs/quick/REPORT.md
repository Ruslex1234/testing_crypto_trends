# Quick 1-hour long/short trades: walk-forward results (auto-generated)

2026-10-14 to 2026-12-27, 8 coins, decisions every hour. Stop 1.5x ATR(15m), take-profit 1.5x the stop, exit after 1h. Costs 0.12% round trip (perp-style). Retrained daily on past data only; margin chosen from earlier days only.

| Approach | Trades | Win rate | Avg per trade | Net | Max DD | Long/Short | $100 @ 1% risk |
|---|---|---|---|---|---|---|---|
| **Train on last 14 days** | 0 | – | – | – | – | – | – |
| …first half | 0 | – | – | – | – | – | – |
| …second half | 0 | – | – | – | – | – | – |
| …no filter, top 3 every hour | 4164 (71.5/day) | 11% | -0.175R | -730.5R | 741.0R | 1723L / 2441S | $0.06 |
| **Train on all history** | 48 (24.5/day) | 2% | -0.288R | -13.8R | 13.6R | 19L / 29S | $86.96 |
| …first half | 24 (18.6/day) | 0% | -0.475R | -11.4R | 11.2R | 13L / 11S | $89.17 |
| …second half | 24 (24.0/day) | 4% | -0.101R | -2.4R | 6.0R | 6L / 18S | $97.53 |
| …no filter, top 3 every hour | 4164 (71.5/day) | 11% | -0.134R | -558.5R | 569.4R | 1701L / 2463S | $0.33 |

Live: window = last_14_days, margin = None (NOT trading: no edge after costs)
