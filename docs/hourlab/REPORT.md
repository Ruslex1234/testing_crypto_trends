# Hour Lab: betting for or against each coin over the next hour (auto-generated)

Data: binance, 2024-12-29 to 2026-12-20, 138,344 coin-hours across 8 coins. Walk forward, retrained weekly on past data only. Runtime 112s.

Prediction quality (information coefficient, correlation of prediction with the next hour): **+0.0048**. Anything under +0.02 is too weak to pay fees.

## Does a stronger signal mean a better bet? (gross, before fees)

| Signal strength bucket | Bets | Hit rate | Avg move captured |
|---|---|---|---|
| 0.000-0.098 | 57,684 | 49.4% | +0.1 bp |
| 0.098-0.210 | 34,610 | 49.6% | +0.7 bp |
| 0.210-0.293 | 11,537 | 48.9% | +0.7 bp |
| 0.293-0.375 | 5,768 | 50.2% | +0.5 bp |
| 0.375-0.560 | 4,615 | 50.2% | +2.2 bp |
| 0.560-1.225 | 1,154 | 49.7% | -1.2 bp |

1 bp = 0.01%. Round trip fees are 4 to 20 bp, so a bucket needs a gross edge above that.

## Best model settings at each fee level

| Fees | Take top | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 | Max DD $ |
|---|---|---|---|---|---|---|---|---|---|
| 0.04% (perp maker both sides) | 5% | no stop | 9.4 | 47% | -2.2 bp | -2.9 | -1.5 | $-0.26 | $311 |
| 0.04% (perp maker both sides) | 5% | stop 2x hourly vol | 9.4 | 46% | -2.5 bp | -2.3 | -2.7 | $-0.29 | $299 |
| 0.04% (perp maker both sides) | 10% | no stop | 18.9 | 47% | -2.6 bp | -4.8 | -0.7 | $-0.63 | $502 |
| 0.08% (maker in, taker out) | 5% | no stop | 9.4 | 44% | -6.2 bp | -6.9 | -5.5 | $-0.72 | $507 |
| 0.08% (maker in, taker out) | 5% | stop 2x hourly vol | 9.4 | 44% | -6.5 bp | -6.3 | -6.7 | $-0.76 | $515 |
| 0.08% (maker in, taker out) | 10% | no stop | 18.9 | 44% | -6.6 bp | -8.8 | -4.7 | $-1.57 | $1033 |
| 0.12% (perp taker both sides) | 5% | no stop | 9.4 | 41% | -10.2 bp | -10.9 | -9.5 | $-1.19 | $774 |
| 0.12% (perp taker both sides) | 5% | stop 2x hourly vol | 9.4 | 41% | -10.5 bp | -10.3 | -10.7 | $-1.23 | $781 |
| 0.12% (perp taker both sides) | 10% | no stop | 18.9 | 41% | -10.6 bp | -12.8 | -8.7 | $-2.52 | $1573 |
| 0.20% (taker + slippage) | 5% | no stop | 9.4 | 36% | -18.2 bp | -18.9 | -17.5 | $-2.13 | $1312 |
| 0.20% (taker + slippage) | 5% | stop 2x hourly vol | 9.4 | 36% | -18.5 bp | -18.3 | -18.7 | $-2.16 | $1318 |
| 0.20% (taker + slippage) | 10% | no stop | 18.9 | 36% | -18.6 bp | -20.8 | -16.7 | $-4.41 | $2674 |

## Simple rules (no machine learning), at 0.08% fees

| Rule | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 |
|---|---|---|---|---|---|---|---|
| Funding contrarian (|funding|>0.03%) | stop 3x hourly vol | 0.8 | 49% | +0.1 bp | -1.8 | +10.8 | $+0.00 |
| Follow strong last hour (|z|>2) | stop 2x hourly vol | 12.3 | 43% | -3.0 bp | +0.0 | -6.0 | $-0.46 |
| OI up + price up: follow | stop 2x hourly vol | 9.3 | 43% | -6.2 bp | -4.1 | -8.9 | $-0.72 |
| Crowd contrarian (fade crowd long/short) | stop 2x hourly vol | 174.7 | 43% | -7.3 bp | -7.3 | -7.4 | $-16.00 |
| Taker flow: follow aggressive side | stop 2x hourly vol | 60.3 | 40% | -7.4 bp | -7.4 | -7.3 | $-5.55 |
| Momentum: follow last hour | stop 2x hourly vol | 190.1 | 41% | -7.6 bp | -7.5 | -7.7 | $-18.06 |
| BTC leads: alts follow BTC's last hour | stop 2x hourly vol | 20.5 | 43% | -7.7 bp | -7.2 | -8.2 | $-1.98 |
| CRT 1h sweep (trade the reclaim) | stop 2x hourly vol | 72.0 | 43% | -8.1 bp | -8.2 | -8.0 | $-7.30 |
| Reversal: fade last hour | no stop | 190.1 | 44% | -8.4 bp | -8.5 | -8.2 | $-19.86 |
| Taker flow: fade aggressive side | stop 2x hourly vol | 60.3 | 43% | -8.4 bp | -8.2 | -8.6 | $-6.33 |
| Hour of day seasonality (past only) | stop 3x hourly vol | 56.4 | 42% | -8.6 bp | -8.1 | -9.5 | $-6.08 |
| CRT 4h sweep (trade the reclaim) | no stop | 17.7 | 41% | -9.4 bp | -9.4 | -9.4 | $-2.09 |
| Fade strong last hour (|z|>2) | stop 2x hourly vol | 12.3 | 45% | -12.4 bp | -13.9 | -10.8 | $-1.90 |

## Honest pick

Chosen on the FIRST half only (fees 0.08%): take top 5% of signals, stop 2x hourly vol. Second half (unseen when choosing): **-6.7 bp per bet**, 9.4 bets/day, $-0.76/day on $1,000 over the whole period.

| Coin | Bets | Win | Avg net | 2nd half |
|---|---|---|---|---|
| BTC | 793 | 40% | -6.2 bp | -6.5 |
| ETH | 710 | 44% | -4.6 bp | -2.8 |
| SOL | 668 | 44% | -6.9 bp | -7.0 |
| XRP | 762 | 44% | -5.3 bp | -7.2 |
| DOGE | 674 | 43% | -10.4 bp | -9.7 |
| ADA | 664 | 47% | -5.5 bp | -2.5 |
| AVAX | 665 | 43% | -7.9 bp | -9.5 |
| LINK | 701 | 46% | -5.3 bp | -8.1 |

**Live decision:** NO TRADE: no setting kept a positive edge after 0.08% fees on data it was not tuned on.
