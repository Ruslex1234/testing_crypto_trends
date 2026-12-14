# Day Trading Lab (auto-generated)

2024-12-14 to 2026-12-13, 5m candles, 8 coins, long and short, stops on every trade. Settings chosen on YEAR 1 only; YEAR 2 is the honest result. Returns are per coin at 1x, averaged across coins. Runtime 29s.

Buy and hold for reference (average of coins): year 1 -43.3%, year 2 -57.2%.

## Each strategy's best year 1 setting, judged on year 2 (fees 0.08% round trip)

| Strategy | Chart | Setting | Trades/day (8 coins) | Win | Avg/trade | Year 1 | **Year 2** | Coins up in Y2 | Y2 Sharpe | Variants up in Y2 |
|---|---|---|---|---|---|---|---|---|---|---|
| Supertrend flips | 1h | {"mult": 2.0, "shorts": true} | 7.9 | 36% | +3.5 bp | +18.8% | **-2.2%** | 4/8 | -0.15 | 0/8 |
| Intraday momentum: early return -> last 30 min | 5m | {"clock": "utc", "sig": "first30", "min": 0.003, "shorts": false} | 1.8 | 42% | -4.7 bp | -1.6% | **-5.9%** | 0/8 | -1.60 | 0/16 |
| Volatility breakout (Larry Williams), flat at day end | 15m | {"k": 0.7, "filter": false, "shorts": false, "stop": null} | 1.8 | 46% | +13.4 bp | +25.4% | **-7.5%** | 2/8 | -0.32 | 6/24 |
| RSI(2) pullback with the trend (Connors) | 1h | {"lo": 5, "shorts": false} | 1.5 | 58% | -5.5 bp | +0.6% | **-8.6%** | 1/8 | -0.93 | 0/8 |
| Opening range breakout, New York open | 5m | {"range": 30, "rr": null} | 7.9 | 39% | +2.4 bp | +23.8% | **-11.8%** | 4/8 | -0.56 | 1/9 |
| Asia range breakout (London / NY session) | 5m | {"rr": 1.5, "end": 21} | 7.5 | 45% | -2.6 bp | -5.8% | **-16.4%** | 1/8 | -0.52 | 3/6 |
| Donchian channel breakout | 1h | {"n": 55, "shorts": false} | 1.1 | 20% | -16.3 bp | -0.7% | **-18.8%** | 2/8 | -1.51 | 0/8 |
| Bollinger squeeze breakout | 1h | {"shorts": true} | 3.9 | 31% | -8.8 bp | +2.1% | **-29.4%** | 1/8 | -1.40 | 0/2 |
| MACD cross + 200 EMA filter | 1h | {"shorts": true} | 11.2 | 28% | -3.2 bp | -9.5% | **-35.7%** | 0/8 | -0.95 | 0/4 |
| EMA crossover + 200 EMA filter | 15m | {"fast": 20, "slow": 21, "shorts": true} | 27.4 | 18% | -4.6 bp | -16.4% | **-71.8%** | 0/8 | -2.19 | 0/16 |
| Anchored VWAP trend | 15m | {"shorts": false} | 28.0 | 20% | -8.6 bp | -59.7% | **-77.1%** | 0/8 | -3.87 | 0/2 |

## How fees change the picture (same picks, year 2)

| Strategy | 0.04% | 0.08% | 0.12% | 0.20% |
|---|---|---|---|---|
| Volatility breakout (Larry Williams), flat at day end | -4.4% | -7.5% | -10.5% | -16.2% |
| Opening range breakout, New York open | +1.8% | -11.8% | -23.5% | -42.5% |
| Asia range breakout (London / NY session) | -4.4% | -16.4% | -27.0% | -44.3% |
| Intraday momentum: early return -> last 30 min | -3.2% | -5.9% | -8.4% | -13.4% |
| Supertrend flips | +12.7% | -2.2% | -15.1% | -35.9% |
| EMA crossover + 200 EMA filter | -52.9% | -71.8% | -83.2% | -94.0% |
| RSI(2) pullback with the trend (Connors) | -6.1% | -8.6% | -11.1% | -15.9% |
| Bollinger squeeze breakout | -24.3% | -29.4% | -34.1% | -42.7% |
| MACD cross + 200 EMA filter | -21.1% | -35.7% | -47.6% | -65.2% |
| Donchian channel breakout | -17.3% | -18.8% | -20.3% | -23.1% |
| Anchored VWAP trend | -61.6% | -77.1% | -86.3% | -95.1% |

## Verdict

**Nothing passed.** No classic day trading strategy was positive in both years on 5+ coins after 0.08% fees with a year 2 Sharpe above 0.5.
