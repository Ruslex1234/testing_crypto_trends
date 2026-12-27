# Hour Lab: betting for or against each coin over the next hour (auto-generated)

Data: binance, 2025-01-04 to 2026-12-26, 138,344 coin-hours across 8 coins. Walk forward, retrained weekly on past data only. Runtime 98s.

Prediction quality (information coefficient, correlation of prediction with the next hour): **+0.0001**. Anything under +0.02 is too weak to pay fees.

## Does a stronger signal mean a better bet? (gross, before fees)

| Signal strength bucket | Bets | Hit rate | Avg move captured |
|---|---|---|---|
| 0.000-0.098 | 57,684 | 49.8% | +0.2 bp |
| 0.098-0.210 | 34,610 | 49.9% | +0.3 bp |
| 0.210-0.293 | 11,537 | 48.9% | +0.0 bp |
| 0.293-0.374 | 5,768 | 49.1% | +1.0 bp |
| 0.374-0.551 | 4,615 | 48.3% | -0.2 bp |
| 0.551-1.237 | 1,154 | 47.5% | -6.2 bp |

1 bp = 0.01%. Round trip fees are 4 to 20 bp, so a bucket needs a gross edge above that.

## Best model settings at each fee level

| Fees | Take top | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 | Max DD $ |
|---|---|---|---|---|---|---|---|---|---|
| 0.04% (perp maker both sides) | 10% | no stop | 18.8 | 46% | -3.4 bp | -5.1 | -1.8 | $-0.81 | $555 |
| 0.04% (perp maker both sides) | 10% | stop 2x hourly vol | 18.8 | 45% | -3.5 bp | -5.4 | -1.7 | $-0.83 | $587 |
| 0.04% (perp maker both sides) | 20% | stop 2x hourly vol | 37.5 | 46% | -3.7 bp | -5.2 | -2.2 | $-1.71 | $1039 |
| 0.08% (maker in, taker out) | 10% | no stop | 18.8 | 43% | -7.4 bp | -9.1 | -5.8 | $-1.75 | $1091 |
| 0.08% (maker in, taker out) | 10% | stop 2x hourly vol | 18.8 | 42% | -7.5 bp | -9.4 | -5.7 | $-1.77 | $1124 |
| 0.08% (maker in, taker out) | 20% | stop 2x hourly vol | 37.5 | 42% | -7.7 bp | -9.2 | -6.2 | $-3.59 | $2163 |
| 0.12% (perp taker both sides) | 10% | no stop | 18.8 | 40% | -11.4 bp | -13.1 | -9.8 | $-2.69 | $1629 |
| 0.12% (perp taker both sides) | 10% | stop 2x hourly vol | 18.8 | 40% | -11.5 bp | -13.4 | -9.7 | $-2.71 | $1662 |
| 0.12% (perp taker both sides) | 20% | stop 2x hourly vol | 37.5 | 39% | -11.7 bp | -13.2 | -10.2 | $-5.46 | $3288 |
| 0.20% (taker + slippage) | 10% | no stop | 18.8 | 35% | -19.4 bp | -21.1 | -17.8 | $-4.57 | $2756 |
| 0.20% (taker + slippage) | 10% | stop 2x hourly vol | 18.8 | 35% | -19.5 bp | -21.4 | -17.7 | $-4.60 | $2775 |
| 0.20% (taker + slippage) | 20% | stop 2x hourly vol | 37.5 | 34% | -19.7 bp | -21.2 | -18.2 | $-9.21 | $5545 |

## Simple rules (no machine learning), at 0.08% fees

| Rule | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 |
|---|---|---|---|---|---|---|---|
| Funding contrarian (|funding|>0.03%) | stop 3x hourly vol | 0.8 | 49% | +0.1 bp | -1.9 | +15.0 | $+0.00 |
| Follow strong last hour (|z|>2) | stop 2x hourly vol | 12.3 | 43% | -2.4 bp | +0.9 | -5.7 | $-0.37 |
| OI up + price up: follow | stop 2x hourly vol | 9.3 | 43% | -6.2 bp | -4.3 | -8.8 | $-0.73 |
| Taker flow: follow aggressive side | stop 2x hourly vol | 60.3 | 40% | -7.3 bp | -7.3 | -7.3 | $-5.49 |
| Crowd contrarian (fade crowd long/short) | stop 2x hourly vol | 174.6 | 43% | -7.3 bp | -7.3 | -7.4 | $-16.03 |
| Momentum: follow last hour | stop 2x hourly vol | 190.1 | 41% | -7.6 bp | -7.2 | -7.9 | $-17.96 |
| BTC leads: alts follow BTC's last hour | stop 2x hourly vol | 20.8 | 43% | -7.6 bp | -6.0 | -9.0 | $-1.98 |
| CRT 1h sweep (trade the reclaim) | stop 2x hourly vol | 72.0 | 43% | -8.2 bp | -8.3 | -8.1 | $-7.35 |
| Reversal: fade last hour | no stop | 190.1 | 44% | -8.4 bp | -8.8 | -8.0 | $-19.97 |
| Taker flow: fade aggressive side | stop 2x hourly vol | 60.3 | 43% | -8.5 bp | -8.2 | -8.8 | $-6.42 |
| Hour of day seasonality (past only) | stop 3x hourly vol | 56.6 | 42% | -8.6 bp | -8.0 | -9.5 | $-6.10 |
| CRT 4h sweep (trade the reclaim) | no stop | 17.7 | 41% | -9.3 bp | -9.5 | -9.1 | $-2.05 |
| Fade strong last hour (|z|>2) | stop 2x hourly vol | 12.3 | 45% | -13.1 bp | -14.7 | -11.6 | $-2.02 |

## Honest pick

Chosen on the FIRST half only (fees 0.08%): take top 2% of signals, no stop. Second half (unseen when choosing): **-13.3 bp per bet**, 3.8 bets/day, $-0.53/day on $1,000 over the whole period.

| Coin | Bets | Win | Avg net | 2nd half |
|---|---|---|---|---|
| BTC | 344 | 39% | -7.3 bp | -6.2 |
| ETH | 289 | 43% | -9.8 bp | -6.7 |
| SOL | 272 | 46% | -8.0 bp | -12.3 |
| XRP | 299 | 41% | -12.9 bp | -21.8 |
| DOGE | 267 | 43% | -15.2 bp | -13.5 |
| ADA | 271 | 46% | -6.6 bp | -16.0 |
| AVAX | 285 | 44% | -11.1 bp | -11.8 |
| LINK | 288 | 42% | -17.2 bp | -18.6 |

**Live decision:** NO TRADE: no setting kept a positive edge after 0.08% fees on data it was not tuned on.
