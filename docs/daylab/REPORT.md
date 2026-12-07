# Day Trading Lab (auto-generated)

2024-12-07 to 2026-12-06, 5m candles, 8 coins, long and short, stops on every trade. Settings chosen on YEAR 1 only; YEAR 2 is the honest result. Returns are per coin at 1x, averaged across coins. Runtime 55s.

Buy and hold for reference (average of coins): year 1 -43.7%, year 2 -56.8%.

## Each strategy's best year 1 setting, judged on year 2 (fees 0.08% round trip)

| Strategy | Chart | Setting | Trades/day (8 coins) | Win | Avg/trade | Year 1 | **Year 2** | Coins up in Y2 | Y2 Sharpe | Variants up in Y2 |
|---|---|---|---|---|---|---|---|---|---|---|
| Opening range breakout, New York open | 5m | {"range": 30, "rr": null} | 7.9 | 40% | +3.3 bp | +16.5% | **-0.1%** | 5/8 | -0.10 | 5/9 |
| Intraday momentum: early return -> last 30 min | 5m | {"clock": "utc", "sig": "first30", "min": 0.003, "shorts": false} | 1.8 | 42% | -4.6 bp | -1.5% | **-5.8%** | 0/8 | -1.59 | 0/16 |
| Volatility breakout (Larry Williams), flat at day end | 15m | {"k": 0.7, "filter": false, "shorts": false, "stop": null} | 1.8 | 46% | +15.0 bp | +28.8% | **-7.7%** | 2/8 | -0.33 | 6/24 |
| RSI(2) pullback with the trend (Connors) | 1h | {"lo": 5, "shorts": false} | 1.6 | 59% | -4.3 bp | +3.4% | **-9.4%** | 1/8 | -1.00 | 0/8 |
| Supertrend flips | 1h | {"mult": 2.0, "shorts": true} | 7.9 | 36% | +4.3 bp | +44.5% | **-11.0%** | 3/8 | -0.34 | 0/8 |
| Asia range breakout (London / NY session) | 5m | {"rr": 1.5, "end": 21} | 7.5 | 45% | -1.8 bp | -4.6% | **-13.4%** | 2/8 | -0.44 | 3/6 |
| Donchian channel breakout | 1h | {"n": 55, "shorts": false} | 1.1 | 21% | -13.1 bp | +1.8% | **-18.5%** | 2/8 | -1.49 | 0/8 |
| Bollinger squeeze breakout | 1h | {"shorts": true} | 3.8 | 31% | -8.5 bp | +2.8% | **-28.5%** | 1/8 | -1.34 | 0/2 |
| MACD cross + 200 EMA filter | 1h | {"shorts": true} | 11.2 | 28% | -3.1 bp | -7.8% | **-36.3%** | 0/8 | -0.99 | 0/4 |
| EMA crossover + 200 EMA filter | 15m | {"fast": 20, "slow": 21, "shorts": true} | 27.3 | 19% | -4.0 bp | -8.7% | **-70.2%** | 0/8 | -2.11 | 0/16 |
| Anchored VWAP trend | 15m | {"shorts": false} | 27.9 | 20% | -8.5 bp | -58.6% | **-76.6%** | 0/8 | -3.82 | 0/2 |

## How fees change the picture (same picks, year 2)

| Strategy | 0.04% | 0.08% | 0.12% | 0.20% |
|---|---|---|---|---|
| Volatility breakout (Larry Williams), flat at day end | -4.7% | -7.7% | -10.7% | -16.4% |
| Opening range breakout, New York open | +15.2% | -0.1% | -13.4% | -34.9% |
| Asia range breakout (London / NY session) | -0.9% | -13.4% | -24.4% | -42.3% |
| Intraday momentum: early return -> last 30 min | -3.2% | -5.8% | -8.3% | -13.2% |
| Supertrend flips | +2.7% | -11.0% | -22.8% | -42.0% |
| EMA crossover + 200 EMA filter | -50.3% | -70.2% | -82.1% | -93.6% |
| RSI(2) pullback with the trend (Connors) | -6.8% | -9.4% | -11.9% | -16.7% |
| Bollinger squeeze breakout | -23.4% | -28.5% | -33.3% | -41.9% |
| MACD cross + 200 EMA filter | -21.9% | -36.3% | -48.1% | -65.6% |
| Donchian channel breakout | -17.0% | -18.5% | -20.0% | -22.9% |
| Anchored VWAP trend | -60.8% | -76.6% | -86.1% | -95.0% |

## Verdict

**Nothing passed.** No classic day trading strategy was positive in both years on 5+ coins after 0.08% fees with a year 2 Sharpe above 0.5.
