# Day Trading Lab (auto-generated)

2024-12-28 to 2026-12-27, 5m candles, 8 coins, long and short, stops on every trade. Settings chosen on YEAR 1 only; YEAR 2 is the honest result. Returns are per coin at 1x, averaged across coins. Runtime 41s.

Buy and hold for reference (average of coins): year 1 -36.1%, year 2 -52.7%.

## Each strategy's best year 1 setting, judged on year 2 (fees 0.08% round trip)

| Strategy | Chart | Setting | Trades/day (8 coins) | Win | Avg/trade | Year 1 | **Year 2** | Coins up in Y2 | Y2 Sharpe | Variants up in Y2 |
|---|---|---|---|---|---|---|---|---|---|---|
| Supertrend flips | 1h | {"mult": 2.0, "shorts": true} | 7.9 | 36% | +5.1 bp | +10.2% | **+18.2%** | 5/8 | 0.22 | 1/8 |
| Volatility breakout (Larry Williams), flat at day end | 15m | {"k": 0.7, "filter": true, "shorts": false, "stop": null} | 0.8 | 50% | +33.3 bp | +13.2% | **+8.8%** | 6/8 | 0.45 | 6/24 |
| Intraday momentum: early return -> last 30 min | 5m | {"clock": "utc", "sig": "first30", "min": 0.003, "shorts": false} | 1.8 | 43% | -3.7 bp | +0.0% | **-5.9%** | 0/8 | -1.62 | 0/16 |
| RSI(2) pullback with the trend (Connors) | 1h | {"lo": 5, "shorts": false} | 1.6 | 58% | -5.3 bp | -0.0% | **-7.9%** | 1/8 | -0.84 | 0/8 |
| Opening range breakout, New York open | 5m | {"range": 60, "rr": 2.0} | 7.5 | 44% | +1.9 bp | +19.1% | **-9.7%** | 3/8 | -0.55 | 1/9 |
| EMA crossover + 200 EMA filter | 1h | {"fast": 9, "slow": 21, "shorts": false} | 3.7 | 20% | -5.1 bp | -14.8% | **-16.1%** | 0/8 | -0.49 | 0/16 |
| Asia range breakout (London / NY session) | 5m | {"rr": 2.0, "end": 21} | 7.5 | 44% | -1.9 bp | -2.4% | **-18.0%** | 0/8 | -0.51 | 3/6 |
| Donchian channel breakout | 1h | {"n": 55, "shorts": false} | 1.1 | 21% | -15.2 bp | +1.3% | **-19.7%** | 2/8 | -1.46 | 1/8 |
| Bollinger squeeze breakout | 1h | {"shorts": true} | 3.8 | 31% | -10.7 bp | -7.7% | **-26.5%** | 1/8 | -1.26 | 0/2 |
| MACD cross + 200 EMA filter | 1h | {"shorts": true} | 11.2 | 28% | -2.1 bp | -9.4% | **-29.5%** | 0/8 | -0.74 | 0/4 |
| Anchored VWAP trend | 15m | {"shorts": false} | 28.0 | 20% | -8.1 bp | -55.7% | **-76.1%** | 0/8 | -3.74 | 0/2 |

## How fees change the picture (same picks, year 2)

| Strategy | 0.04% | 0.08% | 0.12% | 0.20% |
|---|---|---|---|---|
| Volatility breakout (Larry Williams), flat at day end | +10.4% | +8.8% | +7.3% | +4.3% |
| Opening range breakout, New York open | +3.2% | -9.7% | -21.0% | -39.5% |
| Asia range breakout (London / NY session) | -6.2% | -18.0% | -28.4% | -45.4% |
| Intraday momentum: early return -> last 30 min | -3.2% | -5.9% | -8.5% | -13.5% |
| Supertrend flips | +36.1% | +18.2% | +2.7% | -22.6% |
| EMA crossover + 200 EMA filter | -10.2% | -16.1% | -21.7% | -31.7% |
| RSI(2) pullback with the trend (Connors) | -5.2% | -7.9% | -10.6% | -15.8% |
| Bollinger squeeze breakout | -21.2% | -26.5% | -31.4% | -40.3% |
| MACD cross + 200 EMA filter | -13.6% | -29.5% | -42.5% | -61.8% |
| Donchian channel breakout | -18.2% | -19.7% | -21.2% | -24.2% |
| Anchored VWAP trend | -59.9% | -76.1% | -85.7% | -94.9% |

## Verdict

**Nothing passed.** No classic day trading strategy was positive in both years on 5+ coins after 0.08% fees with a year 2 Sharpe above 0.5.
