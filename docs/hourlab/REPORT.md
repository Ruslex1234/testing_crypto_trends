# Hour Lab: betting for or against each coin over the next hour (auto-generated)

Data: binance, 2024-12-19 to 2026-12-10, 138,344 coin-hours across 8 coins. Walk forward, retrained weekly on past data only. Runtime 112s.

Prediction quality (information coefficient, correlation of prediction with the next hour): **+0.0019**. Anything under +0.02 is too weak to pay fees.

## Does a stronger signal mean a better bet? (gross, before fees)

| Signal strength bucket | Bets | Hit rate | Avg move captured |
|---|---|---|---|
| 0.000-0.097 | 57,684 | 49.9% | +0.3 bp |
| 0.097-0.211 | 34,610 | 50.1% | +1.0 bp |
| 0.211-0.295 | 11,537 | 48.9% | -0.3 bp |
| 0.295-0.377 | 5,768 | 48.7% | -2.7 bp |
| 0.377-0.557 | 4,615 | 49.0% | -0.9 bp |
| 0.557-1.170 | 1,154 | 47.1% | +0.2 bp |

1 bp = 0.01%. Round trip fees are 4 to 20 bp, so a bucket needs a gross edge above that.

## Best model settings at each fee level

| Fees | Take top | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 | Max DD $ |
|---|---|---|---|---|---|---|---|---|---|
| 0.04% (perp maker both sides) | 1% | no stop | 2.0 | 45% | -3.3 bp | -4.1 | -2.5 | $-0.08 | $78 |
| 0.04% (perp maker both sides) | all | no stop | 191.7 | 47% | -3.8 bp | -3.7 | -3.9 | $-9.01 | $5543 |
| 0.04% (perp maker both sides) | 2% | no stop | 4.0 | 45% | -3.8 bp | -3.9 | -3.7 | $-0.19 | $172 |
| 0.08% (maker in, taker out) | 1% | no stop | 2.0 | 43% | -7.3 bp | -8.1 | -6.5 | $-0.18 | $121 |
| 0.08% (maker in, taker out) | all | no stop | 191.7 | 43% | -7.8 bp | -7.7 | -7.9 | $-18.59 | $11198 |
| 0.08% (maker in, taker out) | 2% | no stop | 4.0 | 43% | -7.8 bp | -7.9 | -7.7 | $-0.39 | $249 |
| 0.12% (perp taker both sides) | 1% | no stop | 2.0 | 40% | -11.3 bp | -12.1 | -10.5 | $-0.28 | $170 |
| 0.12% (perp taker both sides) | all | no stop | 191.7 | 39% | -11.8 bp | -11.7 | -11.9 | $-28.18 | $16965 |
| 0.12% (perp taker both sides) | 2% | no stop | 4.0 | 40% | -11.8 bp | -11.9 | -11.7 | $-0.59 | $355 |
| 0.20% (taker + slippage) | 1% | no stop | 2.0 | 36% | -19.3 bp | -20.1 | -18.5 | $-0.48 | $291 |
| 0.20% (taker + slippage) | all | no stop | 191.7 | 33% | -19.8 bp | -19.7 | -19.9 | $-47.34 | $28500 |
| 0.20% (taker + slippage) | 2% | no stop | 4.0 | 36% | -19.8 bp | -19.9 | -19.7 | $-0.99 | $596 |

## Simple rules (no machine learning), at 0.08% fees

| Rule | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 |
|---|---|---|---|---|---|---|---|
| Funding contrarian (|funding|>0.03%) | stop 3x hourly vol | 0.8 | 49% | +0.1 bp | -1.8 | +10.8 | $+0.00 |
| Follow strong last hour (|z|>2) | no stop | 12.3 | 44% | -2.4 bp | -1.0 | -3.8 | $-0.37 |
| OI up + price up: follow | stop 2x hourly vol | 9.4 | 43% | -6.1 bp | -4.3 | -8.4 | $-0.72 |
| Crowd contrarian (fade crowd long/short) | stop 2x hourly vol | 174.5 | 43% | -7.3 bp | -7.3 | -7.4 | $-16.03 |
| Taker flow: follow aggressive side | stop 2x hourly vol | 60.2 | 40% | -7.5 bp | -7.3 | -7.6 | $-5.63 |
| Momentum: follow last hour | stop 2x hourly vol | 190.2 | 41% | -7.7 bp | -7.5 | -7.9 | $-18.21 |
| BTC leads: alts follow BTC's last hour | stop 2x hourly vol | 19.9 | 43% | -7.7 bp | -7.0 | -8.3 | $-1.92 |
| CRT 1h sweep (trade the reclaim) | stop 2x hourly vol | 72.1 | 43% | -8.0 bp | -8.3 | -7.7 | $-7.21 |
| Reversal: fade last hour | no stop | 190.2 | 44% | -8.3 bp | -8.5 | -8.1 | $-19.73 |
| Taker flow: fade aggressive side | stop 2x hourly vol | 60.2 | 43% | -8.3 bp | -8.4 | -8.3 | $-6.24 |
| Hour of day seasonality (past only) | stop 3x hourly vol | 57.0 | 43% | -8.8 bp | -8.5 | -9.2 | $-6.25 |
| CRT 4h sweep (trade the reclaim) | no stop | 17.7 | 41% | -9.5 bp | -9.5 | -9.4 | $-2.10 |
| Fade strong last hour (|z|>2) | stop 2x hourly vol | 12.3 | 45% | -13.1 bp | -14.4 | -11.9 | $-2.02 |

## Honest pick

Chosen on the FIRST half only (fees 0.08%): take top all of signals, no stop. Second half (unseen when choosing): **-7.9 bp per bet**, 191.7 bets/day, $-18.59/day on $1,000 over the whole period.

| Coin | Bets | Win | Avg net | 2nd half |
|---|---|---|---|---|
| BTC | 14421 | 38% | -7.8 bp | -8.0 |
| ETH | 14421 | 42% | -7.2 bp | -8.1 |
| SOL | 14421 | 43% | -8.0 bp | -8.1 |
| XRP | 14421 | 43% | -7.7 bp | -7.9 |
| DOGE | 14421 | 43% | -8.1 bp | -7.8 |
| ADA | 14421 | 45% | -7.4 bp | -8.0 |
| AVAX | 14421 | 44% | -7.8 bp | -6.4 |
| LINK | 14421 | 44% | -8.1 bp | -8.6 |

**Live decision:** NO TRADE: no setting kept a positive edge after 0.08% fees on data it was not tuned on.
