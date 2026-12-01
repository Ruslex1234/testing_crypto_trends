# Hour Lab: betting for or against each coin over the next hour (auto-generated)

Data: binance, 2024-12-09 to 2026-11-29, 138,360 coin-hours across 8 coins. Walk forward, retrained weekly on past data only. Runtime 92s.

Prediction quality (information coefficient, correlation of prediction with the next hour): **+0.0038**. Anything under +0.02 is too weak to pay fees.

## Does a stronger signal mean a better bet? (gross, before fees)

| Signal strength bucket | Bets | Hit rate | Avg move captured |
|---|---|---|---|
| 0.000-0.097 | 57,692 | 49.6% | -0.2 bp |
| 0.097-0.208 | 34,615 | 49.4% | +0.1 bp |
| 0.208-0.290 | 11,538 | 49.7% | +0.5 bp |
| 0.290-0.371 | 5,769 | 49.7% | +0.9 bp |
| 0.371-0.556 | 4,616 | 51.0% | +1.8 bp |
| 0.556-1.045 | 1,154 | 45.8% | -6.9 bp |

1 bp = 0.01%. Round trip fees are 4 to 20 bp, so a bucket needs a gross edge above that.

## Best model settings at each fee level

| Fees | Take top | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 | Max DD $ |
|---|---|---|---|---|---|---|---|---|---|
| 0.04% (perp maker both sides) | 20% | no stop | 37.2 | 47% | -3.2 bp | -4.8 | -1.8 | $-1.50 | $1062 |
| 0.04% (perp maker both sides) | 5% | no stop | 9.4 | 47% | -3.3 bp | -4.4 | -2.3 | $-0.38 | $260 |
| 0.04% (perp maker both sides) | 20% | stop 3x hourly vol | 37.2 | 46% | -3.4 bp | -4.4 | -2.4 | $-1.56 | $1072 |
| 0.08% (maker in, taker out) | 20% | no stop | 37.2 | 43% | -7.2 bp | -8.8 | -5.8 | $-3.35 | $2021 |
| 0.08% (maker in, taker out) | 5% | no stop | 9.4 | 44% | -7.3 bp | -8.4 | -6.3 | $-0.85 | $520 |
| 0.08% (maker in, taker out) | 20% | stop 3x hourly vol | 37.2 | 43% | -7.4 bp | -8.4 | -6.4 | $-3.42 | $2059 |
| 0.12% (perp taker both sides) | 20% | no stop | 37.2 | 40% | -11.2 bp | -12.8 | -9.8 | $-5.21 | $3137 |
| 0.12% (perp taker both sides) | 5% | no stop | 9.4 | 41% | -11.3 bp | -12.4 | -10.3 | $-1.32 | $798 |
| 0.12% (perp taker both sides) | 20% | stop 3x hourly vol | 37.2 | 40% | -11.4 bp | -12.4 | -10.4 | $-5.28 | $3174 |
| 0.20% (taker + slippage) | 20% | no stop | 37.2 | 34% | -19.2 bp | -20.8 | -17.8 | $-8.93 | $5368 |
| 0.20% (taker + slippage) | 5% | no stop | 9.4 | 37% | -19.3 bp | -20.4 | -18.3 | $-2.26 | $1360 |
| 0.20% (taker + slippage) | 20% | stop 3x hourly vol | 37.2 | 34% | -19.4 bp | -20.4 | -18.4 | $-8.99 | $5406 |

## Simple rules (no machine learning), at 0.08% fees

| Rule | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 |
|---|---|---|---|---|---|---|---|
| Funding contrarian (|funding|>0.03%) | stop 3x hourly vol | 0.8 | 48% | -0.6 bp | -5.8 | +10.5 | $-0.01 |
| Follow strong last hour (|z|>2) | no stop | 12.3 | 43% | -3.2 bp | -0.7 | -5.6 | $-0.49 |
| OI up + price up: follow | stop 2x hourly vol | 9.4 | 43% | -5.7 bp | -3.6 | -8.3 | $-0.67 |
| Crowd contrarian (fade crowd long/short) | stop 2x hourly vol | 174.7 | 43% | -7.5 bp | -7.5 | -7.5 | $-16.33 |
| Momentum: follow last hour | stop 2x hourly vol | 190.5 | 41% | -7.7 bp | -7.5 | -7.9 | $-18.28 |
| Taker flow: follow aggressive side | stop 2x hourly vol | 60.3 | 40% | -7.7 bp | -7.6 | -7.8 | $-5.78 |
| CRT 1h sweep (trade the reclaim) | stop 2x hourly vol | 72.2 | 43% | -8.0 bp | -8.6 | -7.5 | $-7.25 |
| Taker flow: fade aggressive side | stop 3x hourly vol | 60.3 | 44% | -8.1 bp | -8.0 | -8.1 | $-6.09 |
| Reversal: fade last hour | no stop | 190.5 | 44% | -8.3 bp | -8.5 | -8.0 | $-19.66 |
| Hour of day seasonality (past only) | stop 3x hourly vol | 61.5 | 43% | -8.4 bp | -7.6 | -9.7 | $-6.46 |
| BTC leads: alts follow BTC's last hour | stop 2x hourly vol | 19.3 | 43% | -8.5 bp | -7.5 | -9.2 | $-2.04 |
| CRT 4h sweep (trade the reclaim) | no stop | 17.8 | 41% | -8.8 bp | -9.3 | -8.3 | $-1.95 |
| Fade strong last hour (|z|>2) | stop 2x hourly vol | 12.3 | 45% | -12.4 bp | -14.4 | -10.5 | $-1.90 |

## Honest pick

Chosen on the FIRST half only (fees 0.08%): take top 1% of signals, no stop. Second half (unseen when choosing): **-13.6 bp per bet**, 1.9 bets/day, $-0.22/day on $1,000 over the whole period.

| Coin | Bets | Win | Avg net | 2nd half |
|---|---|---|---|---|
| BTC | 177 | 39% | -9.7 bp | -11.4 |
| ETH | 143 | 43% | -8.8 bp | -8.7 |
| SOL | 140 | 44% | -9.7 bp | -11.8 |
| XRP | 151 | 45% | -3.9 bp | -11.7 |
| DOGE | 132 | 45% | -13.3 bp | -25.0 |
| ADA | 125 | 50% | +1.9 bp | -3.8 |
| AVAX | 140 | 40% | -19.2 bp | -23.5 |
| LINK | 147 | 44% | -10.5 bp | -12.7 |

**Live decision:** NO TRADE: no setting kept a positive edge after 0.08% fees on data it was not tuned on.
