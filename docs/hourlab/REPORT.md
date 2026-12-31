# Hour Lab: betting for or against each coin over the next hour (auto-generated)

Data: binance, 2025-01-08 to 2026-12-30, 138,344 coin-hours across 8 coins. Walk forward, retrained weekly on past data only. Runtime 81s.

Prediction quality (information coefficient, correlation of prediction with the next hour): **+0.0018**. Anything under +0.02 is too weak to pay fees.

## Does a stronger signal mean a better bet? (gross, before fees)

| Signal strength bucket | Bets | Hit rate | Avg move captured |
|---|---|---|---|
| 0.000-0.099 | 57,684 | 49.0% | -0.5 bp |
| 0.099-0.214 | 34,610 | 49.6% | +0.3 bp |
| 0.214-0.296 | 11,537 | 50.3% | +0.8 bp |
| 0.296-0.378 | 5,768 | 49.1% | -0.5 bp |
| 0.378-0.566 | 4,615 | 49.2% | +0.4 bp |
| 0.566-1.214 | 1,154 | 50.0% | +1.8 bp |

1 bp = 0.01%. Round trip fees are 4 to 20 bp, so a bucket needs a gross edge above that.

## Best model settings at each fee level

| Fees | Take top | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 | Max DD $ |
|---|---|---|---|---|---|---|---|---|---|
| 0.04% (perp maker both sides) | 1% | no stop | 2.0 | 50% | -0.3 bp | +0.7 | -1.2 | $-0.01 | $84 |
| 0.04% (perp maker both sides) | 1% | stop 3x hourly vol | 2.0 | 49% | -1.5 bp | -0.9 | -2.0 | $-0.04 | $82 |
| 0.04% (perp maker both sides) | 1% | stop 2x hourly vol | 2.0 | 48% | -1.7 bp | -1.9 | -1.5 | $-0.04 | $74 |
| 0.08% (maker in, taker out) | 1% | no stop | 2.0 | 48% | -4.3 bp | -3.3 | -5.2 | $-0.11 | $115 |
| 0.08% (maker in, taker out) | 1% | stop 3x hourly vol | 2.0 | 48% | -5.5 bp | -4.9 | -6.0 | $-0.13 | $119 |
| 0.08% (maker in, taker out) | 1% | stop 2x hourly vol | 2.0 | 46% | -5.7 bp | -5.9 | -5.5 | $-0.14 | $113 |
| 0.12% (perp taker both sides) | 1% | no stop | 2.0 | 44% | -8.3 bp | -7.3 | -9.2 | $-0.20 | $154 |
| 0.12% (perp taker both sides) | 1% | stop 3x hourly vol | 2.0 | 44% | -9.5 bp | -8.9 | -10.0 | $-0.23 | $167 |
| 0.12% (perp taker both sides) | 1% | stop 2x hourly vol | 2.0 | 43% | -9.7 bp | -9.9 | -9.5 | $-0.24 | $159 |
| 0.20% (taker + slippage) | 1% | no stop | 2.0 | 39% | -16.3 bp | -15.3 | -17.2 | $-0.40 | $249 |
| 0.20% (taker + slippage) | 1% | stop 3x hourly vol | 2.0 | 39% | -17.5 bp | -16.9 | -18.0 | $-0.43 | $262 |
| 0.20% (taker + slippage) | 1% | stop 2x hourly vol | 2.0 | 38% | -17.7 bp | -17.9 | -17.5 | $-0.43 | $260 |

## Simple rules (no machine learning), at 0.08% fees

| Rule | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 |
|---|---|---|---|---|---|---|---|
| Funding contrarian (|funding|>0.03%) | stop 3x hourly vol | 0.8 | 49% | +0.1 bp | -1.9 | +15.0 | $+0.00 |
| Follow strong last hour (|z|>2) | stop 2x hourly vol | 12.3 | 43% | -2.5 bp | +1.8 | -6.9 | $-0.39 |
| OI up + price up: follow | stop 2x hourly vol | 9.3 | 43% | -6.1 bp | -3.2 | -10.1 | $-0.71 |
| Taker flow: follow aggressive side | stop 2x hourly vol | 60.3 | 40% | -7.3 bp | -7.2 | -7.4 | $-5.48 |
| Crowd contrarian (fade crowd long/short) | stop 2x hourly vol | 174.5 | 43% | -7.3 bp | -7.3 | -7.4 | $-16.03 |
| Momentum: follow last hour | stop 2x hourly vol | 190.1 | 41% | -7.6 bp | -7.1 | -8.0 | $-17.97 |
| BTC leads: alts follow BTC's last hour | stop 2x hourly vol | 20.9 | 43% | -7.7 bp | -5.2 | -9.9 | $-2.01 |
| CRT 1h sweep (trade the reclaim) | stop 2x hourly vol | 72.1 | 43% | -8.2 bp | -8.2 | -8.3 | $-7.44 |
| Reversal: fade last hour | no stop | 190.1 | 44% | -8.4 bp | -8.9 | -7.9 | $-19.98 |
| Taker flow: fade aggressive side | stop 2x hourly vol | 60.3 | 43% | -8.5 bp | -8.3 | -8.7 | $-6.43 |
| Hour of day seasonality (past only) | no stop | 57.0 | 43% | -8.5 bp | -7.9 | -9.5 | $-6.08 |
| CRT 4h sweep (trade the reclaim) | no stop | 17.7 | 41% | -9.4 bp | -9.3 | -9.4 | $-2.07 |
| Fade strong last hour (|z|>2) | stop 2x hourly vol | 12.3 | 45% | -13.0 bp | -15.5 | -10.5 | $-2.00 |

## Honest pick

Chosen on the FIRST half only (fees 0.08%): take top 1% of signals, no stop. Second half (unseen when choosing): **-5.2 bp per bet**, 2.0 bets/day, $-0.11/day on $1,000 over the whole period.

| Coin | Bets | Win | Avg net | 2nd half |
|---|---|---|---|---|
| BTC | 183 | 45% | -3.2 bp | -5.4 |
| ETH | 143 | 55% | +9.3 bp | +11.8 |
| SOL | 130 | 52% | -5.2 bp | -3.8 |
| XRP | 148 | 45% | -11.4 bp | -20.6 |
| DOGE | 142 | 49% | -7.7 bp | -8.0 |
| ADA | 126 | 46% | -13.8 bp | -26.8 |
| AVAX | 154 | 47% | +0.7 bp | +11.0 |
| LINK | 152 | 46% | -4.9 bp | -3.1 |

**Live decision:** NO TRADE: no setting kept a positive edge after 0.08% fees on data it was not tuned on.
