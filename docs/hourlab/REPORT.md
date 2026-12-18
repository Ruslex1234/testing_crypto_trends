# Hour Lab: betting for or against each coin over the next hour (auto-generated)

Data: binance, 2024-12-26 to 2026-12-17, 138,344 coin-hours across 8 coins. Walk forward, retrained weekly on past data only. Runtime 128s.

Prediction quality (information coefficient, correlation of prediction with the next hour): **+0.0023**. Anything under +0.02 is too weak to pay fees.

## Does a stronger signal mean a better bet? (gross, before fees)

| Signal strength bucket | Bets | Hit rate | Avg move captured |
|---|---|---|---|
| 0.000-0.097 | 57,684 | 49.6% | +0.0 bp |
| 0.097-0.211 | 34,610 | 49.3% | +0.0 bp |
| 0.211-0.293 | 11,537 | 50.4% | +0.3 bp |
| 0.293-0.375 | 5,768 | 47.0% | -3.8 bp |
| 0.375-0.563 | 4,615 | 49.0% | +0.7 bp |
| 0.563-1.364 | 1,154 | 51.4% | +5.4 bp |

1 bp = 0.01%. Round trip fees are 4 to 20 bp, so a bucket needs a gross edge above that.

## Best model settings at each fee level

| Fees | Take top | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 | Max DD $ |
|---|---|---|---|---|---|---|---|---|---|
| 0.04% (perp maker both sides) | 2% | no stop | 3.9 | 47% | +0.1 bp | +2.4 | -2.1 | $+0.00 | $134 |
| 0.04% (perp maker both sides) | 1% | no stop | 2.0 | 47% | -1.7 bp | -1.7 | -1.7 | $-0.04 | $70 |
| 0.04% (perp maker both sides) | 2% | stop 3x hourly vol | 3.9 | 47% | -1.9 bp | -1.6 | -2.1 | $-0.09 | $138 |
| 0.08% (maker in, taker out) | 2% | no stop | 3.9 | 45% | -3.9 bp | -1.6 | -6.1 | $-0.19 | $206 |
| 0.08% (maker in, taker out) | 1% | no stop | 2.0 | 45% | -5.7 bp | -5.7 | -5.7 | $-0.14 | $111 |
| 0.08% (maker in, taker out) | 2% | stop 3x hourly vol | 3.9 | 44% | -5.9 bp | -5.6 | -6.1 | $-0.29 | $209 |
| 0.12% (perp taker both sides) | 2% | no stop | 3.9 | 42% | -7.9 bp | -5.6 | -10.1 | $-0.39 | $281 |
| 0.12% (perp taker both sides) | 1% | no stop | 2.0 | 42% | -9.7 bp | -9.7 | -9.7 | $-0.24 | $153 |
| 0.12% (perp taker both sides) | 2% | stop 3x hourly vol | 3.9 | 42% | -9.9 bp | -9.6 | -10.1 | $-0.48 | $297 |
| 0.20% (taker + slippage) | 2% | no stop | 3.9 | 38% | -15.9 bp | -13.6 | -18.1 | $-0.78 | $471 |
| 0.20% (taker + slippage) | 1% | no stop | 2.0 | 38% | -17.7 bp | -17.7 | -17.7 | $-0.44 | $269 |
| 0.20% (taker + slippage) | 2% | stop 3x hourly vol | 3.9 | 38% | -17.9 bp | -17.6 | -18.1 | $-0.87 | $528 |

## Simple rules (no machine learning), at 0.08% fees

| Rule | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 |
|---|---|---|---|---|---|---|---|
| Funding contrarian (|funding|>0.03%) | stop 3x hourly vol | 0.8 | 49% | +0.1 bp | -1.8 | +10.8 | $+0.00 |
| Follow strong last hour (|z|>2) | no stop | 12.3 | 43% | -3.0 bp | -1.7 | -4.3 | $-0.46 |
| OI up + price up: follow | stop 2x hourly vol | 9.4 | 43% | -6.3 bp | -4.6 | -8.6 | $-0.74 |
| Crowd contrarian (fade crowd long/short) | stop 2x hourly vol | 174.8 | 43% | -7.3 bp | -7.3 | -7.3 | $-15.93 |
| Taker flow: follow aggressive side | stop 2x hourly vol | 60.3 | 40% | -7.4 bp | -7.5 | -7.4 | $-5.59 |
| Momentum: follow last hour | stop 2x hourly vol | 190.1 | 41% | -7.6 bp | -7.5 | -7.7 | $-18.17 |
| BTC leads: alts follow BTC's last hour | stop 2x hourly vol | 20.4 | 43% | -7.8 bp | -7.6 | -8.0 | $-1.99 |
| CRT 1h sweep (trade the reclaim) | stop 2x hourly vol | 72.1 | 43% | -8.2 bp | -8.3 | -8.1 | $-7.35 |
| Reversal: fade last hour | no stop | 190.1 | 44% | -8.3 bp | -8.4 | -8.2 | $-19.76 |
| Taker flow: fade aggressive side | stop 2x hourly vol | 60.3 | 43% | -8.3 bp | -8.1 | -8.5 | $-6.28 |
| Hour of day seasonality (past only) | stop 3x hourly vol | 55.1 | 43% | -8.7 bp | -8.2 | -9.5 | $-6.02 |
| CRT 4h sweep (trade the reclaim) | no stop | 17.8 | 42% | -9.3 bp | -9.2 | -9.4 | $-2.07 |
| Fade strong last hour (|z|>2) | stop 2x hourly vol | 12.3 | 45% | -12.5 bp | -13.5 | -11.5 | $-1.91 |

## Honest pick

Chosen on the FIRST half only (fees 0.08%): take top 2% of signals, no stop. Second half (unseen when choosing): **-6.1 bp per bet**, 3.9 bets/day, $-0.19/day on $1,000 over the whole period.

| Coin | Bets | Win | Avg net | 2nd half |
|---|---|---|---|---|
| BTC | 360 | 39% | -6.5 bp | -6.7 |
| ETH | 312 | 46% | -2.3 bp | -0.9 |
| SOL | 287 | 45% | -8.6 bp | -12.8 |
| XRP | 312 | 45% | -2.7 bp | -5.8 |
| DOGE | 282 | 44% | -8.3 bp | -13.2 |
| ADA | 249 | 47% | -1.2 bp | -12.8 |
| AVAX | 276 | 49% | -1.5 bp | +2.0 |
| LINK | 274 | 45% | +0.4 bp | -0.0 |

**Live decision:** NO TRADE: no setting kept a positive edge after 0.08% fees on data it was not tuned on.
