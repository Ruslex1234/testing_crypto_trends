# Hour Lab: betting for or against each coin over the next hour (auto-generated)

Data: binance, 2024-12-08 to 2026-11-29, 138,552 coin-hours across 8 coins. Walk forward, retrained weekly on past data only. Runtime 139s.

Prediction quality (information coefficient, correlation of prediction with the next hour): **+0.0017**. Anything under +0.02 is too weak to pay fees.

## Does a stronger signal mean a better bet? (gross, before fees)

| Signal strength bucket | Bets | Hit rate | Avg move captured |
|---|---|---|---|
| 0.000-0.098 | 57,788 | 49.3% | -0.3 bp |
| 0.098-0.210 | 34,673 | 49.3% | -0.3 bp |
| 0.210-0.291 | 11,558 | 49.4% | +0.1 bp |
| 0.291-0.375 | 5,779 | 50.6% | +0.3 bp |
| 0.375-0.551 | 4,623 | 50.5% | +2.5 bp |
| 0.551-1.114 | 1,156 | 51.4% | -1.7 bp |

1 bp = 0.01%. Round trip fees are 4 to 20 bp, so a bucket needs a gross edge above that.

## Best model settings at each fee level

| Fees | Take top | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 | Max DD $ |
|---|---|---|---|---|---|---|---|---|---|
| 0.04% (perp maker both sides) | 10% | no stop | 18.8 | 48% | -2.4 bp | -2.4 | -2.3 | $-0.55 | $433 |
| 0.04% (perp maker both sides) | 10% | stop 2x hourly vol | 18.8 | 47% | -2.5 bp | -1.4 | -3.5 | $-0.59 | $431 |
| 0.04% (perp maker both sides) | 10% | stop 3x hourly vol | 18.8 | 48% | -2.7 bp | -2.0 | -3.3 | $-0.63 | $456 |
| 0.08% (maker in, taker out) | 10% | no stop | 18.8 | 45% | -6.4 bp | -6.4 | -6.3 | $-1.49 | $957 |
| 0.08% (maker in, taker out) | 10% | stop 2x hourly vol | 18.8 | 44% | -6.5 bp | -5.4 | -7.5 | $-1.53 | $959 |
| 0.08% (maker in, taker out) | 10% | stop 3x hourly vol | 18.8 | 45% | -6.7 bp | -6.0 | -7.3 | $-1.57 | $994 |
| 0.12% (perp taker both sides) | 10% | no stop | 18.8 | 42% | -10.4 bp | -10.4 | -10.3 | $-2.43 | $1511 |
| 0.12% (perp taker both sides) | 10% | stop 2x hourly vol | 18.8 | 41% | -10.5 bp | -9.4 | -11.5 | $-2.47 | $1513 |
| 0.12% (perp taker both sides) | 10% | stop 3x hourly vol | 18.8 | 42% | -10.7 bp | -10.0 | -11.3 | $-2.51 | $1548 |
| 0.20% (taker + slippage) | 10% | no stop | 18.8 | 36% | -18.4 bp | -18.4 | -18.3 | $-4.31 | $2623 |
| 0.20% (taker + slippage) | 10% | stop 2x hourly vol | 18.8 | 35% | -18.5 bp | -17.4 | -19.5 | $-4.35 | $2624 |
| 0.20% (taker + slippage) | 10% | stop 3x hourly vol | 18.8 | 36% | -18.7 bp | -18.0 | -19.3 | $-4.39 | $2660 |

## Simple rules (no machine learning), at 0.08% fees

| Rule | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 |
|---|---|---|---|---|---|---|---|
| Funding contrarian (|funding|>0.03%) | stop 3x hourly vol | 0.8 | 48% | -0.8 bp | -5.5 | +9.9 | $-0.01 |
| Follow strong last hour (|z|>2) | no stop | 12.3 | 43% | -3.3 bp | -0.7 | -5.8 | $-0.51 |
| OI up + price up: follow | stop 2x hourly vol | 9.4 | 43% | -5.6 bp | -3.3 | -8.5 | $-0.67 |
| Crowd contrarian (fade crowd long/short) | stop 2x hourly vol | 174.7 | 43% | -7.5 bp | -7.5 | -7.5 | $-16.40 |
| Momentum: follow last hour | stop 2x hourly vol | 190.5 | 41% | -7.7 bp | -7.4 | -7.9 | $-18.23 |
| Taker flow: follow aggressive side | stop 2x hourly vol | 60.2 | 40% | -7.7 bp | -7.6 | -7.8 | $-5.77 |
| CRT 1h sweep (trade the reclaim) | stop 2x hourly vol | 72.2 | 43% | -7.9 bp | -8.5 | -7.4 | $-7.16 |
| Taker flow: fade aggressive side | stop 3x hourly vol | 60.2 | 44% | -8.1 bp | -8.0 | -8.1 | $-6.08 |
| Hour of day seasonality (past only) | stop 3x hourly vol | 65.6 | 43% | -8.2 bp | -7.3 | -9.6 | $-6.76 |
| Reversal: fade last hour | no stop | 190.5 | 44% | -8.3 bp | -8.5 | -8.0 | $-19.72 |
| BTC leads: alts follow BTC's last hour | stop 2x hourly vol | 19.4 | 43% | -8.4 bp | -7.5 | -9.2 | $-2.05 |
| CRT 4h sweep (trade the reclaim) | no stop | 17.7 | 42% | -8.8 bp | -9.4 | -8.1 | $-1.94 |
| Fade strong last hour (|z|>2) | stop 2x hourly vol | 12.3 | 45% | -12.3 bp | -14.3 | -10.3 | $-1.89 |

## Honest pick

Chosen on the FIRST half only (fees 0.08%): take top 10% of signals, stop 2x hourly vol. Second half (unseen when choosing): **-7.5 bp per bet**, 18.8 bets/day, $-1.53/day on $1,000 over the whole period.

| Coin | Bets | Win | Avg net | 2nd half |
|---|---|---|---|---|
| BTC | 1552 | 41% | -5.7 bp | -6.6 |
| ETH | 1407 | 44% | -4.2 bp | -5.0 |
| SOL | 1369 | 45% | -7.2 bp | -6.8 |
| XRP | 1486 | 44% | -8.0 bp | -9.3 |
| DOGE | 1380 | 43% | -9.3 bp | -9.0 |
| ADA | 1354 | 48% | -3.1 bp | -4.7 |
| AVAX | 1354 | 44% | -6.8 bp | -8.6 |
| LINK | 1407 | 44% | -7.8 bp | -10.0 |

**Live decision:** NO TRADE: no setting kept a positive edge after 0.08% fees on data it was not tuned on.
