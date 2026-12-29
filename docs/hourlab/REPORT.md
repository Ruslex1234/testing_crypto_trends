# Hour Lab: betting for or against each coin over the next hour (auto-generated)

Data: binance, 2025-01-06 to 2026-12-28, 138,344 coin-hours across 8 coins. Walk forward, retrained weekly on past data only. Runtime 111s.

Prediction quality (information coefficient, correlation of prediction with the next hour): **+0.0105**. Anything under +0.02 is too weak to pay fees.

## Does a stronger signal mean a better bet? (gross, before fees)

| Signal strength bucket | Bets | Hit rate | Avg move captured |
|---|---|---|---|
| 0.000-0.098 | 57,684 | 49.8% | -0.1 bp |
| 0.098-0.210 | 34,610 | 49.7% | +1.0 bp |
| 0.210-0.293 | 11,537 | 50.2% | +1.1 bp |
| 0.293-0.374 | 5,768 | 49.5% | +0.3 bp |
| 0.374-0.561 | 4,615 | 49.5% | +3.6 bp |
| 0.561-1.144 | 1,154 | 49.5% | -1.3 bp |

1 bp = 0.01%. Round trip fees are 4 to 20 bp, so a bucket needs a gross edge above that.

## Best model settings at each fee level

| Fees | Take top | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 | Max DD $ |
|---|---|---|---|---|---|---|---|---|---|
| 0.04% (perp maker both sides) | 5% | no stop | 9.5 | 47% | -0.5 bp | +0.0 | -1.1 | $-0.06 | $233 |
| 0.04% (perp maker both sides) | 10% | no stop | 18.8 | 47% | -1.7 bp | -2.9 | -0.6 | $-0.40 | $377 |
| 0.04% (perp maker both sides) | 5% | stop 3x hourly vol | 9.5 | 46% | -1.9 bp | -1.5 | -2.2 | $-0.22 | $245 |
| 0.08% (maker in, taker out) | 5% | no stop | 9.5 | 44% | -4.5 bp | -4.0 | -5.1 | $-0.54 | $390 |
| 0.08% (maker in, taker out) | 10% | no stop | 18.8 | 44% | -5.7 bp | -6.9 | -4.6 | $-1.34 | $808 |
| 0.08% (maker in, taker out) | 5% | stop 3x hourly vol | 9.5 | 44% | -5.9 bp | -5.5 | -6.2 | $-0.70 | $433 |
| 0.12% (perp taker both sides) | 5% | no stop | 9.5 | 41% | -8.5 bp | -8.0 | -9.1 | $-1.01 | $612 |
| 0.12% (perp taker both sides) | 10% | no stop | 18.8 | 41% | -9.7 bp | -10.9 | -8.6 | $-2.28 | $1373 |
| 0.12% (perp taker both sides) | 5% | stop 3x hourly vol | 9.5 | 41% | -9.9 bp | -9.5 | -10.2 | $-1.17 | $707 |
| 0.20% (taker + slippage) | 5% | no stop | 9.5 | 37% | -16.5 bp | -16.0 | -17.1 | $-1.96 | $1181 |
| 0.20% (taker + slippage) | 10% | no stop | 18.8 | 36% | -17.7 bp | -18.9 | -16.6 | $-4.16 | $2505 |
| 0.20% (taker + slippage) | 5% | stop 3x hourly vol | 9.5 | 36% | -17.9 bp | -17.5 | -18.2 | $-2.12 | $1277 |

## Simple rules (no machine learning), at 0.08% fees

| Rule | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 |
|---|---|---|---|---|---|---|---|
| Funding contrarian (|funding|>0.03%) | stop 3x hourly vol | 0.8 | 49% | +0.1 bp | -1.9 | +15.0 | $+0.00 |
| Follow strong last hour (|z|>2) | stop 2x hourly vol | 12.3 | 43% | -2.4 bp | +1.6 | -6.4 | $-0.37 |
| OI up + price up: follow | stop 2x hourly vol | 9.3 | 43% | -6.2 bp | -3.6 | -9.5 | $-0.72 |
| Taker flow: follow aggressive side | stop 2x hourly vol | 60.3 | 40% | -7.3 bp | -7.3 | -7.2 | $-5.47 |
| Crowd contrarian (fade crowd long/short) | stop 2x hourly vol | 174.6 | 43% | -7.4 bp | -7.3 | -7.4 | $-16.05 |
| BTC leads: alts follow BTC's last hour | stop 2x hourly vol | 20.8 | 43% | -7.5 bp | -5.4 | -9.4 | $-1.96 |
| Momentum: follow last hour | stop 2x hourly vol | 190.1 | 41% | -7.6 bp | -7.2 | -7.9 | $-17.95 |
| CRT 1h sweep (trade the reclaim) | stop 2x hourly vol | 72.1 | 43% | -8.2 bp | -8.1 | -8.2 | $-7.38 |
| Reversal: fade last hour | no stop | 190.1 | 44% | -8.4 bp | -8.8 | -8.0 | $-19.99 |
| Taker flow: fade aggressive side | stop 2x hourly vol | 60.3 | 43% | -8.5 bp | -8.2 | -8.9 | $-6.44 |
| Hour of day seasonality (past only) | stop 3x hourly vol | 56.2 | 43% | -8.6 bp | -7.8 | -9.8 | $-6.06 |
| CRT 4h sweep (trade the reclaim) | no stop | 17.7 | 41% | -9.4 bp | -9.6 | -9.1 | $-2.07 |
| Fade strong last hour (|z|>2) | stop 2x hourly vol | 12.3 | 45% | -13.1 bp | -15.2 | -11.1 | $-2.02 |

## Honest pick

Chosen on the FIRST half only (fees 0.08%): take top 5% of signals, no stop. Second half (unseen when choosing): **-5.1 bp per bet**, 9.5 bets/day, $-0.54/day on $1,000 over the whole period.

| Coin | Bets | Win | Avg net | 2nd half |
|---|---|---|---|---|
| BTC | 810 | 41% | -5.6 bp | -4.9 |
| ETH | 728 | 45% | -4.0 bp | -3.5 |
| SOL | 687 | 47% | -1.4 bp | -2.8 |
| XRP | 746 | 44% | -6.1 bp | -11.0 |
| DOGE | 701 | 46% | -3.3 bp | -4.3 |
| ADA | 676 | 45% | -1.4 bp | -1.4 |
| AVAX | 664 | 44% | -5.3 bp | -3.7 |
| LINK | 703 | 43% | -8.6 bp | -8.3 |

**Live decision:** NO TRADE: no setting kept a positive edge after 0.08% fees on data it was not tuned on.
