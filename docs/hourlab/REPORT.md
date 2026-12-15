# Hour Lab: betting for or against each coin over the next hour (auto-generated)

Data: binance, 2024-12-23 to 2026-12-14, 138,344 coin-hours across 8 coins. Walk forward, retrained weekly on past data only. Runtime 114s.

Prediction quality (information coefficient, correlation of prediction with the next hour): **+0.0036**. Anything under +0.02 is too weak to pay fees.

## Does a stronger signal mean a better bet? (gross, before fees)

| Signal strength bucket | Bets | Hit rate | Avg move captured |
|---|---|---|---|
| 0.000-0.098 | 57,684 | 49.7% | +0.1 bp |
| 0.098-0.210 | 34,610 | 49.2% | -0.1 bp |
| 0.210-0.292 | 11,537 | 49.8% | +1.4 bp |
| 0.292-0.373 | 5,768 | 49.2% | -0.1 bp |
| 0.373-0.553 | 4,615 | 50.4% | +3.2 bp |
| 0.553-1.200 | 1,154 | 47.8% | -4.4 bp |

1 bp = 0.01%. Round trip fees are 4 to 20 bp, so a bucket needs a gross edge above that.

## Best model settings at each fee level

| Fees | Take top | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 | Max DD $ |
|---|---|---|---|---|---|---|---|---|---|
| 0.04% (perp maker both sides) | 5% | no stop | 9.6 | 47% | -2.1 bp | -3.1 | -1.1 | $-0.25 | $237 |
| 0.04% (perp maker both sides) | 20% | no stop | 37.6 | 47% | -2.7 bp | -4.8 | -0.6 | $-1.26 | $1026 |
| 0.04% (perp maker both sides) | 10% | no stop | 19.0 | 47% | -2.8 bp | -4.3 | -1.4 | $-0.67 | $525 |
| 0.08% (maker in, taker out) | 5% | no stop | 9.6 | 45% | -6.1 bp | -7.1 | -5.1 | $-0.73 | $491 |
| 0.08% (maker in, taker out) | 20% | no stop | 37.6 | 44% | -6.7 bp | -8.8 | -4.6 | $-3.14 | $1967 |
| 0.08% (maker in, taker out) | 10% | no stop | 19.0 | 44% | -6.8 bp | -8.3 | -5.4 | $-1.62 | $1045 |
| 0.12% (perp taker both sides) | 5% | no stop | 9.6 | 42% | -10.1 bp | -11.1 | -9.1 | $-1.21 | $767 |
| 0.12% (perp taker both sides) | 20% | no stop | 37.6 | 40% | -10.7 bp | -12.8 | -8.6 | $-5.02 | $3057 |
| 0.12% (perp taker both sides) | 10% | no stop | 19.0 | 41% | -10.8 bp | -12.3 | -9.4 | $-2.57 | $1595 |
| 0.20% (taker + slippage) | 5% | no stop | 9.6 | 37% | -18.1 bp | -19.1 | -17.1 | $-2.17 | $1324 |
| 0.20% (taker + slippage) | 20% | no stop | 37.6 | 35% | -18.7 bp | -20.8 | -16.6 | $-8.78 | $5292 |
| 0.20% (taker + slippage) | 10% | no stop | 19.0 | 36% | -18.8 bp | -20.3 | -17.4 | $-4.46 | $2700 |

## Simple rules (no machine learning), at 0.08% fees

| Rule | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 |
|---|---|---|---|---|---|---|---|
| Funding contrarian (|funding|>0.03%) | stop 3x hourly vol | 0.8 | 49% | +0.1 bp | -1.8 | +10.8 | $+0.00 |
| Follow strong last hour (|z|>2) | no stop | 12.3 | 43% | -2.9 bp | -1.2 | -4.6 | $-0.45 |
| OI up + price up: follow | stop 2x hourly vol | 9.4 | 43% | -6.4 bp | -4.4 | -9.1 | $-0.75 |
| Crowd contrarian (fade crowd long/short) | stop 2x hourly vol | 174.8 | 43% | -7.3 bp | -7.4 | -7.2 | $-16.01 |
| Taker flow: follow aggressive side | stop 2x hourly vol | 60.2 | 40% | -7.5 bp | -7.5 | -7.6 | $-5.66 |
| Momentum: follow last hour | stop 2x hourly vol | 190.2 | 41% | -7.7 bp | -7.5 | -7.9 | $-18.30 |
| BTC leads: alts follow BTC's last hour | stop 2x hourly vol | 20.1 | 43% | -8.1 bp | -7.1 | -8.9 | $-2.03 |
| CRT 1h sweep (trade the reclaim) | stop 2x hourly vol | 72.1 | 43% | -8.1 bp | -8.2 | -8.0 | $-7.29 |
| Taker flow: fade aggressive side | stop 2x hourly vol | 60.2 | 43% | -8.2 bp | -8.2 | -8.3 | $-6.19 |
| Reversal: fade last hour | no stop | 190.2 | 44% | -8.3 bp | -8.5 | -8.0 | $-19.63 |
| Hour of day seasonality (past only) | stop 3x hourly vol | 55.8 | 42% | -8.9 bp | -8.4 | -9.7 | $-6.18 |
| CRT 4h sweep (trade the reclaim) | no stop | 17.7 | 41% | -9.4 bp | -9.1 | -9.6 | $-2.07 |
| Fade strong last hour (|z|>2) | stop 2x hourly vol | 12.3 | 45% | -12.6 bp | -14.1 | -11.2 | $-1.94 |

## Honest pick

Chosen on the FIRST half only (fees 0.08%): take top 5% of signals, no stop. Second half (unseen when choosing): **-5.1 bp per bet**, 9.6 bets/day, $-0.73/day on $1,000 over the whole period.

| Coin | Bets | Win | Avg net | 2nd half |
|---|---|---|---|---|
| BTC | 815 | 42% | -4.7 bp | -2.7 |
| ETH | 744 | 44% | -2.2 bp | -0.7 |
| SOL | 707 | 46% | -6.0 bp | -3.5 |
| XRP | 764 | 44% | -8.9 bp | -11.3 |
| DOGE | 691 | 45% | -7.0 bp | -4.0 |
| ADA | 671 | 48% | -3.7 bp | -4.8 |
| AVAX | 683 | 46% | -4.3 bp | -3.4 |
| LINK | 716 | 43% | -11.7 bp | -10.5 |

**Live decision:** NO TRADE: no setting kept a positive edge after 0.08% fees on data it was not tuned on.
