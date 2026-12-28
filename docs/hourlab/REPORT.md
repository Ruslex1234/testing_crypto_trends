# Hour Lab: betting for or against each coin over the next hour (auto-generated)

Data: binance, 2025-01-05 to 2026-12-27, 138,344 coin-hours across 8 coins. Walk forward, retrained weekly on past data only. Runtime 140s.

Prediction quality (information coefficient, correlation of prediction with the next hour): **-0.0012**. Anything under +0.02 is too weak to pay fees.

## Does a stronger signal mean a better bet? (gross, before fees)

| Signal strength bucket | Bets | Hit rate | Avg move captured |
|---|---|---|---|
| 0.000-0.099 | 57,684 | 49.6% | +0.0 bp |
| 0.099-0.212 | 34,610 | 49.4% | -0.2 bp |
| 0.212-0.294 | 11,537 | 48.9% | +0.3 bp |
| 0.294-0.376 | 5,768 | 49.3% | -1.3 bp |
| 0.376-0.558 | 4,615 | 48.8% | +0.4 bp |
| 0.558-1.352 | 1,154 | 51.0% | +2.0 bp |

1 bp = 0.01%. Round trip fees are 4 to 20 bp, so a bucket needs a gross edge above that.

## Best model settings at each fee level

| Fees | Take top | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 | Max DD $ |
|---|---|---|---|---|---|---|---|---|---|
| 0.04% (perp maker both sides) | 5% | no stop | 9.4 | 47% | -2.6 bp | -3.2 | -2.1 | $-0.31 | $298 |
| 0.04% (perp maker both sides) | 10% | no stop | 19.0 | 47% | -2.9 bp | -4.9 | -0.9 | $-0.68 | $530 |
| 0.04% (perp maker both sides) | 10% | stop 2x hourly vol | 19.0 | 46% | -3.0 bp | -4.3 | -1.7 | $-0.70 | $527 |
| 0.08% (maker in, taker out) | 5% | no stop | 9.4 | 44% | -6.6 bp | -7.2 | -6.1 | $-0.78 | $530 |
| 0.08% (maker in, taker out) | 10% | no stop | 19.0 | 44% | -6.9 bp | -8.9 | -4.9 | $-1.63 | $1059 |
| 0.08% (maker in, taker out) | 10% | stop 2x hourly vol | 19.0 | 44% | -7.0 bp | -8.3 | -5.7 | $-1.65 | $1052 |
| 0.12% (perp taker both sides) | 5% | no stop | 9.4 | 41% | -10.6 bp | -11.2 | -10.1 | $-1.26 | $799 |
| 0.12% (perp taker both sides) | 10% | no stop | 19.0 | 41% | -10.9 bp | -12.9 | -8.9 | $-2.58 | $1596 |
| 0.12% (perp taker both sides) | 10% | stop 2x hourly vol | 19.0 | 41% | -11.0 bp | -12.3 | -9.7 | $-2.60 | $1589 |
| 0.20% (taker + slippage) | 5% | no stop | 9.4 | 36% | -18.6 bp | -19.2 | -18.1 | $-2.20 | $1337 |
| 0.20% (taker + slippage) | 10% | no stop | 19.0 | 36% | -18.9 bp | -20.9 | -16.9 | $-4.47 | $2703 |
| 0.20% (taker + slippage) | 10% | stop 2x hourly vol | 19.0 | 35% | -19.0 bp | -20.3 | -17.7 | $-4.50 | $2716 |

## Simple rules (no machine learning), at 0.08% fees

| Rule | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 |
|---|---|---|---|---|---|---|---|
| Funding contrarian (|funding|>0.03%) | stop 3x hourly vol | 0.8 | 49% | +0.1 bp | -1.9 | +15.0 | $+0.00 |
| Follow strong last hour (|z|>2) | stop 2x hourly vol | 12.3 | 43% | -2.5 bp | +0.9 | -5.7 | $-0.38 |
| OI up + price up: follow | stop 2x hourly vol | 9.3 | 43% | -6.2 bp | -4.2 | -8.8 | $-0.72 |
| Taker flow: follow aggressive side | stop 2x hourly vol | 60.4 | 40% | -7.3 bp | -7.3 | -7.2 | $-5.49 |
| Crowd contrarian (fade crowd long/short) | stop 2x hourly vol | 174.6 | 43% | -7.3 bp | -7.3 | -7.4 | $-16.03 |
| Momentum: follow last hour | stop 2x hourly vol | 190.1 | 41% | -7.6 bp | -7.2 | -7.9 | $-17.97 |
| BTC leads: alts follow BTC's last hour | stop 2x hourly vol | 20.8 | 43% | -7.6 bp | -5.9 | -9.1 | $-1.98 |
| CRT 1h sweep (trade the reclaim) | stop 2x hourly vol | 72.0 | 43% | -8.2 bp | -8.2 | -8.2 | $-7.37 |
| Reversal: fade last hour | no stop | 190.1 | 44% | -8.4 bp | -8.8 | -8.0 | $-19.97 |
| Taker flow: fade aggressive side | stop 2x hourly vol | 60.4 | 43% | -8.5 bp | -8.2 | -8.8 | $-6.43 |
| Hour of day seasonality (past only) | stop 3x hourly vol | 57.1 | 43% | -8.5 bp | -7.8 | -9.6 | $-6.10 |
| CRT 4h sweep (trade the reclaim) | no stop | 17.7 | 41% | -9.2 bp | -9.6 | -8.9 | $-2.05 |
| Fade strong last hour (|z|>2) | stop 2x hourly vol | 12.3 | 45% | -13.1 bp | -14.6 | -11.6 | $-2.01 |

## Honest pick

Chosen on the FIRST half only (fees 0.08%): take top 2% of signals, stop 2x hourly vol. Second half (unseen when choosing): **-12.4 bp per bet**, 3.9 bets/day, $-0.39/day on $1,000 over the whole period.

| Coin | Bets | Win | Avg net | 2nd half |
|---|---|---|---|---|
| BTC | 336 | 39% | -5.0 bp | -6.4 |
| ETH | 289 | 45% | -2.0 bp | -4.6 |
| SOL | 287 | 44% | -9.2 bp | -13.2 |
| XRP | 298 | 45% | -1.6 bp | -12.5 |
| DOGE | 272 | 44% | -9.7 bp | -14.1 |
| ADA | 278 | 43% | -11.1 bp | -22.1 |
| AVAX | 285 | 44% | -11.2 bp | -8.8 |
| LINK | 289 | 43% | -15.1 bp | -18.1 |

**Live decision:** NO TRADE: no setting kept a positive edge after 0.08% fees on data it was not tuned on.
