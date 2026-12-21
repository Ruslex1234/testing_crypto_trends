# Day Trading Lab (auto-generated)

2024-12-21 to 2026-12-20, 5m candles, 8 coins, long and short, stops on every trade. Settings chosen on YEAR 1 only; YEAR 2 is the honest result. Returns are per coin at 1x, averaged across coins. Runtime 55s.

Buy and hold for reference (average of coins): year 1 -38.7%, year 2 -53.0%.

## Each strategy's best year 1 setting, judged on year 2 (fees 0.08% round trip)

| Strategy | Chart | Setting | Trades/day (8 coins) | Win | Avg/trade | Year 1 | **Year 2** | Coins up in Y2 | Y2 Sharpe | Variants up in Y2 |
|---|---|---|---|---|---|---|---|---|---|---|
| Supertrend flips | 1h | {"mult": 2.0, "shorts": true} | 7.9 | 36% | +4.6 bp | +15.4% | **+10.9%** | 5/8 | 0.09 | 1/8 |
| Intraday momentum: early return -> last 30 min | 5m | {"clock": "utc", "sig": "first30", "min": 0.003, "shorts": false} | 1.8 | 43% | -3.9 bp | -0.1% | **-6.0%** | 0/8 | -1.66 | 0/16 |
| RSI(2) pullback with the trend (Connors) | 1h | {"lo": 5, "shorts": false} | 1.6 | 58% | -5.7 bp | -0.5% | **-8.1%** | 1/8 | -0.87 | 0/8 |
| Opening range breakout, New York open | 5m | {"range": 60, "rr": 2.0} | 7.5 | 43% | +0.9 bp | +9.2% | **-8.1%** | 4/8 | -0.47 | 1/9 |
| Volatility breakout (Larry Williams), flat at day end | 15m | {"k": 0.7, "filter": false, "shorts": true, "stop": 2.0} | 3.7 | 33% | +7.4 bp | +32.9% | **-9.5%** | 1/8 | -0.40 | 6/24 |
| EMA crossover + 200 EMA filter | 1h | {"fast": 9, "slow": 21, "shorts": false} | 3.7 | 20% | -6.1 bp | -15.9% | **-17.6%** | 0/8 | -0.56 | 0/16 |
| Donchian channel breakout | 1h | {"n": 55, "shorts": false} | 1.1 | 21% | -14.7 bp | +0.1% | **-18.3%** | 2/8 | -1.42 | 1/8 |
| Asia range breakout (London / NY session) | 5m | {"rr": 2.0, "end": 21} | 7.5 | 44% | -2.4 bp | -3.7% | **-19.8%** | 0/8 | -0.58 | 1/6 |
| Bollinger squeeze breakout | 1h | {"shorts": true} | 3.9 | 31% | -9.9 bp | -2.6% | **-29.9%** | 0/8 | -1.42 | 0/2 |
| MACD cross + 200 EMA filter | 1h | {"shorts": true} | 11.1 | 28% | -2.3 bp | -7.6% | **-31.6%** | 0/8 | -0.81 | 0/4 |
| Anchored VWAP trend | 15m | {"shorts": false} | 28.0 | 20% | -8.4 bp | -57.9% | **-76.4%** | 0/8 | -3.80 | 0/2 |

## How fees change the picture (same picks, year 2)

| Strategy | 0.04% | 0.08% | 0.12% | 0.20% |
|---|---|---|---|---|
| Volatility breakout (Larry Williams), flat at day end | -3.2% | -9.5% | -15.3% | -25.8% |
| Opening range breakout, New York open | +5.0% | -8.1% | -19.6% | -38.4% |
| Asia range breakout (London / NY session) | -8.1% | -19.8% | -29.9% | -46.6% |
| Intraday momentum: early return -> last 30 min | -3.3% | -6.0% | -8.6% | -13.7% |
| Supertrend flips | +27.7% | +10.9% | -3.6% | -27.3% |
| EMA crossover + 200 EMA filter | -11.8% | -17.6% | -23.1% | -32.9% |
| RSI(2) pullback with the trend (Connors) | -5.4% | -8.1% | -10.7% | -15.6% |
| Bollinger squeeze breakout | -24.8% | -29.9% | -34.6% | -43.2% |
| MACD cross + 200 EMA filter | -16.1% | -31.6% | -44.3% | -63.0% |
| Donchian channel breakout | -16.7% | -18.3% | -19.8% | -22.8% |
| Anchored VWAP trend | -60.5% | -76.4% | -85.9% | -95.0% |

## Verdict

**Nothing passed.** No classic day trading strategy was positive in both years on 5+ coins after 0.08% fees with a year 2 Sharpe above 0.5.
