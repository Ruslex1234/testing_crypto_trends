# Quick 1-hour long/short trades: walk-forward results (auto-generated)

2026-10-11 to 2026-12-24, 8 coins, decisions every hour. Stop 1.5x ATR(15m), take-profit 1.5x the stop, exit after 1h. Costs 0.12% round trip (perp-style). Retrained daily on past data only; margin chosen from earlier days only.

| Approach | Trades | Win rate | Avg per trade | Net | Max DD | Long/Short | $100 @ 1% risk |
|---|---|---|---|---|---|---|---|
| **Train on last 14 days** | 16 (16.0/day) | 19% | -0.423R | -6.8R | 6.8R | 9L / 7S | $93.38 |
| …first half | 7 (7.0/day) | 0% | -0.728R | -5.1R | 5.1R | 2L / 5S | $95.00 |
| …second half | 9 (9.0/day) | 33% | -0.186R | -1.7R | 5.2R | 7L / 2S | $98.29 |
| …no filter, top 3 every hour | 4164 (71.5/day) | 11% | -0.170R | -708.4R | 714.7R | 1721L / 2443S | $0.07 |
| **Train on all history** | 0 | – | – | – | – | – | – |
| …first half | 0 | – | – | – | – | – | – |
| …second half | 0 | – | – | – | – | – | – |
| …no filter, top 3 every hour | 4164 (71.5/day) | 11% | -0.162R | -676.3R | 679.8R | 1650L / 2514S | $0.10 |

Live: window = all_history, margin = None (NOT trading: no edge after costs)
