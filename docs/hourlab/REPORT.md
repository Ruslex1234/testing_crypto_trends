# Hour Lab: betting for or against each coin over the next hour (auto-generated)

Data: binance, 2024-12-11 to 2026-12-01, 138,152 coin-hours across 8 coins. Walk forward, retrained weekly on past data only. Runtime 122s.

Prediction quality (information coefficient, correlation of prediction with the next hour): **+0.0017**. Anything under +0.02 is too weak to pay fees.

## Does a stronger signal mean a better bet? (gross, before fees)

| Signal strength bucket | Bets | Hit rate | Avg move captured |
|---|---|---|---|
| 0.000-0.098 | 57,588 | 49.2% | -0.1 bp |
| 0.098-0.210 | 34,553 | 49.8% | +0.4 bp |
| 0.210-0.293 | 11,518 | 50.9% | +1.3 bp |
| 0.293-0.375 | 5,759 | 49.6% | -1.1 bp |
| 0.375-0.554 | 4,607 | 49.2% | -0.1 bp |
| 0.554-1.175 | 1,152 | 48.9% | -1.1 bp |

1 bp = 0.01%. Round trip fees are 4 to 20 bp, so a bucket needs a gross edge above that.

## Best model settings at each fee level

| Fees | Take top | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 | Max DD $ |
|---|---|---|---|---|---|---|---|---|---|
| 0.04% (perp maker both sides) | 20% | stop 2x hourly vol | 37.5 | 47% | -3.2 bp | -3.8 | -2.7 | $-1.51 | $1057 |
| 0.04% (perp maker both sides) | 20% | stop 3x hourly vol | 37.5 | 47% | -3.4 bp | -4.2 | -2.6 | $-1.58 | $1107 |
| 0.04% (perp maker both sides) | 20% | no stop | 37.5 | 47% | -3.4 bp | -4.7 | -2.3 | $-1.61 | $1136 |
| 0.08% (maker in, taker out) | 20% | stop 2x hourly vol | 37.5 | 43% | -7.2 bp | -7.8 | -6.7 | $-3.39 | $2087 |
| 0.08% (maker in, taker out) | 20% | stop 3x hourly vol | 37.5 | 44% | -7.4 bp | -8.2 | -6.6 | $-3.45 | $2128 |
| 0.08% (maker in, taker out) | 20% | no stop | 37.5 | 44% | -7.4 bp | -8.7 | -6.3 | $-3.48 | $2149 |
| 0.12% (perp taker both sides) | 20% | stop 2x hourly vol | 37.5 | 40% | -11.2 bp | -11.8 | -10.7 | $-5.26 | $3184 |
| 0.12% (perp taker both sides) | 20% | stop 3x hourly vol | 37.5 | 41% | -11.4 bp | -12.2 | -10.6 | $-5.33 | $3223 |
| 0.12% (perp taker both sides) | 20% | no stop | 37.5 | 41% | -11.4 bp | -12.7 | -10.3 | $-5.36 | $3243 |
| 0.20% (taker + slippage) | 20% | stop 2x hourly vol | 37.5 | 35% | -19.2 bp | -19.8 | -18.7 | $-9.01 | $5423 |
| 0.20% (taker + slippage) | 20% | stop 3x hourly vol | 37.5 | 35% | -19.4 bp | -20.2 | -18.6 | $-9.08 | $5463 |
| 0.20% (taker + slippage) | 20% | no stop | 37.5 | 35% | -19.4 bp | -20.7 | -18.3 | $-9.11 | $5480 |

## Simple rules (no machine learning), at 0.08% fees

| Rule | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 |
|---|---|---|---|---|---|---|---|
| Funding contrarian (|funding|>0.03%) | stop 3x hourly vol | 0.8 | 48% | -0.6 bp | -6.4 | +12.2 | $-0.01 |
| Follow strong last hour (|z|>2) | no stop | 12.3 | 44% | -3.1 bp | -0.9 | -5.1 | $-0.47 |
| OI up + price up: follow | stop 2x hourly vol | 9.4 | 43% | -6.1 bp | -4.7 | -7.8 | $-0.71 |
| Crowd contrarian (fade crowd long/short) | stop 2x hourly vol | 174.3 | 43% | -7.5 bp | -7.4 | -7.5 | $-16.25 |
| Taker flow: follow aggressive side | stop 2x hourly vol | 60.3 | 40% | -7.7 bp | -7.5 | -7.8 | $-5.77 |
| Momentum: follow last hour | stop 2x hourly vol | 190.2 | 41% | -7.7 bp | -7.6 | -7.9 | $-18.42 |
| CRT 1h sweep (trade the reclaim) | stop 2x hourly vol | 72.1 | 43% | -8.0 bp | -8.5 | -7.5 | $-7.19 |
| Taker flow: fade aggressive side | stop 3x hourly vol | 60.3 | 44% | -8.1 bp | -8.1 | -8.1 | $-6.11 |
| Reversal: fade last hour | no stop | 190.2 | 44% | -8.2 bp | -8.3 | -8.1 | $-19.44 |
| Hour of day seasonality (past only) | stop 2x hourly vol | 58.4 | 43% | -8.2 bp | -7.6 | -9.1 | $-5.99 |
| BTC leads: alts follow BTC's last hour | stop 2x hourly vol | 19.1 | 42% | -8.9 bp | -9.0 | -8.8 | $-2.12 |
| CRT 4h sweep (trade the reclaim) | no stop | 17.7 | 41% | -8.9 bp | -9.5 | -8.3 | $-1.98 |
| Fade strong last hour (|z|>2) | stop 2x hourly vol | 12.3 | 45% | -12.6 bp | -14.3 | -11.0 | $-1.93 |

## Honest pick

Chosen on the FIRST half only (fees 0.08%): take top all of signals, stop 2x hourly vol. Second half (unseen when choosing): **-8.2 bp per bet**, 191.7 bets/day, $-19.01/day on $1,000 over the whole period.

| Coin | Bets | Win | Avg net | 2nd half |
|---|---|---|---|---|
| BTC | 14397 | 38% | -7.5 bp | -7.5 |
| ETH | 14397 | 41% | -7.3 bp | -7.9 |
| SOL | 14397 | 43% | -7.9 bp | -7.5 |
| XRP | 14397 | 42% | -9.0 bp | -9.2 |
| DOGE | 14397 | 43% | -7.9 bp | -8.4 |
| ADA | 14397 | 44% | -7.6 bp | -7.7 |
| AVAX | 14397 | 43% | -8.3 bp | -8.3 |
| LINK | 14397 | 44% | -8.0 bp | -9.3 |

**Live decision:** NO TRADE: no setting kept a positive edge after 0.08% fees on data it was not tuned on.
