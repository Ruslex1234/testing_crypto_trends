# Day Trading Lab (auto-generated)

2024-11-30 to 2026-11-29, 5m candles, 8 coins, long and short, stops on every trade. Settings chosen on YEAR 1 only; YEAR 2 is the honest result. Returns are per coin at 1x, averaged across coins. Runtime 42s.

Buy and hold for reference (average of coins): year 1 -33.7%, year 2 -49.3%.

## Each strategy's best year 1 setting, judged on year 2 (fees 0.08% round trip)

| Strategy | Chart | Setting | Trades/day (8 coins) | Win | Avg/trade | Year 1 | **Year 2** | Coins up in Y2 | Y2 Sharpe | Variants up in Y2 |
|---|---|---|---|---|---|---|---|---|---|---|
| Opening range breakout, New York open | 5m | {"range": 30, "rr": null} | 7.9 | 40% | +4.2 bp | +22.6% | **+2.2%** | 5/8 | -0.03 | 6/9 |
| Intraday momentum: early return -> last 30 min | 5m | {"clock": "utc", "sig": "first30", "min": 0.003, "shorts": false} | 1.8 | 42% | -4.1 bp | +0.2% | **-6.7%** | 0/8 | -2.15 | 0/16 |
| Volatility breakout (Larry Williams), flat at day end | 15m | {"k": 0.7, "filter": false, "shorts": false, "stop": null} | 1.8 | 46% | +17.4 bp | +35.5% | **-7.9%** | 2/8 | -0.34 | 6/24 |
| RSI(2) pullback with the trend (Connors) | 1h | {"lo": 5, "shorts": false} | 1.6 | 59% | -4.5 bp | +2.2% | **-8.7%** | 1/8 | -0.93 | 0/8 |
| Asia range breakout (London / NY session) | 5m | {"rr": 1.5, "end": 21} | 7.5 | 45% | -3.0 bp | -13.9% | **-9.4%** | 2/8 | -0.35 | 3/6 |
| Supertrend flips | 1h | {"mult": 2.0, "shorts": true} | 8.0 | 35% | +1.0 bp | +15.1% | **-13.7%** | 3/8 | -0.34 | 0/8 |
| Donchian channel breakout | 1h | {"n": 55, "shorts": false} | 1.1 | 21% | -18.0 bp | -5.1% | **-17.2%** | 2/8 | -1.45 | 0/8 |
| EMA crossover + 200 EMA filter | 1h | {"fast": 9, "slow": 21, "shorts": false} | 3.8 | 20% | -5.2 bp | -9.5% | **-20.8%** | 0/8 | -0.67 | 0/16 |
| Bollinger squeeze breakout | 1h | {"shorts": true} | 3.9 | 31% | -10.8 bp | -1.7% | **-32.2%** | 0/8 | -1.56 | 0/2 |
| MACD cross + 200 EMA filter | 1h | {"shorts": true} | 11.2 | 28% | -4.2 bp | -20.3% | **-36.0%** | 0/8 | -0.98 | 0/4 |
| Anchored VWAP trend | 15m | {"shorts": false} | 28.0 | 20% | -8.3 bp | -60.8% | **-74.8%** | 0/8 | -3.64 | 0/2 |

## How fees change the picture (same picks, year 2)

| Strategy | 0.04% | 0.08% | 0.12% | 0.20% |
|---|---|---|---|---|
| Volatility breakout (Larry Williams), flat at day end | -4.8% | -7.9% | -11.0% | -16.7% |
| Opening range breakout, New York open | +17.9% | +2.2% | -11.4% | -33.4% |
| Asia range breakout (London / NY session) | +3.8% | -9.4% | -20.9% | -39.7% |
| Intraday momentum: early return -> last 30 min | -4.2% | -6.7% | -9.1% | -13.8% |
| Supertrend flips | -0.5% | -13.7% | -25.2% | -43.7% |
| EMA crossover + 200 EMA filter | -15.1% | -20.8% | -26.1% | -35.7% |
| RSI(2) pullback with the trend (Connors) | -6.0% | -8.7% | -11.3% | -16.3% |
| Bollinger squeeze breakout | -27.3% | -32.2% | -36.8% | -45.0% |
| MACD cross + 200 EMA filter | -21.5% | -36.0% | -47.9% | -65.4% |
| Donchian channel breakout | -15.6% | -17.2% | -18.7% | -21.6% |
| Anchored VWAP trend | -57.7% | -74.8% | -85.0% | -94.7% |

## Verdict

**Nothing passed.** No classic day trading strategy was positive in both years on 5+ coins after 0.08% fees with a year 2 Sharpe above 0.5.
