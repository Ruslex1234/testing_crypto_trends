# Hour Lab: betting for or against each coin over the next hour (auto-generated)

Data: binance, 2024-12-07 to 2026-11-28, 138,552 coin-hours across 8 coins. Walk forward, retrained weekly on past data only. Runtime 98s.

Prediction quality (information coefficient, correlation of prediction with the next hour): **+0.0019**. Anything under +0.02 is too weak to pay fees.

## Does a stronger signal mean a better bet? (gross, before fees)

| Signal strength bucket | Bets | Hit rate | Avg move captured |
|---|---|---|---|
| 0.000-0.097 | 57,788 | 49.8% | +0.3 bp |
| 0.097-0.209 | 34,673 | 49.9% | +0.9 bp |
| 0.209-0.290 | 11,558 | 48.9% | -0.5 bp |
| 0.290-0.371 | 5,779 | 48.9% | -0.9 bp |
| 0.371-0.550 | 4,623 | 49.4% | -0.9 bp |
| 0.550-1.147 | 1,156 | 51.4% | +3.3 bp |

1 bp = 0.01%. Round trip fees are 4 to 20 bp, so a bucket needs a gross edge above that.

## Best model settings at each fee level

| Fees | Take top | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 | Max DD $ |
|---|---|---|---|---|---|---|---|---|---|
| 0.04% (perp maker both sides) | 1% | no stop | 1.9 | 48% | -2.3 bp | +1.6 | -5.7 | $-0.06 | $136 |
| 0.04% (perp maker both sides) | 5% | stop 3x hourly vol | 9.3 | 47% | -3.1 bp | -2.5 | -3.7 | $-0.36 | $266 |
| 0.04% (perp maker both sides) | 5% | no stop | 9.3 | 47% | -3.4 bp | -2.8 | -3.8 | $-0.39 | $293 |
| 0.08% (maker in, taker out) | 1% | no stop | 1.9 | 46% | -6.3 bp | -2.4 | -9.7 | $-0.15 | $172 |
| 0.08% (maker in, taker out) | 5% | stop 3x hourly vol | 9.3 | 44% | -7.1 bp | -6.5 | -7.7 | $-0.83 | $510 |
| 0.08% (maker in, taker out) | 5% | no stop | 9.3 | 45% | -7.4 bp | -6.8 | -7.8 | $-0.85 | $525 |
| 0.12% (perp taker both sides) | 1% | no stop | 1.9 | 43% | -10.3 bp | -6.4 | -13.7 | $-0.25 | $210 |
| 0.12% (perp taker both sides) | 5% | stop 3x hourly vol | 9.3 | 42% | -11.1 bp | -10.5 | -11.7 | $-1.29 | $785 |
| 0.12% (perp taker both sides) | 5% | no stop | 9.3 | 42% | -11.4 bp | -10.8 | -11.8 | $-1.31 | $800 |
| 0.20% (taker + slippage) | 1% | no stop | 1.9 | 37% | -18.3 bp | -14.4 | -21.7 | $-0.44 | $289 |
| 0.20% (taker + slippage) | 5% | stop 3x hourly vol | 9.3 | 37% | -19.1 bp | -18.5 | -19.7 | $-2.22 | $1336 |
| 0.20% (taker + slippage) | 5% | no stop | 9.3 | 37% | -19.4 bp | -18.8 | -19.8 | $-2.24 | $1351 |

## Simple rules (no machine learning), at 0.08% fees

| Rule | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 |
|---|---|---|---|---|---|---|---|
| Funding contrarian (|funding|>0.03%) | stop 3x hourly vol | 0.8 | 48% | -0.8 bp | -5.3 | +8.7 | $-0.01 |
| Follow strong last hour (|z|>2) | no stop | 12.3 | 43% | -3.2 bp | -0.5 | -5.9 | $-0.50 |
| OI up + price up: follow | stop 2x hourly vol | 9.5 | 43% | -5.5 bp | -2.9 | -8.7 | $-0.65 |
| Crowd contrarian (fade crowd long/short) | stop 2x hourly vol | 174.7 | 43% | -7.4 bp | -7.3 | -7.5 | $-16.21 |
| Taker flow: follow aggressive side | stop 2x hourly vol | 60.1 | 40% | -7.6 bp | -7.4 | -7.9 | $-5.75 |
| Momentum: follow last hour | stop 2x hourly vol | 190.5 | 41% | -7.7 bp | -7.3 | -8.0 | $-18.24 |
| Hour of day seasonality (past only) | stop 3x hourly vol | 67.1 | 43% | -8.0 bp | -7.3 | -8.9 | $-6.71 |
| CRT 1h sweep (trade the reclaim) | no stop | 72.2 | 43% | -8.0 bp | -8.4 | -7.6 | $-7.22 |
| Taker flow: fade aggressive side | stop 3x hourly vol | 60.1 | 44% | -8.1 bp | -8.2 | -8.0 | $-6.08 |
| Reversal: fade last hour | no stop | 190.5 | 44% | -8.3 bp | -8.6 | -8.0 | $-19.72 |
| BTC leads: alts follow BTC's last hour | stop 2x hourly vol | 19.4 | 42% | -8.4 bp | -6.8 | -9.7 | $-2.04 |
| CRT 4h sweep (trade the reclaim) | no stop | 17.7 | 41% | -8.8 bp | -9.4 | -8.3 | $-1.96 |
| Fade strong last hour (|z|>2) | stop 2x hourly vol | 12.3 | 45% | -12.2 bp | -14.2 | -10.2 | $-1.87 |

## Honest pick

Chosen on the FIRST half only (fees 0.08%): take top 1% of signals, no stop. Second half (unseen when choosing): **-9.7 bp per bet**, 1.9 bets/day, $-0.15/day on $1,000 over the whole period.

| Coin | Bets | Win | Avg net | 2nd half |
|---|---|---|---|---|
| BTC | 168 | 40% | -7.9 bp | -10.3 |
| ETH | 140 | 47% | +1.0 bp | +5.1 |
| SOL | 136 | 47% | -1.2 bp | +0.2 |
| XRP | 162 | 45% | -12.2 bp | -14.2 |
| DOGE | 137 | 46% | -3.6 bp | -7.7 |
| ADA | 132 | 43% | -23.1 bp | -32.0 |
| AVAX | 147 | 52% | -0.3 bp | -4.2 |
| LINK | 150 | 45% | -2.9 bp | -13.6 |

**Live decision:** NO TRADE: no setting kept a positive edge after 0.08% fees on data it was not tuned on.
